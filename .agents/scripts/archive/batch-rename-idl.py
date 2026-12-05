# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parent.parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

# 退役守卫：本脚本自诞生起即为空文件（历史为 .gitkeep 空文件复制链），55d4f0d10 批量注入版本校验头时误将其当作脚本，故从未包含任何实现。
# 全仓无 IDL 批量重命名逻辑，守卫无条件以退出码 2 结束。
print("[RETIRED] batch-rename-idl.py 从未包含实现（空文件复制链 + 批量注入的版本校验头）。")
print("[RETIRED] 全仓无 IDL 批量重命名逻辑，详见 ./README.md 归档登记。")
_sys.exit(2)
