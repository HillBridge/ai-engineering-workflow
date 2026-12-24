#!/usr/bin/env python3
"""Demonstrate the real recorder and a stale handoff without fabricating reviews."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

REPO = Path(__file__).resolve().parents[1]
DEMO = REPO / "examples" / "new-project"
SDD = REPO / "skills" / "engineering-workflow" / "scripts" / "sdd.py"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    with tempfile.TemporaryDirectory(prefix="workflow-demo-") as tmp:
        project = Path(tmp)

        def sdd(*args, payload=None):
            p = subprocess.run([sys.executable, "-B", str(SDD), *args], input=json.dumps(payload),
                               cwd=project, stdout=subprocess.PIPE, check=True, text=True)
            return json.loads(p.stdout)

        sdd("init", "import-items")
        for name in ("spec.md", "plan.md", "tasks.md"):
            shutil.copyfile(DEMO / name, project / "specs" / "import-items" / name)
        for name in ("items.py", "test_items.py"):
            shutil.copyfile(DEMO / name, project / name)
        first = sdd("resume", "import-items")["tasks"][0]
        require(first["state"] == "pending", "Expected a pending task")
        subprocess.run([sys.executable, "-B", "-m", "unittest", "test_items"], cwd=project, check=True)
        recorded = sdd("record", "import-items", first["id"], payload={
            "kind": "implemented", "revision": first["revision"], "authors": ["demo-fixture"],
            "evidence": "Local example. Python test_items completed. No peer opinions supplied."
        })["tasks"][0]
        require(recorded["state"] == "awaiting-peer", "Missing reviews must block verification")
        jobs = sdd("dispatch", "import-items", "--limit", "2")["jobs"]
        require(sorted(j["role"] for j in jobs) == ["behavior", "risk"]
                and all(j["write_files"] == [] for j in jobs), "Expected two read-only briefs")
        with (project / "items.py").open("a", encoding="utf-8") as stream:
            stream.write("\n# Change the file after handoff.\n")
        latest = sdd("resume", "import-items")["tasks"][0]
        require(latest["state"] == "stale" and latest["revision"] != first["revision"],
                "Changing a declared file must expire the old handoff")
        print("pending -> awaiting-peer (behavior, risk) -> stale")
        print("No reviewers or models were started.")


if __name__ == "__main__":
    main()
