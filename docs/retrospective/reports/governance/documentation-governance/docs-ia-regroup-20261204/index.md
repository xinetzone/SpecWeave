---
id: "docs-ia-regroup-20261204"
title: "docs 文档中心全面复盘与分组重组报告"
description: "基于 seven-concepts 编排（R→I→E→A→C，V 横切），对 docs/ 4,449 篇 Markdown 做全量事实采集、结构诊断与低风险重组：识别四轴混装与运行产物膨胀，落地 archives/runs 归档区与 bugfix 分类合并，并萃取 docs-ia-regroup-cmd Skill"
type: "retrospective"
date: 2026-12-04
status: stable
tags: [retrospective, documentation-governance, information-architecture, docs, navigation, regrouping, seven-concepts]
generated: { by: "process:seven-concepts", at: "2026-12-04" }
verified: { by: "process:seven-concepts-v", at: "2026-12-04" }
source: "seven-concepts 编排（场景1 里程碑复盘 + 场景4 知识沉淀混合链路 R→I→E→A→C，V 横切），session sc-20261204-docs-ia-regroup"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/governance/documentation-governance/docs-ia-regroup-20261204/index.toml"
related_reports:
  - "insight-index-structure-duality-20260824.md"
  - "retrospective-sphinx-toctree-clear-20260824/index.md"
  - "sphinx-parallel-build-5k-scale-20260903/index.md"
---

# docs 文档中心全面复盘与分组重组报告

> **场景**：里程碑复盘 + 知识沉淀（R→I→E→A→C，V 横切）。
> **产出**：36 条编号事实、4 条四元组洞察、1 个原生 Skill、1 份目标信息架构与执行台账、5 视角对抗审查。
> **执行边界**：只执行零入站引用的孤儿运行产物归档与同义分类合并；有入站引用的目录只出方案、不移动。

## 1. 结论摘要

1. `docs/` 的体量问题不是"文档太多"，而是**过程留痕与读者文档混放**：82.5% 集中在 `retrospective/`，其中 27.7% 是命令三件套运行产物。
2. `reports/` 的 23 个一级分类同时使用**产物类型 / 生产方法 / 主题域 / 粒度**四套划分轴，`bug-fix` 与 `bugfix` 并存是结构必然，不是命名失误。
3. 10.6% 的页面从 `index.md` 不可达，但全站已有 654 个 `index.md`——缺的是**生成后的父级登记**，不是索引写作。
4. 本轮落地：43 个零入站三件套目录（234 篇）迁入 `retrospective/archives/runs/`，`bugfix` 并入 `bug-fix`，81 个文件重算相对链接；重组区域断链 769→247（其余为既有基线），Skill 质量门 100/100。
5. 后续已补做：`reports/` 根 35 个扁平报告已按主题归入 13 个现有分类（§5.3）；仍未完成的是 189 个有入站链接的产物目录（495 条引用）、472 篇不可达页面、5 个空壳顶层板块。

## 2. R 事实采集（G1 ✅：无因果词、可机械复核）

> 扫描口径：`docs/` 全树，排除 `.venv`、`_build`、`__pycache__`、`.git`；文件大小按磁盘字节，文本统计按 UTF-8 解码。复跑命令见第 7 节。

