---
id: "scripts-constraints-support-dir"
title: "支撑/包目录（轴 B 下钻）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/constraints/01-support-dir-constraints.toml"
---
# 支撑/包目录（轴 B 下钻）


17 个支撑/包目录的分层表见 [根层全景与 11 域拆分决策](../overview/01-root-landscape-and-split-decision.md) 的轴 B，此处不重复维护，唯一权威以该节为准。

正确读法是**按约束强度分层**，不是按划分轴归类。2026-12-05 复核发现：早期把这里记为「混用四种划分轴」是**伪诊断**——统一轴会迫使 `lib/`（运行时根，241 处注入）与 `config/`（单文件）遵守同一规则，而两者性质差三个数量级。真正的问题是**量级悬殊**（`lib/` 279 文件 vs `config/`/`include/`/`data/` 各 1 个）与 `lib/` 内部两种组织并存（25 个模块目录 + 42 个平铺模块）。

## 移动子目录前必须知道的 5 项隐藏约束

早期技术债登记只写了 `tests/` 契约一项，以下 4 项是复核时补齐的——**任何一项被忽略都会造成静默失效**：

1. **`lib/` 是运行时根**：241 处 `sys.path` 注入 + 包内相对导入（`from .python310_version_check import`）。`lib/` 内模块**不可移出 `lib/`**，只能在其内部重组，且须同步全部注入点。
2. **引用面判据必须能识别包前缀**：只匹配 `from X import` 会漏掉 `from lib.X import`，把活模块误判为死代码。2026-12-05 实测：42 个 `lib/` 平铺模块中仅 1 个（`knowledge_fuzzer.py`）真零引用，而朴素判据误判 28 个。
3. **函数体内延迟 import 不可见**：`_h_*` 系列 handler 在函数体内 import 依赖模块，删除依赖方后**只有执行到该分支才 ImportError**，事后 `import lib` 验证仍全绿。`cleanup-dead-subsystems.py` 已于 `caf0f83ea` 增加 AST 引用扫描拦截此类清理。
4. **零引用 ≠ 死代码**：`trae_edge_case_handler/` 代码引用为 0，但被 `standards/teams/trae-edge-case-handler/` 整套文档族描述且当日仍有提交；`git-baidu-sync/` 是 13 对 `.ps1`/`.sh` 双平台工具包。死代码走 `archive/`（当日刚归档 6 个退役脚本）。
5. **`lib/` 内部双组织**（27 模块目录 + 24 平铺实现模块）：平铺模块**不是一律不可动**，而是按「lib 外引用数」分层——枢纽留顶层，功能族归拢为子包（详见下节）。已归拢：`knowledge_*`（10 模块）、`ps1_*`（2 模块）。
