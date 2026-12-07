---
id: "scripts"
title: "Scripts 脚本目录"
x-toml-ref: "../../.meta/toml/.agents/scripts/README.toml"
---

# Scripts 脚本目录

`.agents/scripts/` 存放智能体自动化脚本与共享工具库（[lib/](lib/README.md)）。

> **导航主从关系（2026-12-07 更新，12-07 二轮补正，12-07 原子化）**：本文件是脚本的**唯一权威导航入口**，只保留导航与索引；分类明细已原子化至 [docs/](docs/README.md)（见下方「原子化文档导航」）。根层 28 个条目按**两轴正交**归类——11 个「职责域」收纳 186 个一级脚本，17 个「支撑/包目录」按约束强度分层，权威表见 [根层全景与 11 域拆分决策](docs/overview/01-root-landscape-and-split-decision.md)。另两处索引为专用视图，新增脚本须先登记 [_domains.json](_domains.json) 再落目录：
> - [_domains.json](_domains.json)：机器可读的「脚本名→域 slug」契约，新增/迁移脚本的唯一登记面；
> - [capability-registry/01-scripts.md](../contract/capability-registry/01-scripts.md)：按「触发关键词」检索的补充视图，不重复维护全量清单；
> - [GROUPING-INVENTORY.md](../GROUPING-INVENTORY.md)：`generate-agents-grouping.py` 的机器盘点产物，自动覆写。

## 原子化文档导航

### 概览与决策（`docs/overview/`）

| 文档 | 主题 |
|---|---|
| [01-root-landscape-and-split-decision.md](docs/overview/01-root-landscape-and-split-decision.md) | 根层全景（两轴正交）+ 为什么按 11 域物理拆分 |
| [02-task-inverted-index.md](docs/overview/02-task-inverted-index.md) | 按任务找脚本（倒排入口） |
| [03-confusable-script-pairs.md](docs/overview/03-confusable-script-pairs.md) | 最容易混淆的脚本对 |

### 一级脚本全量清单（`docs/inventory/`）

11 个域互斥且穷尽，覆盖全部 186 个一级脚本（.py/.ps1/.sh/.bat/.cmd）。域是**职责**划分，不是文件扩展名或动词前缀。

| 文档 | 职责域 | 脚本数 |
|---|---|---|
| [01-native-build.md](docs/inventory/01-native-build.md) | 原生扩展构建 | 11 |
| [02-wsl-container.md](docs/inventory/02-wsl-container.md) | WSL与容器运维 | 13 |
| [03-encoding-python.md](docs/inventory/03-encoding-python.md) | 编码与Python环境 | 21（物理落点 19 + 留根 2） |
| [04-git-repo.md](docs/inventory/04-git-repo.md) | Git与仓库运维 | 22 |
| [05-spec-planning.md](docs/inventory/05-spec-planning.md) | Spec与规划 | 19 |
| [06-docs-metadata.md](docs/inventory/06-docs-metadata.md) | 文档与元数据治理 | 44 |
| [07-knowledge-search.md](docs/inventory/07-knowledge-search.md) | 知识库与检索 | 17 |
| [08-retro-methodology.md](docs/inventory/08-retro-methodology.md) | 复盘与方法论 | 31 |
| [09-misc-domains.md](docs/inventory/09-misc-domains.md) | 论坛与外部集成 / Mermaid专项 / 测试与验证 | 4 / 3 / 1 |

### 支撑目录约束与重组（`docs/constraints/`）

| 文档 | 主题 |
|---|---|
| [01-support-dir-constraints.md](docs/constraints/01-support-dir-constraints.md) | 支撑/包目录（轴 B 下钻）+ 移动前必知的 5 项隐藏约束 |
| [02-lib-thin-entry-shim.md](docs/constraints/02-lib-thin-entry-shim.md) | `lib/` 内部重组范式：thin-entry-shim |
| [03-api-docs-shim-blocked.md](docs/constraints/03-api-docs-shim-blocked.md) | `api_docs` + `_api_modules_data`：判据命中但垫片被 V 证伪 |
| [04-native-build-tool-family.md](docs/constraints/04-native-build-tool-family.md) | 原生扩展构建工具族（归属待定，勿归档） |
| [05-integration-gaps.md](docs/constraints/05-integration-gaps.md) | 已知接入缺口 |

## 深入阅读：分类用法文档

以下文档按旧分类给出脚本的详细用法（含参数示例），与 `docs/inventory/` 职责域清单互补——前者讲「怎么用」，后者讲「有哪些」。

| 文档 | 主题 |
|---|---|
| [docs/usage/01-check-scripts.md](docs/usage/01-check-scripts.md) | 检查类脚本详解 |
| [docs/usage/02-generate-build-scripts.md](docs/usage/02-generate-build-scripts.md) | 生成与构建脚本详解 |
| [docs/usage/03-git-ci-scripts.md](docs/usage/03-git-ci-scripts.md) | Git 与 CI 脚本详解 |
| [docs/usage/04-fix-scripts.md](docs/usage/04-fix-scripts.md) | 批量修复与分析脚本详解 |
| [docs/maintenance/01-generate-readme-testing.md](docs/maintenance/01-generate-readme-testing.md) | `generate-readme.py` 维护与验证 |
| [mdi/PATTERN-APPLICATION.md](mdi/PATTERN-APPLICATION.md) | MDI 模式应用指南 |

## 相关模式

- [工具工作流组合](../../docs/retrospective/patterns/methodology-patterns/tools-automation/tool-workflow-composition.md)
- [工具链成熟度](../../docs/retrospective/patterns/methodology-patterns/tools-automation/toolchain-maturity.md)
- [共享库引力定律](../../docs/retrospective/patterns/methodology-patterns/tools-automation/shared-lib-gravity.md)