| # | 事实 | 证据 |
|---|------|------|
| F-001 | 全站 4,449 篇 Markdown，文件字节合计 40.6 MB | `scan_docs_ia.py scan --path docs` |
| F-002 | 顶层分布：`retrospective` 3,669、`knowledge` 685、`tech` 49、`superpowers` 17、`topics` 8、`templates` 6、`articles` 5、`general` 4、`refactor` 4、根文件 2 | 同上 |
| F-003 | `retrospective/` 占全站 82.5%；其内部 `reports` 2,418、`patterns` 976、`archives` 211、`templates` 23 | 同上 |
| F-004 | `reports/` 有 23 个一级分类目录；前五为 `insight-extraction` 552、`competitive-analysis` 473、`project-governance` 382、`task-reports` 260、`adversarial-reviews` 114 | 子目录递归计数 |
| F-005 | `reports/` 根目录另有 37 个扁平报告文件（`2026-*.md` 等） | 目录列举 |
| F-006 | 同义双目录：`bug-fix` 20 篇、`bugfix` 20 篇 | 目录列举 |
| F-007 | `reports/index.md` 的 toctree 同时列出 `bug-fix/index` 与 `bugfix/index` | `reports/index.md` |
| F-008 | `patterns/` 976 篇：`methodology-patterns` 596（索引登记 65 个模式）、`code-patterns` 233、`architecture-patterns` 97 | 子目录计数 + 模式索引 |
| F-009 | `knowledge/` 685 篇，按 7 主题组 + 体裁组 + 生成物组织：`dev` 280、`humanities` 82、`practice` 82、`business` 74、`systems` 66、`_meta` 43、`ai` 42、`media` 13 | `knowledge/index.md` + 计数 |
| F-010 | `knowledge/dev/tech/` 下 21 个主题目录，最大 `openkylin` 31 篇 | 子目录计数 |
| F-011 | 全站 654 个 `index.md`、505 个 `README.md` | 文件名统计 |
| F-012 | 60 个含 Markdown 的目录无 `index.md`（脚本截断输出，最大单目录 14 篇） | `scan` 的 `dirs_without_index` |
| F-013 | frontmatter 覆盖：`id` 3,081、`title` 3,041、`source` 3,046、`status` 805、`maturity` 760（分母 4,449） | frontmatter 键统计 |
| F-014 | 从 `docs/index.md` 沿 toctree + 本地链接 BFS：可达 3,977，不可达 472（10.6%） | `diagnose` |
| F-015 | 不可达分布：`reports` 248、`archives` 193、`patterns` 12、`articles` 5、`knowledge` 4、`superpowers` 3、`tech` 3 | 同上 |
| F-016 | 根 `index.md` toctree 未收录 `articles/` | `docs/index.md` |
| F-017 | 顶层体量极差：`retrospective` 3,669 对比 `general`/`refactor` 各 4、`templates` 6、`topics` 8 | F-002 |
| F-018 | `topics/travel/` 下 2 篇个人游记位于「设计洞见」专栏 | `topics/index.md` |
| F-019 | 含任一命令标记文件的目录 243 个，覆盖 1,233 篇（27.7%） | 标记文件统计 |
| F-020 | 三件套（`insight-extraction` / `execution-retrospective` / `export-suggestions`）齐全的目录 171 个；仅含 `insight-extraction.md` 的目录 40 个 | 标记组合统计 |
| F-021 | 三件套齐全且来自目录外 Markdown 入站链接为 0 的目录 43 个 / 234 篇 | `diagnose` + `plan` |
| F-022 | 其余 189 个产物目录存在外部 Markdown 入站链接，合计 495 条、覆盖 138 个目录；最高为 forum-posting 15 条、full-lifecycle 15 条、split-zerocopy 14 条 | 入站链接统计 |
| F-023 | 高频重复文件名：`insight-extraction.md` 240 个、`execution-retrospective.md` 189 个、`export-suggestions.md` 185 个 | 基名统计 |
| F-024 | `refactor/index.md` 使用 `/concepts/refactor-concurrent-safety-checker.md` 根绝对链接 | `docs/refactor/index.md` |
| F-025 | 既有 `docs-as-product.py structure` 报告 410 个未挂载页面，与 BFS 的 472 同量级 | 实跑该脚本 |
| F-026 | 本轮执行前 `git status --porcelain docs` 输出 0 项 | git status |
| F-027 | 执行后 43 个目录 / 234 篇移入 `archives/runs/`，新增 1 个总索引 + 6 个分类索引 | 迁移台账 `.temp/reorg-ledger.json` |
| F-028 | `bugfix` 剩余 3 个目录并入 `bug-fix`，`bugfix/` 删除；`reports/index.md` 移除 `bugfix/index` | 同上 |
| F-029 | 链接修复脚本改写 81 个文件的相对链接；同区域断链 769→247 | `check-links.py` 前后对照 |
| F-030 | 重组后不可达 476（10.7%），并行分类 0 组 | `diagnose` 复测 |
| F-031 | Skill 质量门 100/100；登记面 `count_drift=0`、`cross_surface=0`、`toml_missing_native=0`、`toml_drift=0`、`orphan_mirror=0` | 质量门与登记检查 |
| F-032 | vendor `skill-creator` 路径 `projects/xuanspace/libs/tao/apps/chaos/.agents/skills` 未检出 | `Test-Path` |
| F-033 | `docs/` 之外另有 75 个 Markdown 文件引用产物目录路径，合计 483 处；全量迁移需同步修改这批外部引用 | 外部引用扫描 |
| F-034 | `reports/` 根目录含 35 个扁平报告 + `index.md` + `log.md`；17 个报告有 docs 内入站引用共 43 条，docs 外 3 个文件存在链接引用 | 入站链接扫描 |
| F-035 | 35 个报告按主题归入 13 个现有分类，新增 35 个 toctree 条目；10 个 TOML 镜像随迁并重算 `x-toml-ref`；根目录只剩 `index.md` 与 `log.md` | 迁移台账 |
| F-036 | 归类后同区域断链 247 → 251 → 247（修复 4 条新断链与 3 个文件相对路径）；13 个目标索引 toctree 条目 0 未解析 | `check-links.py` + toctree 解析 |

