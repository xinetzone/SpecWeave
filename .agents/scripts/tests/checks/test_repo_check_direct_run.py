"""repo-check.py 直接运行（无外层 PYTHONPATH）时的导入回归。"""

import os
import subprocess
import sys
from pathlib import Path


def test_repo_check_runs_directly_without_pythonpath():
    root = Path(__file__).resolve().parents[4]
    script = root / ".agents" / "scripts" / "git-repo" / "repo-check.py"
    env = os.environ.copy()
    env.pop("PYTHONPATH", None)
    result = subprocess.run(
        [sys.executable, str(script), "filename", "--help"],
        cwd=root,
        env=env,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert "ModuleNotFoundError" not in result.stderr
