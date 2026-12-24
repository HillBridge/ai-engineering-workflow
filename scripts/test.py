#!/usr/bin/env python3
"""Run the offline suite with no access to the user's Codex installation."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def run_suite():
    tests = unittest.defaultTestLoader.discover(str(ROOT / "skills"), pattern="test_*.py")
    count = tests.countTestCases()
    if count < 61:
        raise SystemExit("Incomplete suite. The migration baseline has 61 tests.")
    report = unittest.TextTestRunner(verbosity=2).run(tests)
    if not report.wasSuccessful() or report.skipped or report.testsRun != count:
        raise SystemExit(1)


def isolated():
    node = shutil.which("node")
    if not node:
        raise SystemExit("Install Node.js 22 for the live TAP test.")
    if os.name != "posix":
        raise SystemExit("Use a Linux or macOS environment for the file locking tests.")
    with tempfile.TemporaryDirectory(prefix="workflow-suite-") as tmp:
        home = Path(tmp).resolve()
        tools = home / "bin"
        tools.mkdir()
        (tools / "node").symlink_to(Path(node).resolve())
        env = dict(HOME=str(home), CODEX_HOME=str(home / ".codex"), PATH=str(tools),
                   TMPDIR=str(home), PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
                   GIT_CONFIG_NOSYSTEM="1", XDG_CONFIG_HOME=str(home / "config"))
        result = subprocess.run([sys.executable, "-B", str(Path(__file__).resolve()), "--isolated"],
                                cwd=home, env=env)
        raise SystemExit(result.returncode)


if __name__ == "__main__":
    if sys.argv[1:] == ["--isolated"] and not shutil.which("codex") and Path.cwd() == Path.home():
        run_suite()
    else:
        isolated()
