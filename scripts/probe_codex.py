#!/usr/bin/env python3
"""Query a real local Codex registry using only temporary profiles. No model calls."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

SETUP = Path(__file__).resolve().parents[1] / "skills" / "setup.py"


def main():
    if not shutil.which("codex"):
        print("Unavailable: no Codex CLI on PATH. Registry discovery is unverified.", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="workflow-registry-") as work:
        root = Path(work).resolve()
        env = dict(HOME=str(root), CODEX_HOME=str(root / ".codex"), PATH=os.environ["PATH"],
                   XDG_CONFIG_HOME=str(root / "config"), TMPDIR=str(root), PYTHONUTF8="1",
                   PYTHONDONTWRITEBYTECODE="1", GIT_CONFIG_NOSYSTEM="1")
        for action in ("install", "check", "uninstall"):
            p = subprocess.run([sys.executable, "-B", str(SETUP), action], env=env, cwd=root)
            if p.returncode:
                return 1
        if any((root / ".agents" / "skills").iterdir()) or (root / ".codex" / "AGENTS.md").exists():
            raise RuntimeError("Managed files remain after uninstall.")
    print("Registry checks complete. Delegation and model behavior were not tested.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
