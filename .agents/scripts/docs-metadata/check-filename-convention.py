#!/usr/bin/env python3
"""向后兼容包装：check-filename-convention.py → repo-check.py filename。"""


# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import subprocess
import sys
from pathlib import Path


def main():
    script_dir = Path(__file__).resolve().parents[1]
    target = script_dir / 'git-repo' / 'repo-check.py'
    args = [sys.executable, str(target), 'filename'] + sys.argv[1:]
    sys.exit(subprocess.run(args).returncode)


if __name__ == '__main__':
    main()