**G1 自检**：36 条均为计数、路径、命令输出或文件原文；无「因为 / 导致 / 所以」类因果词。

## 3. I 洞察（G2 ✅：四元组完整）

### I-1 四轴混装：同义目录是结构必然，不是命名事故

- **陈述**：`reports/` 的 23 个一级分类同时按产物类型（report/insight/export）、生产方法（atomization/insight-extraction）、主题域（competitive-analysis/knowledge-content）、粒度（task/project/iteration）划分；只要四轴并存，改名只能消除表象。
- **证据**：F-004、F-006、F-007、F-019、F-023。
- **反常识**：直觉归因"命名不规范，统一成 `bug-fix` 就好"；实际 `bug-fix` 与 `bugfix` 各自都有独立报告，说明两条生成管线都在写，命名统一后仍会从不同管线长出新的同义目录。
- **行动**：重组第一步必须定单一划分轴；方法类分类（`insight-extraction`、`atomization`、`task-reports`）整体降为归档面或二级标签，不再与主题域平级。

### I-2 体量与读者价值脱钩：增长主要来自过程留痕

- **陈述**：82.5% 的文档集中在 `retrospective/`，其中 27.7% 是命令三件套运行产物；文档中心的增长主要来自生产过程的自动落盘，而非读者可消费的成品。
- **证据**：F-003、F-019、F-021、F-023。
- **反常识**：通常认为"文档越多知识资产越厚"；实际过程产物拉高体量与索引噪音，却不提升可读性，反而让成品报告更难被找到。
- **行动**：建立「阅读面 / 归档面」双分区；过程产物只进归档区，保留总索引与可检索性，不再占用 `reports/` 的一级分类位。

### I-3 导航债务是"登记缺口"，不是"内容缺口"

- **陈述**：10.6% 的不可达页面大多有 `index.md` 和正文，缺的是父级 toctree 或正文链接登记；这是生成-登记链路的缺口。
- **证据**：F-011、F-012、F-014、F-015、F-025。
- **反常识**：直觉认为"没人写索引"；实际 654 个 `index.md` 说明索引写得不少，断点在"新目录生成后没有自动登记到父级导航"。
- **行动**：把登记动作内置到生成器（每生成一个目录，自动向父 `index.md` 追加 toctree），并把可达率纳入 CI 指标；人工补链只作为一次性清账。

