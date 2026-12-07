---
id: "scripts-constraints-api-docs-shim-blocked"
title: "`api_docs` + `_api_modules_data`：判据命中但垫片被 V 证伪（2026-12-07）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/constraints/03-api-docs-shim-blocked.toml"
---
# `api_docs` + `_api_modules_data`：判据命中但垫片被 V 证伪（2026-12-07）


这两个模块**满足上表全部归拢判据**（lib 外引用 2 ≤ 3；A 组内互依 `api_docs` → `_api_modules_data`；B docstring 明写「内部数据模块，由 `lib.api_docs` 导入使用，不直接对外暴露」；共 684 行），但**垫片化会造成静默失效，故判定为不可归拢**：

| # | 失效链 | 后果 |
|---|---|---|
| 1 | `tests/docs/test_api_docs_split.py:59` 的 `monkeypatch.setattr(api_docs, "_MODULES", ...)` 打在垫片，`_get_modules()` 的 `global _MODULES` 读实现命名空间 | 夹具 `MODULES_FIXTURE`（2 条）被真实 16 条注册表取代，**测试仍绿但断言对象已变** |
| 2 | 上一条的直接伤害：真实注册表含 `handwritten` 分片与真实 slug | `test_missing_markers_raises_and_file_untouched` 等用例从「验证守卫」退化为「碰巧通过」 |
| 3 | `python -m lib.api_docs --split` 是 `lib/README.md` 记载的**唯一 CLI 形式**，且被测试硬断言该字符串 | 垫片须转发 `__main__`，而 `importlib` 符号转发不含 `__main__` 块 |
| 4 | `lib/README.md` frontmatter `source: "api_docs.py"` 自举依赖该生成器 | 生成器一旦失效，API 文档静默过期且无人察觉 |

**根因**：`api_docs` 是 `lib/` 平铺模块中**唯一**使用模块级 `global` 缓存（`_MODULES`）的模块，也是**唯一**被 `monkeypatch` 直接 setattr 的模块——两者同源，不是巧合。已用最小复现实验（`shim` + `pkg.impl` 两文件）证伪：注入 `['FIXTURE_INJECTED']` 后 `shim.generate()` 仍返回 `['REAL_DATA']`，**无任何异常**。

**处置**：**不动**。`api_docs`/`_api_modules_data` 留在 `lib/` 顶层。解除条件：若要把测试注入改为「通过 `lib.api_docs` 的公开 setter 或依赖注入」并同步改 `monkeypatch` 目标，方可重新评估——属独立决策，解除人：待定。

### 2026-12-07 补记：溯源 bug 已修，但归拢仍阻断（解除条件未变）

排查该家族时发现生成器本身有**伪溯源 bug**（已由 `525c38820` 修复），这改变了上表第 4 条的强度，但**不改变归拢结论**：

- **原 bug**：`write_split_docs` 给每个分片写 `source: "lib/api_docs.py#{slug}"`——路径按 scripts 根解析（实际须相对分片自身目录 `lib/docs/`），且锚点 `#project`/`#cli` 等在 `api_docs.py` 中**并不存在**（实测计数 0）。同族第二处：首次生成 README 时写 `lib/api_docs.py`，从 `lib/` 解析会落到不存在的 `lib/lib/`。
- **为何长期未被发现**：门禁 `check-frontmatter.py` / `check-metadata-layering.py` **只校验 `source` 字段存在性，不校验值可达性**；`.meta/toml` 镜像不含 `source`。
- **反直觉之处**：现存 16 个分片的 `source` 全为 `../api_docs.py`——**产物是对的、生成器是错的**。此时「重跑生成器让产物与代码一致」是错误动作，会破坏 14 个正确溯源。正确方向是让代码回到产物的状态，修复后与全部 14 个非手写分片**零漂移**（这同时是最强验证）。
- **对第 4 条的影响**：`lib/README.md` 的 `source: "api_docs.py"` 语义不变（生成器来源），自举依赖仍在 ⇒ **第 4 条不因修复而解除**。

**遗留缺口（独立于归拢）**：溯源字段的「相对谁解析」与「锚点是否真实」无任何门禁覆盖。同一伪锚点模式全仓仅 `api_docs.py` 一处（未扩散），故暂不新增门禁；若后续出现第二处，须补 `source` 值可达性校验。

**验证判据**：`tests/governance/test_lib_import_contract.py` 迁移前后必须逐位一致（12-05 `knowledge`：20 passed / 9 skipped；12-07 `ps1`：26 passed / 1 failed → 27 passed / 0 failed，其中那条 failed 是预先记录的存量 bug 红灯）；全量 `pytest tests/` 的 failed/errors 清单必须逐位不变（12-07 实测：14 failures / 29 errors 零新增，tests 4909 → 4988）。

> ⚠️ **全量回归的汇总行可能被覆盖**：`pytest` 结尾若有 safe-delete guard 等插件输出，汇总行会被拼接吞掉（12-07 实测 `tail` 只见进度条）。**须用 `--junitxml` 精确提取 failures/errors 清单**，否则会误判为「零失败」。

> ⚠️ **判「零新增」必须跑基线，不能只看当前数字**：12-07 复核 `tests/docs` + `tests/governance` 得 2 failures + 1 error，若直接归因「我引入了 3 条」是错的——`git stash` 后重跑**同样 3 条且同名**（`test_doc_navbar_options` 存量）。基线先测才分得清「我引入的」与「存量」。全量 `pytest tests/` 在本机 5 分钟内跑不完会被 SIGTERM，**须按目录分组跑**。

**测试环境**：项目无 venv，用 `uv venv .temp/venv-py314 --python 3.14` + `uv pip install pytest pyyaml openpyxl markdown-it-py mdit-py-plugins sphinx myst-parser cryptography`；`tests/docs/sphinx_config` 依赖私有包 `mystx`，须 `--ignore` 排除。契约测试对缺失第三方依赖应 `skip` 而非 `fail`——契约只守护路径与符号。

**技术债解除条件**：剩余平铺模块中多数为枢纽，按上表判据**不应再动**；新增模块若满足「lib 外引用 ≤3 + 家族内聚（A 或 B）**且无模块级可变状态**」可按本范式归拢。另有独立问题：`ps1_test_cases` 是测试数据却放在生产库 `lib/` 中，长期应考虑迁往 `tests/`——但那会改变 `from lib.ps1_test_cases import` 公共 API，属独立决策。解除人：待定。

**2026-12-07 复核结论**：`lib/` 顶层 35 个平铺模块已全量按四形态判据重算引用面，**无新增可归拢家族**——`api_docs` 家族是唯一判据命中者，已被 V 证伪（见本文件上节）；其余候选（`adversarial_addendum`/`risk_interceptor`/`io_safety`/`cache`/`duplication`/`future_annotations`/`link_baseline`/`markdown_checker`/`process`）均**无家族内聚**（各自独立、跨前缀），`quality_rules`(ext 1) 与 `quality_report`(lib 内引用 10) 职责不同源，`python310_version_check`(374) / `cli`(64) / `rules`(6) / `spec_loader`(9) / `markdown`(15) / `atomic_write`(16) / `frontmatter`(22) / `project`(42) / `patterns`(8) 为枢纽。**本轮重组到此收敛：不是「没找到可动的」，而是「判据已穷尽且被证伪」。**
