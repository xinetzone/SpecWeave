"""api_docs 薄入口垫片（thin-entry-shim）。

实现已迁移至 api_docs_gen/api_docs.py 子包。
本文件为薄入口垫片，保持外部 import 路径 100% 不变：
- lib/__init__.py 从这里导入 generate_api_docs / write_split_docs
- tests/docs/test_api_docs_split.py 以 `from lib import api_docs` 取模块
- lib/docs/ 各分片 frontmatter 的 source 指向本文件（../api_docs.py）

注意三点，缺一都会静默失效：

1. 必须用 importlib 显式转发 dir(_impl) 全部符号，不能用 `from ... import *`
   —— 那会丢失 _get_modules、_split_docs_block 等被外部使用的下划线符号。

2. 本垫片**不能**替换 sys.modules 条目（ps1 / knowledge 两族的垫片可以）。
   原因是 lib/__init__.py 会预先导入本模块；条目一旦被换成实现模块，
   `python -m lib.api_docs` 启动时 runpy 的 find_spec 取到的就是实现模块的
   spec，其 loader 名称对不上 lib.api_docs，命令直接报 ImportError 退出。
   代价是：改写本垫片上的模块级变量不会影响实现。需要替换注册表时，请通过
   generate_api_docs / write_split_docs 的 modules 参数显式传入。

3. 必须带 __main__ 块：`python -m lib.api_docs` 运行的是本垫片而不是实现，
   垫片若没有 __main__ 块，--split 与单文件预览都会静默退出 0。
"""

import importlib as _importlib

_impl = _importlib.import_module("lib.api_docs_gen.api_docs")

# 显式转发全部符号（含下划线开头的私有符号）
for _name in dir(_impl):
    if _name in ("__name__", "__file__", "__loader__", "__spec__", "__package__",
                 "__builtins__", "__cached__", "__doc__"):
        continue
    globals()[_name] = getattr(_impl, _name)

if __name__ == "__main__":
    raise SystemExit(main())
