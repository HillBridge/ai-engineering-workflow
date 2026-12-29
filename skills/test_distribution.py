"""Exercise package changes in a separate profile without touching a real registry."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent


class DistributionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.bin = self.home / 'bin'
        self.bin.mkdir()
        self.env = {'HOME': str(self.home), 'CODEX_HOME': str(self.home / '.codex'),
                    'PATH': str(self.bin), 'TMPDIR': str(self.home), 'PYTHONUTF8': '1'}
        self.guide = self.home / '.codex/AGENTS.md'
        self.state = self.guide.parent / 'engineering-workflow-install.json'
        self.guide.parent.mkdir()
        self.root = self.home / '.agents/skills'
        self.setup = HERE / 'setup.py'

    def action(self, name, *, fail=False):
        res = subprocess.run([sys.executable, '-B', str(self.setup), name], env=self.env,
                             cwd=self.home, capture_output=True, text=True, timeout=25)
        self.assertEqual(res.returncode, 1 if fail else 0, res.stdout + res.stderr)
        self.assertNotIn('Traceback', res.stderr)
        return res.stdout + res.stderr

    def files(self):
        return {p.relative_to(self.home).as_posix(): p.read_bytes()
                for d in (self.root, self.guide.parent) for p in d.rglob('*') if p.is_file()}

    def broken_registry(self):
        binary = self.bin / "codex"
        binary.write_text("#!/bin/sh\nexit 9\n")
        binary.chmod(0o700)

    def test_version_and_unversioned_profile(self):
        v = json.loads(self.action("version"))
        self.assertIsNone(v["installed"])
        self.action("install")
        self.assertIn("Codex CLI", self.action("check"))
        self.assertEqual(json.loads(self.action("version"))["installed"], v["package"])
        saved = json.loads(self.state.read_bytes())
        saved.pop('version')
        self.state.write_text(json.dumps(saved))
        self.assertEqual(json.loads(self.action("version"))["installed"], "unversioned")
        self.action("upgrade")
        self.assertEqual(json.loads(self.action("version"))["installed"], v["package"])

    def test_standalone_package_in_path_with_spaces(self):
        dst = self.home / "workflow sample/skills"
        shutil.copytree(HERE, dst)
        self.setup = dst / "setup.py"
        self.action("install")
        self.action("check")
        self.action("uninstall")
        self.assertEqual(self.files(), {})

    def test_late_install_failure_rolls_back(self):
        self.broken_registry()
        for original in [None, b"", b"custom\n"]:
            if original is not None:
                self.guide.write_bytes(original)
            before = self.files()
            self.action("install", fail=True)
            self.assertEqual(self.files(), before)

    def test_late_upgrade_failure_restores_every_byte(self):
        self.action("install")
        manifest = json.loads(self.state.read_bytes())
        old = self.root / "engineering-workflow"
        (old / "scripts/collaboration.py").unlink()
        digest = hashlib.sha256()
        for path in sorted(old.rglob("*")):
            if path.is_file():
                digest.update(path.relative_to(old).as_posix().encode() + b"\0")
                digest.update(hashlib.sha256(path.read_bytes()).digest())
        manifest["hashes"]["engineering-workflow"] = digest.hexdigest()
        manifest["version"] = "0.9.0"
        guide = "".join(s for s in (HERE / "_guidance_1_0_0.fixture").read_text(encoding="utf-8").splitlines(True)
                        if not s.startswith("- 明确要求多 Agent"))
        self.guide.write_text(guide)
        manifest["added"] = guide
        self.state.write_text(json.dumps(manifest))
        before = self.files()
        self.broken_registry()
        self.assertIn("Codex", self.action("upgrade", fail=True))
        self.assertEqual(self.files(), before)
        (self.bin / "codex").unlink()
        self.action("upgrade")
        self.assertTrue((old / "scripts/collaboration.py").is_file())

    def test_malformed_manifest_never_changes_files(self):
        self.action("install")
        for data in ([], {"created": ["../other"]}, {"created": [1]}, {"created": ["x", "x"]}):
            self.state.write_text(json.dumps(data))
            before = self.files()
            for cmd in ("install", "upgrade", "uninstall", "check"):
                self.action(cmd, fail=True)
                self.assertEqual(before, self.files())

    def test_symlink_and_extra_file_guards(self):
        target = self.home / "elsewhere"
        target.mkdir()
        (self.home / ".agents").symlink_to(target)
        self.action("install", fail=True)
        self.assertFalse(any(target.iterdir()))
        (self.home / ".agents").unlink()
        self.action("install")
        personal = self.root / "code-review/notes.md"
        personal.write_text("personal")
        before = self.files()
        self.action("upgrade", fail=True)
        self.action("uninstall", fail=True)
        self.assertEqual(before, self.files())

    def test_registry_cannot_see_a_duplicate_during_replacement(self):
        self.action("install")
        saved = json.loads(self.state.read_bytes())
        owned = self.root / "code-review"
        (owned / "SKILL.md").write_text("old managed file")
        digest = hashlib.sha256()
        for path in sorted(owned.rglob("*")):
            if path.is_file():
                digest.update(path.relative_to(owned).as_posix().encode() + b"\0")
                digest.update(hashlib.sha256(path.read_bytes()).digest())
        saved["hashes"]["code-review"] = digest.hexdigest()
        self.state.write_text(json.dumps(saved))
        # This fixture inspects the filesystem during verification, then fails on purpose.
        binary = self.bin / "codex"
        binary.write_text("#!/bin/sh\nset -- \"$HOME\"/.agents/skills/*/SKILL.md\n"
                          "printf '%s' \"$#\" > \"$HOME/count\"\nexit 9\n")
        binary.chmod(0o700)
        self.action("upgrade", fail=True)
        self.assertEqual((self.home / 'count').read_text(), "13")


if __name__ == "__main__":
    unittest.main()
