"""knowledge_classification 薄入口垫片（thin-entry-shim）。

实现已迁移至 knowledge/knowledge_classification.py 子包。
本文件为薄入口垫片，保持外部 import 路径 100% 不变。

用 importlib 显式转发全部符号（含下划线开头的私有符号），
不能用 `from ... import *`——后者会丢失 _SCENARIO_HANDLERS 等被外部引用的私有符号。
"""

import importlib as _importlib
import sys as _sys

_impl = _importlib.import_module("lib.knowledge.knowledge_classification")

# 转发全部模块级符号（含私有），使 from lib.knowledge_classification import _X 与 lib.knowledge_classification._X 均可用
for _name in dir(_impl):
    if _name in ("__name__", "__file__", "__loader__", "__spec__", "__package__",
                 "__builtins__", "__cached__", "__doc__"):
        continue
    globals()[_name] = getattr(_impl, _name)

# 让 lib.knowledge_classification 与 lib.knowledge.knowledge_classification 指向同一模块对象，
# 保证 isinstance / __name__ / patch 等行为一致
_sys.modules[__name__] = _impl
