#!/usr/bin/env python3
"""Validate the checked-out distribution without installing it."""
from pathlib import Path
import json
import re
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
DOCS = "installation quick-start architecture workflow skills sdd multi-agent prompts faq troubleshooting"
EXAMPLES = "new-project feature-development bug-fix refactoring financial-business multi-agent-review"
BASE_TESTS = "workflow sdd reviews learning collaboration"
SCENARIO_FIELDS = ("适用条件", "推荐工作流", "简洁提示词", "完整提示词", "预期交付物", "验收方式")


def require(condition, description):
    if not condition:
        raise ValueError(description)


def read(path):
    require(path.is_file() and not path.is_symlink(), f"Missing or linked file {path.name}")
    return path.read_text(encoding="utf-8")


def package():
    setup = runpy.run_path(str(SKILLS / "setup.py"))
    version = read(ROOT / "VERSION").strip()
    require(re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", version), "Invalid VERSION")
    require(version == setup["VERSION"], "VERSION and installer differ")
    for name in ["README.md", "README.zh-CN.md", "CHANGELOG.md"]:
        require(version in read(ROOT / name), f"Update version in {name}")
    names = set(setup["EXTRAS"])
    actual = {p.name for p in SKILLS.iterdir() if p.is_dir() and p.name != "__pycache__"}
    require(len(names) == 13 and actual == names, "Manifest and skill directories differ")
    for base in BASE_TESTS.split():
        read(SKILLS / f"test_{base}.py")
    read(ROOT / "CONTRIBUTING.md")
    guide = read(SKILLS / "global-guidance.md")
    for marker in ["begin", "end"]:
        require(guide.count(f"<!-- engineering-workflow:{marker} -->") == 1, f"Missing marker {marker}")
    require(set(re.findall(r"`([a-z]+-[a-z-]+)`", guide)) <= names, "Unknown reference in guidance")
    for name in sorted(names):
        folder = SKILLS / name
        expected = set(setup["files"](name))
        tree = list(folder.rglob("*"))
        require(not any(p.is_symlink() for p in tree), f"Symlink in {name}")
        files = {p.relative_to(folder).as_posix() for p in tree if p.is_file() and "__pycache__" not in p.parts}
        require(files == expected, f"Check packaged files of {name}: {expected ^ files}")
        for file in files:
            require(read(folder / file).strip(), f"Empty asset {name}/{file}")
        source = read(folder / "SKILL.md")
        parts = source.split("---\n", 2)
        require(len(parts) == 3 and not parts[0] and parts[2].strip(), f"Front matter in {name}")
        meta = parts[1].splitlines()
        require(len(meta) == 2 and meta[0] == f"name: {name}" and meta[1].startswith("description: ")
                and isinstance(json.loads(meta[1][13:]), str) and json.loads(meta[1][13:]).strip(),
                f"Check name or quoted description in {name}")
        ui = read(folder / "agents/openai.yaml").splitlines()
        require(ui[0] == "interface:" and len(ui) == 4, f"Interface format in {name}")
        for field, line in zip(["display_name", "short_description", "default_prompt"], ui[1:]):
            prefix = "  " + field + ": "
            require(line.startswith(prefix) and json.loads(line[len(prefix):]).strip(), f"{name} {field}")
        require("$" + name in ui[-1], f"Missing invocation for {name}")
        for page in ("README.md", "README.zh-CN.md", "docs/skills.md"):
            require(f"skills/{name}/SKILL.md" in read(ROOT / page), f"{page} omits {name}")
    print(f"Package {version}: {len(names)} skills with matching metadata and assets")
    return names


def documents(names):
    for name in DOCS.split():
        read(ROOT / "docs" / f"{name}.md")
    for name in EXAMPLES.split():
        read(ROOT / "examples" / name / "README.md")
    links = 0
    for doc in ROOT.rglob("*.md"):
        if ".git" in doc.parts or ".venv" in doc.parts:
            continue
        data = read(doc)
        require(data.count("```") % 2 == 0, f"Unclosed fence in {doc.name}")
        for target in re.findall(r"\]\(([^)\n]+)\)", data):
            if target.startswith(("https://", "#")):
                continue
            path = (doc.parent / target.split("#")[0]).resolve()
            require(ROOT in path.parents and path.exists(), f"Missing or external path {doc.name} -> {target}")
            links += 1
        for block in re.findall(r"^```json\n(.*?)^```", data, re.M | re.S):
            json.loads(block)
    prompts = read(ROOT / "docs/prompts.md")
    cases = re.split(r"^## (\d{2}) ", prompts, flags=re.M)
    require(cases[1::2] == [f"{n:02}" for n in range(1, 23)], "Expected 22 numbered scenarios")
    for i, case in enumerate(cases[2::2], 1):
        require(all(f"**{k}**" in case for k in SCENARIO_FIELDS), f"Fields of case {i}")
        blocks = re.findall(r"^```text\n(.+?)^```", case, re.M | re.S)
        require(len(blocks) == 2 and blocks[0].strip() != blocks[1].strip(), f"Prompts for case {i}")
        ids = set(re.findall(r"\$([a-z][a-z-]+)", case))
        require(ids and ids <= names, f"Unknown skill in case {i}")
    print(f"Documentation: {links} local links, 22 prompt pairs and 6 scenarios")


def example_contracts():
    scripts = SKILLS / "engineering-workflow" / "scripts"
    for data, expected in [({"mode": "review", "cross_review": True}, "multi-agent-review"),
                           ({"mode": "standard", "reviews": ["financial"]}, "spec-writing")]:
        r = subprocess.run([sys.executable, "-B", str(scripts / "next_step.py")],
                           input=json.dumps(data), text=True, capture_output=True, check=True)
        require(json.loads(r.stdout)["next"] == expected, f"Routing failed for {expected}")
    cases = [("financial-business/incomplete.json", ["assess", "financial"], "blocked"),
             ("multi-agent-review/missing.json", ["cross-check"], "pending")]
    for file, args, state in cases:
        result = subprocess.run([sys.executable, "-B", str(scripts / "sdd.py"), *args],
                                input=read(ROOT / "examples" / file), capture_output=True, text=True)
        require(result.returncode == 2 and json.loads(result.stdout)["status"] == state, file)
    subprocess.run([sys.executable, "-B", str(ROOT / "scripts/demo.py")], check=True)
    print("Examples: routing, missing reviews, missing financial evidence and stale SDD inputs")


def privacy():
    # Check common accidental inclusions. Distribution rights need separate review.
    suspicious = re.compile(
        r"(?:/(?:Users|home)/[^/\s]+/|[A-Za-z]:\\Users\\|"
        r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----|"
        r"\b(?:gh[pousr]_|github_pat_|sk-proj-)[\w-]{16,}|"
        r"\bAKIA[A-Z0-9]{16}\b|https?://[^/\s]+:[^/\s]+@|"
        r"(?i:\b(?:password|api[_-]?key|access_token|cookie)\s*[:=]\s*['\"]?[^\s'\"]{12,}))")
    for path in ROOT.rglob("*"):
        if set(path.relative_to(ROOT).parts) & {".git", "__pycache__", ".venv"}:
            continue
        require(not path.is_symlink(), f"Linked path {path.name}")
        if not path.is_file():
            continue
        require(path.name not in {".env", "auth.json", "config.toml", "credentials"}
                and path.suffix not in {".pem", ".key", ".p12", ".log", ".bundle"},
                f"Review unexpected file {path.name}")
        data = read(path)
        require(not suspicious.search(data), f"Check private content in {path.name}")
        if path.suffix == ".py":
            compile(data, str(path), "exec")
    print("Checked source syntax and common privacy patterns. Manual review still required.")


if __name__ == "__main__":
    try:
        documents(package())
        example_contracts()
        privacy()
    except (OSError, SyntaxError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Distribution check failed: {error}")
