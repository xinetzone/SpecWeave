---
id: "scripts-constraints-integration-gaps"
title: "已知接入缺口"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/constraints/05-integration-gaps.toml"
---
# 已知接入缺口


| 对象 | 缺口 | 现状 | 解除条件 |
|---|---|---|---|
| [test_trae_edge_case_handler.py](../../testing/test_trae_edge_case_handler.py) | 位于 `testing/` 域根级，而 `pytest.ini` 的 `testpaths = .agents/scripts/tests` 只收集 `tests/` ⇒ pytest 永远收集不到它 | 手动运行 16 项断言全部通过；被测对象 `trae_edge_case_handler/` 是完整包 | 迁入 `tests/` 对应分组并把模块级 `assert` 改为 `test_` 函数；**勿归档** |
| `verify-batch2-lib.py` 的 `--fix` 分支 | 依赖的 `migrate-to-python310.py` 已归档，`SCRIPTS_DIR / "migrate-to-python310.py"` 不再存在 | 7 项验证功能不受影响；仅 `--fix` 分支打印「迁移脚本不存在」后返回 | 确认无需再迁移后删除 `--fix` 分支与旧提示；不建议改指 `archive/`（守卫会 exit 2） |