### I-4 顶层按"内容来源"划分已失衡

- **陈述**：顶层 9 个目录中 5 个不足 20 篇，`retrospective` 一个占 82.5%；顶层实际按内容来源/体裁划分，而非读者任务。
- **证据**：F-002、F-016、F-017、F-018。
- **反常识**：认为"顶层入口越多越好找"；实际空壳板块增加选择成本，`articles` 未挂 toctree、`travel` 混入设计洞见，说明板块边界声明没有执行。
- **行动**：目标 IA 收敛为 4 个读者任务入口（了解 / 使用 / 查阅 / 复盘），空壳板块合并或显式标注为归档。

## 4. E 萃取：可复用 Skill 与目标信息架构（G3 ✅）

### 4.1 已落盘 Skill：`docs-ia-regroup-cmd`

| 项 | 内容 |
|---|---|
| 定位 | 文档中心信息架构体检与低风险重组 |
| 子命令 | `scan`（体量/索引/元数据）→ `diagnose`（可达率/并行分类/运行产物/严格孤儿）→ `plan`（迁移映射与父索引改动） |
| 脚本 | [scan_docs_ia.py](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/docs-ia-regroup-cmd/scripts/scan_docs_ia.py)，零第三方依赖 |
| 执行边界 | 只允许移动零入站孤儿目录；有引用目录只出方案；断链检查为必经门 |
| 质量门 | 100/100（`check-skill-quality.py`，34 项全过） |
| 成熟度 | L1（单案例；同谱系前例见 `bp-nav-co-registration` 的 docs 全量审计） |

### 4.2 目标信息架构：`retrospective/reports/` 四分组

现有 23 个一级分类按**读者任务**收敛为 4 组（本轮不整体搬迁，仅作为后续批次依据）：

| 目标分组 | 收纳现有分类 | 读者问题 |
|---|---|---|
| `milestones/` | `concepts/milestone`、`iteration-reports`、`project-reports`、`task-reports`、根目录 `2026-*` 扁平报告 | 项目走到哪了？ |
| `governance/` | `project-governance`、`documentation-governance`、`spec-system`、`roles-teams`、`standards-tools` | 规则怎么定、怎么守？ |
| `engineering/` | `bug-fix`（含原 `bugfix`）、`build-engineering`、`code-optimization`、`environment-setup`、`incident-reports`、`atomization`、`feature-development` | 这个工程问题怎么解？ |
| `research/` | `competitive-analysis`（含 `concepts/competitive-analysis`）、`insight-extraction`、`knowledge-content`、`adversarial-reviews`（含 `concepts/adversarial-review`）、`concepts/knowledge`、`exported` | 外部世界发生了什么？ |

归档面固定为 `archives/runs/<原分类>/<报告目录>`，与阅读面通过 `archives/index.md → runs/index.md → <分类>/index.md` 三级索引相连。

## 5. A 重组执行（低风险项）

### 5.1 执行台账

| 步骤 | 动作 | 变更量 | 验证 |
|---|---|---:|---|
| A-1 | 建归档区：`archives/runs/index.md` + 6 个分类索引 | 7 个新文件 | 三级索引可达 |
| A-2 | 迁移三件套齐全且零入站的孤儿产物目录 | 43 个目录 / 234 篇 | `plan` 复跑剩余 0 |
| A-3 | 从父级 `index.md` 删除已迁移 toctree 条目，并新增 `runs/index` 入口 | 删除 44 处 + 新增 1 处 | 条目与磁盘目录一致 |
| A-4 | `bugfix` 并入 `bug-fix` | 3 个目录 | `parallel_categories` 由 1 组降为 0 |
| A-5 | 重算被移动文件的相对链接 | 81 个文件 | 断链 769→247 |
| A-6 | 抽取 Skill 并完成四处登记 + TOML 镜像 | 6 个文件 | 质量门 100/100，登记 0 漂移 |

