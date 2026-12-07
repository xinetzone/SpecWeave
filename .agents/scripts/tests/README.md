# 测试套件目录（`.agents/scripts/tests`）

本目录是 SpecWeave 全部 Python 脚本的 pytest 测试套件，`pytest.ini` 的 `testpaths` 锁定在此。2026-12-05 按「被测物族」完成分组重构：根级不再平铺测试文件，一级目录只表示主题族。

## 1. 目录导航

| 组 | 覆盖对象 | 规模 |
|---|---|---|
| `checks/` | `check-*.py` 门禁脚本 + `lib/checks/*` 通用检查单元 | 24 |
| `links/` | 链接门禁、链接修复、file:/// 归一 | 8 |
| `mermaid/` | Mermaid 校验、修复、基线比对 | 6 |
| `docs/` | 文档流水线：docgen、导航、README 生成、API 文档、知识图谱、xlsx 报告 | 14 + `sphinx_config/` |
| `frontmatter/` | 元数据、YAML 严格性、frontmatter 修复器 | 5 + `migrate/` |
| `specs/` | 规格加载、spec-tool、宿主桥接、L0-L3 豁免 | 6 |
| `guardrails/` | 阶段守卫（runtime / state / interceptor / strict） | 4 + `boundary/` |
| `patterns/` | 模式库分类、统计、报告、升级、模板对齐 | 12 |
| `mdi/` | Markdown Interface：`parser/` `validator/` `generator/` `fence_codeblocks/` + 版本联动 | 37 |
| `governance/` | 治理审计、统计声明核对、质量工具、七概念共享库、套件自身布局契约 | 8 + `trigger_matching/` |
| `runtime/` | 基础设施：原子写、文件锁、多进程、Python 3.14 API、基准、冒烟 | 16 |
| `conflict/` | 多智能体冲突仲裁（基础 / 边界 / 边角 / 压力） | 4 |
| `powershell/` | Pester 用例与 ps1 语法矩阵（含 `ps1_syntax_cases.json` 夹具） | 7 |
| `demos/` | 演示与集成脚本，**不被 pytest 收集** | 4 |
| `references/` | 测试说明文档（跨平台用例矩阵、ps1 语法报告） | 2 |

## 2. 命名与放置约定

- 文件命名 `test_<被测模块或脚本>.py`，下划线风格；PowerShell 用例保留 `<模块>.Tests.ps1`。
- 组目录名一律为**主题词**（`checks`、`links`、`mdi`），不再使用 `test_` 前缀。
- **组目录名不得与 `.agents/scripts` 顶层模块同名**：脚本目录在 `sys.path` 中，同名目录（含 `__init__.py`）会遮蔽真实模块。踩过的坑：`governance/trigger_matcher/` 遮蔽了 `.agents/scripts/retro-methodology/trigger_matcher.py`，导致 `ImportError: cannot import name 'TriggerTier'`，已改名为 `trigger_matching/`。
- 组目录默认不加 `__init__.py`；只有原本就是包（共享 `conftest.py` / `helpers.py`）的子目录保留。
- 非 pytest 产物（演示脚本、Pester、说明文档）放入对应组，不留在根级。

## 3. 路径锚点约定

每个测试文件按需从 `__file__` 向上定位 `SCRIPTS_DIR` / 仓库根，历史写法是固定层数的 `parent.parent` / `parents[N]`。因此**移动文件必须同步调整层数**，否则导入与脚本路径会静默失效。

两条硬约束：

1. 共享库定位一律用「向上找 `lib/` 目录」的循环，不用固定层数。
2. 移动或新增测试文件后运行 `pytest .agents/scripts/tests/governance/test_layout_contract.py`，它会逐文件解析锚点表达式并断言解析结果，同时拒绝根级出现未分组的测试文件，防止层数与布局再次漂移。

## 4. 运行方式

```bash
pytest                                   # 全量（testpaths 已锁定本目录）
pytest .agents/scripts/tests/checks       # 单组
pytest .agents/scripts/tests/checks/test_check_links_baseline.py::test_case_name
pytest --cov                             # 覆盖率，source = .agents/scripts
```

CI 在 `.agents/scripts` 工作目录下执行 `python -m pytest tests/ -v --cov=.`，分组不影响收集。

## 5. 已知限制

- `docs/sphinx_config/` 需要 Sphinx 依赖；未安装时该子目录在本地采集阶段报 `ImportError`，属环境问题，不是回归。
- 本地基线（2026-12-05，Anaconda Python 3.13.9 / pytest 8.4.2）：`4653 passed, 5 failed, 97 skipped`（排除 `docs/sphinx_config/`）。5 个失败为既有内容/环境问题，与本分组重构无关。

## 相关

- 父级入口：[../README.md](../README.md)
- 能力登记：[../../capability-registry/01-scripts.md](../../contract/capability-registry/01-scripts.md)
- 开发规范：[../../../docs/tech/references/development-standards.md](../../../docs/tech/references/development-standards.md)
