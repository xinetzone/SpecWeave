"""api_docs 家族子包：lib/ 共享库的 API 文档生成器及其注册表数据。

- api_docs.py：生成器实现（单文件预览 / 拆分文档）
- _api_modules_data.py：分片注册表，仅供生成器使用

外部入口是 lib/api_docs.py（thin-entry-shim 垫片）：import 路径与
`python -m lib.api_docs` 均保持不变。
"""