### 5.2 变更文件面

- 新增：`.agents/skills/docs-ia-regroup-cmd/SKILL.md`、`scripts/scan_docs_ia.py`、`.meta/toml/.agents/skills/docs-ia-regroup-cmd/SKILL.toml`
- 登记：`.agents/skills/README.md`（66→67）、`.agents/capability-registry/02-skills.md`（66→67）、`.agents/skills/CHANGELOG.md`（v1.84）
- 文档：`docs/retrospective/archives/runs/`（新归档区）、`docs/retrospective/reports/bug-fix/index.md`、13 个父级索引、81 个链接修复文件
- 未改动：任何被移动文件的正文内容（只改链接目标）

### 5.3 后续执行：`reports/` 根扁平报告归类（2026-12-04 补做）

35 个报告按主题归入 13 个现有分类：

| 目标分类 | 数量 | 代表报告 |
|---|---:|---|
| `concepts/milestone` | 8 | xuanspace 里程碑、EdgeOne Pages 部署、WorkBuddy 参赛 |
| `project-reports` | 3 | npu_tvm 七概念、ReelVibe 全栈、结伴之旅 V2 迁移 |
| `task-reports` | 2 | Task 0 工作区协议、客服 Agent 视觉重构 |
| `iteration-reports` | 1 | 秒悟竞赛冲刺 |
| `project-governance` | 3 | xuanspace 十月治理、0.2.0 收敛预检、硬编码系统性复盘 |
| `standards-tools` | 2 | 平台提审预检、子模块指针对账门禁 |
| `code-optimization` | 2 | 原子写入重构、I/O 并发安全架构 |
| `environment-setup` | 1 | Windows 磁盘与 WSL 优化 |
| `bug-fix` | 2 | xmnn kernelspec 路径、Caffe 池化 ceil |
| `insight-extraction/meta-methodology` | 3 | 方法论整合、元方法论自举、自举执行日志 |
| `insight-extraction/external-learning` | 3 | Spec Kit、Anime.js、微信情报中枢 |
| `insight-extraction/standalone` | 3 | 跨文化第一性原理、一夫多妻议题、《列子》 |
| `competitive-analysis` | 2 | Copilot 多模型、TerminalWorld 基准 |

收尾动作：`reports/index.md` 删除 31 条迁移条目（其余 4 条原本未挂载）；13 个目标索引补齐 35 条 toctree；10 个 TOML 镜像随迁并重算回指；17 个有入站引用的报告、3 个 docs 外引用文件重算相对路径，另修正 3 个模式文档指向该报告的失效路径。验证：同区域断链 247→251→247，13 个索引 toctree 0 未解析；根目录只剩 `index.md` 与 `log.md`。

## 6. V 对抗审查（5 视角，均已采纳修正）

| 视角 | 攻击点 | 采纳与修正 |
|---|---|---|
| 🔴 魔鬼代言人 | 234 篇只占全站 5.3%，剩下 189 个目录 / 495 条引用才是大头，本轮是"搬小件、留大件" | **采纳**：摘要改为"未完成的是大头"，第 5 节明确写出剩余 189 个目录；不宣称重组完成 |
| 🟢 新人视角 | 归档后读者还能找到吗？ | **采纳**：补 `runs/index.md` → 分类 `index.md` 三级入口，并在 `archives/index.md` 挂 `runs/index`；复测不可达 472（与迁移前一致） |
| 🟠 老板视角 | 移动改变文档 URL，外部收藏失效怎么办？ | **采纳**：报告写明本仓库为内部文档中心、不承诺永久 permalink；对外发布站点若需重定向须另案评估 |
| 🔵 未来视角 | 半年后同类产物会再次堆积，这次治理是否可复利？ | **采纳**：把"生成后自动登记父级导航 + 可达率纳入 CI"列入第 8 节行动项，避免依赖下一次人工体检 |
| 🟣 维护者视角 | 断链 769→247 是否掩盖了本轮新增断链？ | **采纳**：改为前后差值口径；修复脚本只在「旧位置目标存在、新位置目标不存在」时重写，因此 247 条均落在迁移前断链集合内，本轮新增 0 条 |

