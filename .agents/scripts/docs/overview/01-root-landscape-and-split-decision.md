---
id: "scripts-overview-root-landscape"
title: "根层全景与 11 域拆分决策"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/overview/01-root-landscape-and-split-decision.toml"
---
# 根层全景与 11 域拆分决策

## 根层全景（两轴正交，2026-12-07 二轮统一）

> **为什么合并成一张表**：早期本文用「11 域清单」与「子目录地图」两个章节分别描述两类目录，读者须自行映射两套世界观。二者实为**同一根层的两个正交分类轴**——轴 A（职责域）只覆盖一级脚本，轴 B（约束层）覆盖支撑/包目录，互不重叠。本表为唯一落点；各域清单见 [inventory/](../inventory/README.md)，约束下钻见 [constraints/](../constraints/README.md)。

**轴 A · 职责域（一级脚本，11 域，共 186 个 `.py`/`.ps1`/`.sh`/`.bat`/`.cmd`）**

数量口径＝**物理落点数**；`encoding-python` 另含 2 个留根脚本（概念归属 21），见留根说明。

| 子目录 | 职责域 | 物理落点 |
|---|---|---|
| `native-build/` | 原生扩展构建 | 11 |
| `wsl-container/` | WSL与容器运维 | 13 |
| `encoding-python/` | 编码与Python环境 | 19（+2 留根） |
| `git-repo/` | Git与仓库运维 | 22 |
| `spec-planning/` | Spec与规划 | 19 |
| `docs-metadata/` | 文档与元数据治理 | 44 |
| `knowledge-search/` | 知识库与检索 | 17 |
| `retro-methodology/` | 复盘与方法论 | 31 |
| `external-integration/` | 论坛与外部集成 | 4 |
| `mermaid/` | Mermaid专项 | 3 |
| `testing/` | 测试与验证 | 1 |

**轴 B · 支撑/包目录（17 个，按约束强度分层，非一级脚本）**

| 层 | 目录 | 约束 | 可动性 |
|---|---|---|---|
| 运行时根 | `lib/` | 241 个 py 以 `sys.path` 注入；148 处外部真引用 | ❌ 禁动（内部可重组） |
| 契约锚点 | `tests/`、`data/` | `test_layout_contract.py` 固化 `parents[1/2/4]`；1.3MB 基线 | ❌ 禁动 |
| 引用网 | `mdi/`、`hooks/`、`docs/`、`templates/`、`archive/`、`config/` | 真引用 4–24 处，可机械修复 | ⚠️ 可动，须同批修引用＋回归 |
| 独立工具包 | `forum_bot/`、`sg_dashboard/`、`gil-bench/`、`git-baidu-sync/`、`trae_edge_case_handler/` | 自包含，真引用 0–3 处 | ✅ 可动，收益≈0 |
| 长尾单文件 | `include/`、`shell/`、`logs/` | 各 1–2 文件；`logs/` 已 gitignore | ✅ 可动，收益≈0 |

**留根/非脚本条目（4 个，不属轴 A/B）**：`sitecustomize.py`（Python 启动自动加载，依赖 `sys.path` 根）、`constants.py`（被 `lib/` 11 处裸名 import）——两者概念归属 `encoding-python`，物理留根；`docker-cache`（50KB 无扩展名可执行文件，第一轮按扩展名过滤时未纳入 11 域，登记为分类盲区）；`requirements-dev.txt`（依赖清单）。

> **二级「族」是虚拟分组，不是物理目录（2026-12-07 二轮裁决）**：四个大域（文档与元数据治理/复盘与方法论/Git与仓库运维/Spec与规划）的清单表（见 [inventory/](../inventory/README.md)）有「族」列，按**真实职责**归类（`frontmatter`/`链接校验`/`行动闭环` 等），**不对应任何子目录**——文件仍平铺在域目录内。理由：2026-12-07 对抗审查实测，按动词前缀（check-/fix-）切族会打散职责，而按职责切出的族被枢纽脚本钉死（如 `check-links` 被 745 文件引用、`check-frontmatter` 137），84 个脚本里仅 13 个低引用叶子可安全移动，零散移动破坏族内聚且要再付一轮全仓引用重写。虚拟分组拿到定位收益、零路径成本。带「·枢纽」标记的脚本引用面 ≥30 文件，物理细分时须保留原位。解除条件：若某族长大到 ≥15 个脚本且枢纽占比下降，可重新评估该族物理化（届时复用第一轮 `migrate.py` 工具链并完整回归）；解除人：治理委员会。


## 为什么按 11 域物理拆分（2026-12-07 决策变更）

2026-12-05 曾判定「不做物理分目录」，依据是 186 个脚本引用密集、移动即大规模断链。2026-12-07 用户裁决改为物理拆分；执行前用七概念对抗审查确认三项前置条件：① `sitecustomize.py` / `constants.py` 因运行时加载机制必须留根；② 三种引用前缀（`.agents/scripts/`、`scripts/`、`./`）全量重写；③ Pester 与契约测试同步升级。拆分后 185 个脚本入 11 域、2 个留根，路径依赖统一 +1 层（`Path(__file__).parent` → `parents[1]`）。决策依据与审查记录见 `.temp/experiments/20261207-scripts-11dirs/review.md`（中间产物，不入库）。
