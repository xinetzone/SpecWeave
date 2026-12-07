"""ps1_test_cases 薄入口垫片（thin-entry-shim）。

实现已迁移至 ps1/ps1_test_cases.py 子包。
本文件为薄入口垫片，保持外部 import 路径 100% 不变。

注意：必须用 importlib 显式转发 dir(_impl) 全部符号，
不能用 `from ... import *` —— 那会丢失 _calc_brace_depth 等
被外部引用的下划线符号。
"""

import importlib as _importlib
import sys as _sys

_impl = _importlib.import_module("lib.ps1.ps1_test_cases")

# 显式转发全部符号（含下划线开头的私有符号）
for _name in dir(_impl):
    if _name in ("__name__", "__file__", "__loader__", "__spec__", "__package__"):
        continue
    globals()[_name] = getattr(_impl, _name)

# 替换 sys.modules 条目，使 isinstance / mock.patch 作用于同一模块对象
_sys.modules[__name__] = _impl

# CLI 入口转发：`python -m lib.ps1_test_cases` 运行的是本垫片而不是实现，
# 垫片若没有 __main__ 块，命令会静默退出 0、不导出任何文件。
if __name__ == "__main__":
    raise SystemExit(main())
