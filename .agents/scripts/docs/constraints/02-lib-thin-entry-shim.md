---
id: "scripts-constraints-lib-thin-entry-shim"
title: "lib/ 内部重组范式：thin-entry-shim（2026-12-05 落地）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/constraints/02-lib-thin-entry-shim.toml"
---
# lib/ 内部重组范式：thin-entry-shim（2026-12-05 落地）


`lib/` 顶层平铺模块的归拢**已有成熟范式**：`patterns.py` → `pattern_maturity/`、`knowledge_*` → `knowledge/`。**不要硬搬**——硬搬要改 241 处 `sys.path` 注入与全部 import；垫片范式下外部引用改动为 **0**。

| 判据 | 处置 | 实例 |
|---|---|---|
| lib 外引用 ≥ 8 | **枢纽，留顶层**（迁入子包会让全库依赖子包路径） | `python310_version_check`(374)、`cli`(64)、`project`(42)、`frontmatter`(22)、`markdown`(15)、`atomic_write`(16)、`patterns`(8)、`spec_loader`(9) |
| lib 外引用 ≤ 3 且有家族内聚 | **归拢为子包 + 顶层垫片** | `knowledge_*` 10 模块 5729 行（组内互依）；`ps1_*` 2 模块 1989 行（显式配套声明） |
| 其余（lib 外引用 2–5、无家族内聚） | **不动**（判据不成立，强行归拢只是换位置） | `quality_report`（跨子包共享的报告基础设施，lib 内引用 10）、`rules`(6)、`spec_loader`(6) |

**「家族内聚」的正确判据（2026-12-07 修正）**：满足以下任一即可，**「被同一测试文件覆盖」不算**——

- **A 组内互依**：同前缀模块互相 import（`knowledge_*` 内部 10 条依赖链）。
- **B 显式配套声明**：docstring 或正文声明配套关系（`ps1_test_cases` 明写它是 `ps1_syntax` 的共享测试用例）。**配套测试数据本就不 import 被测模块**，只查 import 会漏判整个家族。
- **✗ C 同测试覆盖（已降级为旁证）**：`quality_report` 与 `quality_rules` 被同一测试文件覆盖，但前者是跨子包共享的报告基础设施（lib 内引用 10），后者仅 29 行 file URL 检查——**职责不同源**，同测试只反映测试文件组织方式。

**引用面统计必须覆盖四种 import 形态**（2026-12-05、12-07、12-07 三轮在此连续出错，漏判即把活模块当死代码）：

1. `from lib.X import a` → `node.module == "lib.X"`
2. **`from lib import X`** → `node.module == "lib"`、符号在 `node.names`（12-07 上午漏此项，`link_baseline` 359 行被误判零引用，实际被核心脚本 `check-links.py` 引用）
3. `import lib.X` / 函数体内的延迟 import（AST 须 `ast.walk` 遍历全部节点，不能只看模块顶层）
4. **`lib` 外裸名 import**（`from X import a` / `import X`，依赖 `sys.path.insert(0, lib)` 注入，**不带 `lib.` 前缀**）——12-07 下午补登：实测 `python310_version_check` 372 处、`cli` 2 处（`forum_bot/__init__.py`、`sg_dashboard/__init__.py`）、`rules` 1 处（`mdi/validator/core.py`）。仅按形态 1–3 统计会把 `python310_version_check` 从 374 误判为 2，**枢纽判据直接失真**。

> 判据工具侧的现状：`cleanup-dead-subsystems.py` 的 `scan_live_references()` 用 `n.split(".")[0]` 兜底，**四种形态全覆盖，无需修**；缺口只在本文档的判据描述。

**垫片三条硬要求**（违反任一条都是静默失效）：

1. **不能用 `from ... import *`**：它不导入下划线开头的符号，而 `_SCENARIO_HANDLERS`、`_calc_brace_depth`、`_skip_ps1_here_string` 等私有符号有外部引用（`cleanup-dead-subsystems.py`、契约测试、Pester 端）。必须用 `importlib` 显式转发 `dir(_impl)` 全部符号。
2. **必须修正 `__file__` 层数**：`lib/X.py` 迁入 `lib/knowledge/X.py` 后 `parents[3]` → `parents[4]`、`parent.parent` → `parents[2]`。**漏改不报错，只静默指向错误目录**——`knowledge_*` 7 个模块、`ps1_test_cases` 的 `write_json` 都踩了这坑。
3. **外部平铺依赖改 `lib.` 前缀**：子包内 `from .X` 只能指向同包模块；对 `lib/` 顶层模块的依赖须写 `from lib.X`。
4. **有 CLI 入口的模块，垫片必须转发 `main()`**：`ps1_test_cases` 的 `python -m lib.ps1_test_cases --export-json` 是 Pester 端数据源，只转发符号会丢掉 `__main__` 入口，跨平台测试静默空转。
5. **模块级可变状态是垫片的硬阻断项**（12-07 补登，前四条只覆盖「符号可达性」，漏了「状态可达性」）：若模块用 `global` 维护模块级缓存，或被测试 `monkeypatch.setattr(module, "_X", ...)` 直接改写，**垫片化会让注入静默失效**——`setattr` 打在垫片模块上，而实现的 `global _X` 读的是实现自身命名空间，**不报错、不告警、测试照常"通过"，但测的是真实数据而非夹具**。迁移前必须先跑 `ast` 扫「模块级赋值 ∩ 函数内 `global` 语句」，命中即**放弃垫片**（除非同时改测试注入方式，属独立决策）。

**已知垫片阻断实例**：`api_docs`（详见下节）。