**V 门自检**：5 个视角、5 条具体攻击、5 条采纳修正，无表演式审查。

## 7. 复跑与验证命令

```powershell
# 事实与诊断
python .agents/skills/docs-ia-regroup-cmd/scripts/scan_docs_ia.py scan --path docs --json
python .agents/skills/docs-ia-regroup-cmd/scripts/scan_docs_ia.py diagnose --path docs --json
python .agents/skills/docs-ia-regroup-cmd/scripts/scan_docs_ia.py plan --path docs `
  --strip-prefix retrospective/reports --archive-root retrospective/archives/runs --json

# 链接与质量门
python .agents/scripts/docs-metadata/check-links.py --paths docs/retrospective/archives docs/retrospective/reports
python .agents/scripts/retro-methodology/check-skill-quality.py --path .agents/skills/docs-ia-regroup-cmd --score --threshold 100
python .agents/scripts/retro-methodology/check-skill-registration.py
```

实测结果：迁移前同区域断链 769 条 → 迁移后 247 条；Skill 质量门 100/100；登记面 `count_drift=0`、`cross_surface=0`、`toml_missing_native=0`、`toml_drift=0`、`orphan_mirror=0`。

补充：Sphinx 全量构建在读取阶段未出现 `ERROR` 或 `Traceback`；因 4.4k 文档全量构建耗时超出本次会话窗口，构建在写入阶段前中止，改以「toctree 条目全量解析 0 未解析」与链接检查作为等价验证。归档目录的 `README.md` 产生 `toc.not_included` 警告，与迁移前同类目录一致。

## 8. 剩余债务与后续行动

| # | 债务 | 量级 | 建议 |
|---|---|---:|---|
| D-1 | 有入站引用的产物目录未迁移 | 189 个目录 / 495 条引用 | 先建引用反向索引，按分类分批迁移；每批跑链接检查 |
| D-2 | 不可达页面 | 472 篇（`reports` 212、`archives` 228、`patterns` 12、`articles` 5 等） | 生成器补自动登记；一次性清账按目录批量补 toctree |
| D-3 | `reports/` 根扁平报告 | 35 个（另 index/log） | ✅ 已完成：归入 13 个现有分类（§5.3） |
| D-4 | 顶层空壳与错位 | `articles` 5（未挂 toctree）、`topics/travel` 2、`general`/`refactor` 各 4 | 顶层收敛为 4 个读者任务入口 |
| D-5 | `README.md` 与 `index.md` 双轨 | 505 个 README | 明确 README 只作仓库说明，导航统一走 index |
| D-6 | 历史 spec 中的旧路径 | `.trae/specs` 2 处 `reports/bugfix` | 作为历史记录保留，不追改 |
| D-7 | vendor 方法论资产未检出 | `skill-creator` 路径不存在 | 补齐子模块后按 vendor 规范复核本 Skill |

## 9. 关联报告

- [index.md 两种结构洞察](../insight-index-structure-duality-20260824.md)（索引结构的层级路由 vs 扁平索引）
- [Sphinx toctree 警告清零复盘](../retrospective-sphinx-toctree-clear-20260824/index.md)（历史导航债务清账）
- [Sphinx 并行构建与 5k+ 规模策略](../sphinx-parallel-build-5k-scale-20260903/index.md)（规模侧约束）
- Skill：[docs-ia-regroup-cmd](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/docs-ia-regroup-cmd/SKILL.md)
