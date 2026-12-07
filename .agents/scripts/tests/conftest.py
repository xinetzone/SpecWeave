"""pytest 配置：将 .agents/scripts 加入 sys.path 以支持模块导入。"""


# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import os
import sys
from pathlib import Path

os.environ['PYTHONIOENCODING'] = 'utf-8'
os.environ['PYTHONUTF8'] = '1'

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

# 11 域物理拆分后，被测试当库导入的一级模块分布在各域目录；
# 将域目录统一注入 sys.path，使 `from docgen import ...` 等裸名 import 仍可解析。
for _domain_dir in sorted(SCRIPTS_DIR.iterdir()):
    if _domain_dir.is_dir() and (_domain_dir / "__init__.py").exists() is False \
            and any(_domain_dir.glob("*.py")):
        if str(_domain_dir) not in sys.path:
            sys.path.insert(0, str(_domain_dir))

