---
id: "agents-directory-regrouping-review-20261204"
title: ".agents 目录全面复盘与分组重组方案：27 个顶层目录、7759 个文件与 1338 条路径引用"
created: 2026-12-04
scenario: forward-looking-scheme-review
methodology: seven-concepts R→I→F→V→A→C
session: sc-20261204-agents-regrouping
scope: project
source: "对 .agents 的只读实测（Path.rglob 全量清点 7759 文件 / git ls-files / check-links.py --path .agents / 全仓 6061 个 md 的链接与引用计数）+ AGENTS.md、.agents/README.md、governance-layers.md、subdirectory-responsibilities.md、commands/retrospective.md、seven-concepts-cmd/references/compiled-methodology.md 磁盘原文比对"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/governance/project-governance/agents-directory-regrouping-review-20261204.toml"
tags: [agents-directory, regrouping, information-architecture, link-baseline, governance, seven-concepts]
---

# .agents 目录全面复盘与分组重组方案

> **口径要点**：本报告回答两件事——**`.agents/` 现在是什么**，以及**按什么顺序重组它而不扯断引用**。
> 全部数字来自 2026-12-04 在本仓库的**只读实测**，复跑命令见「附录 A」，事实台账见 §2（F-01 – F-32）。
> **本轮边界**：只新增一份报告、一份 TOML 镜像与三处索引登记；**不移动、不删除、不重命名任何 `.agents/` 条目**。§7–§8 的分组方案全部为**待批准提案**，物理执行需用户单独授权。
> **链路判据**：用户请求含「分组重组」，该活动尚未落地，按「事未发生不做复盘」改判为**前瞻方案审查 R→I→F→V→A→C**（含 F 则 V 强制）。R 阶段复盘的对象是 `.agents` 已形成的结构事实，不是重组过程。

> **执行更新（2026-12-04 20:28，用户「继续推进」后）**：B0–B4 已落地，B5 顶层物理重排仍待授权。断链基线 **10→3**（修 7 / 登记 3）；新增 `.agents/GROUPING.md` 逻辑分组注册层与 TOML 镜像；收敛 2 处真偏差，并**订正前版 F-16/F-17 的 3 处口径误判**；14 个在途修改文件（12 个他方 WIP + 2 个上轮索引登记）经 mtime 实证未被触碰。并发工作树下先挂起 C 阶段；20:40 用户授权隔离暂存后已按三个逻辑变更原子提交（哈希以 `git log` 验真为准），见 §10.7。详见 §10。

## 结论速览

| 问题 | 结论 |
|---|---|
| `.agents` 是什么 | 物理上是**工具代码仓**：`skills/` + `scripts/` 合计 7286 个文件，占 93.9%；规范类 md 不足 300 个 |
| 顶层 27 个目录怎么来的 | 同层混用至少 4 种划分轴（体裁 / 组织形态 / 资产类型 / 运行时状态），8 个目录未进入 README 目录树 |
| 重组的最大成本 | 不是移动文件，是引用：全仓 24767 条相对链接、1338 条显式点名 `.agents/<dir>/`；存量 10 个断链尚未清零 |
| 建议怎么重组 | **先逻辑分组、后物理分组**：G1–G5 五组注册层零移动；物理迁移列阶段 B，逐批双解析验证 |
| 本轮是否动目录 | 否。遵循同日 `root-directory-governance-audit-20261204.md` 先例：复盘 + 提案，物理变更待单独授权。**执行更新**：B0–B4 已落地（新增文件 + 干净路径行级修改），仍无移动 / 删除 / 重命名；B5 物理重排待授权，见 §10 |
| 质量门 | G1 通过（32 条事实，无因果词）· G2 通过（4 条四元组洞察）· V 通过（4 视角 7 条意见，采纳 7 条）· G4 通过（5 条原子行动项） |

## §1 链路、术语与执行日志

| 术语 | 含义 |
|---|---|
| R / I / F / V / A / C | 复盘 / 洞察 / 第一性原理 / 对抗审查 / 原子化 / 原子提交 |
| G1–G4 | 事实无因果词 / 洞察四元组完整 / 模式可迁移 / 行动项原子化 |
| 字符串引用热度 | 全仓 md 正文里 `.agents/<dir>/` 字符串的出现次数（含纯文本提及） |
| 精确链接数 | Markdown 内联链接的目标字段中显式含 `.agents/<dir>/` 的条数 |
| 双解析 | 内联链接与 Sphinx `{toctree}` 条目**分别**解析；toctree 条目不带 `.md` |

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0  | event=CMD_START           | session=sc-20261204-agents-regrouping | msg=方法论编排开始：.agents 全面复盘+洞察+分组重组 | ctx={"scenario":"forward-looking-scheme-review","topic":"agents-regrouping","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1  | event=SCENARIO_DETECTED    | session=sc-20261204-agents-regrouping | msg=命中「复盘」与「重组」；重组活动未落地，改判前瞻方案审查 | ctx={"matched":["复盘","洞察","分组重组"],"override":"事未发生不做复盘"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2  | event=CHAIN_SELECTED       | session=sc-20261204-agents-regrouping | msg=R→I→F→V→A→C | ctx={"chain":["R","I","F","V","A","C"],"V":"mandatory-after-F"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=R1  | event=CONCEPT_COMPLETED    | session=sc-20261204-agents-regrouping | msg=事实台账 32 条 | ctx={"facts":32,"sources":["rglob","git-ls-files","check-links.py","link-scan"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G1  | event=GATE_PASSED          | session=sc-20261204-agents-regrouping | msg=32 条事实、无因果词、口径机械比对一致 | ctx={"facts":32,"causal_words":0}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=I1  | event=CONCEPT_COMPLETED    | session=sc-20261204-agents-regrouping | msg=4 条四元组洞察 | ctx={"insights":4}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G2  | event=GATE_PASSED          | session=sc-20261204-agents-regrouping | msg=四元组完整、维度独立 | ctx={"insights":4}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=F1  | event=CONCEPT_COMPLETED    | session=sc-20261204-agents-regrouping | msg=5 条公理 + 4 条假设剥离 | ctx={"axioms":5,"assumptions_stripped":4}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V1  | event=CONCEPT_COMPLETED    | session=sc-20261204-agents-regrouping | msg=4 视角 7 条意见，采纳 7 条 | ctx={"opinions":7,"adopted":7}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=A1  | event=CONCEPT_COMPLETED    | session=sc-20261204-agents-regrouping | msg=6 个原子批次 B0-B5 | ctx={"batches":6}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G4  | event=GATE_PASSED          | session=sc-20261204-agents-regrouping | msg=5 条行动项含 Owner 与验收标准 | ctx={"actions":5}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED      | session=sc-20261204-agents-regrouping | msg=报告落盘，物理重组待授权 | ctx={"deliverable":"1 report + 1 toml + 3 index registrations"}
```

## §2 R 阶段：事实台账（F-01 – F-32）

> 本节只记可验证的客观陈述，不含因果与判断词。每条均可由附录 A 的命令复跑。

### A 组 · 体量与构成

| # | 事实 | 来源 |
|---|---|---|
| F-01 | `.agents/` 下物理文件 7759 个；其中 `.md` 1575、`.py` 953 | A-1 |
| F-02 | 顶层目录 27 个；根级散落文件 10 个（9 个 `.md` + `.stats-cache.json`） | A-1 / A-5 |
| F-03 | `skills/` 4647 个文件、`scripts/` 2639 个文件；两者合计 7286，占 7759 的 93.9% | A-1 |
| F-04 | `skills/` 含 239 个子目录、238 个 `SKILL.md`、3 个根级散落文件（CHANGELOG.md / README.md / SKILL-TEMPLATE.md） | A-2 / A-6 |
| F-05 | `scripts/` 含 19 个子目录、198 个根级散落文件；全目录 `.py` 共 686 个，根级 `.py` 152 个 | A-2 / A-6 |
| F-06 | `scripts/` 子目录文件数前四位：`lib` 1008、`tests` 742、`__pycache__` 290、`mdi` 232 | A-2 |

### B 组 · 治理完整性

| # | 事实 | 来源 |
|---|---|---|
| F-07 | 27 个顶层目录中 18 个含 `README.md`，9 个不含 | A-3 |
| F-08 | 27 个顶层目录中 0 个含 `AGENTS.md` | A-3 |
| F-09 | `.agents/README.md` 目录树声明 19 个目录；实际 27 个；实际未列入声明 8 个：`.cache`、`.temp`、`cache`、`capability-registry`、`cmake`、`logs`、`reports`、`vendor-integration`；声明但不存在 0 个 | A-4 |
| F-10 | 1575 个 md 中 900 个以 `---` 起始（57.1%），675 个无 frontmatter；无 frontmatter 的 635 个位于 `skills/` | A-3 |
| F-11 | 两组同名对：`capability-registry.md` ↔ `capability-registry/`、`VENDOR-INTEGRATION.md` ↔ `vendor-integration/` | A-3 |
| F-12 | `capability-registry/` 含 4 个编号 md（01–04），`vendor-integration/` 含 7 个编号 md（01–07）；`capability-registry.md` 40 行、`VENDOR-INTEGRATION.md` 31 行 | A-7 |
| F-13 | `governance-layers.md` 定义 Core / Tools 双层模型与单向依赖（Tools → Core）；`subdirectory-responsibilities.md` 列出 20 个目录的职责 | 磁盘原文 |

### C 组 · 声明与实测

| # | 事实 | 来源 |
|---|---|---|
| F-14 | `.agents/README.md` 写「169 个技能目录」，实测 239 个子目录 / 238 个 `SKILL.md` | A-6 |
| F-15 | `.agents/README.md` 写「650+Python 脚本」，`subdirectory-responsibilities.md` 同，实测全目录 `.py` 686 个 | A-6 |
| F-16 | `subdirectory-responsibilities.md` 写「136 个规则文件」，实测 `rules/` 137 个 md；写「15 个指令集」，实测 `commands/` 16 个 md | A-6 |
| F-17 | 根 `AGENTS.md` 写「7 个角色定义」，实测 `roles/` 12 个 md；`.agents/README.md` 写「AGENTS.md 约 100 行」，实测 177 行 | A-8 |
| F-18 | `.agents/README.md` 137 行、`context-routing.md` 138 行 | A-8 |

### D 组 · 引用与链接

| # | 事实 | 来源 |
|---|---|---|
| F-19 | 全仓扫描 6061 个 md；字符串引用热度前五位：`scripts` 2615、`skills` 1141、`rules` 449、`templates` 342、`commands` 278 | A-4 |
| F-20 | 字符串引用热度为 0 的目录 2 个：`.temp`、`brand` | A-4 |
| F-21 | 未列入 README 声明的目录中，`.cache` 11 次、`logs` 9 次、`vendor-integration` 7 次、`cache` 6 次、`cmake` 4 次、`reports` 2 次字符串引用 | A-4 |
| F-22 | 全仓相对链接 24767 条；其中 1338 条链接目标显式含 `.agents/<dir>/` | A-4 |
| F-23 | 精确链接数前八位：`scripts` 592、`skills` 157、`templates` 155、`rules` 124、`commands` 89、`protocols` 69、`checklists` 35、`roles` 28 | A-4 |
| F-24 | `skills/` 239 个子目录按名称族计数：其他 97、治理自检 46、`*-cmd` 30、文档体裁 21、`*-design` 18、第三方平台 17、`local-*` 10（合计 239） | A-4 |
| F-25 | `scripts/` 198 个根级文件名前缀计数：`check` 61、`fix` 14、`generate` 10、`build` 7、`spec` 7、`verify` 6 | A-4 |

### E 组 · Git、运行时与门禁基线

| # | 事实 | 来源 |
|---|---|---|
| F-26 | `git ls-files .agents` 5792 条；`git status --porcelain -- .agents` 7 条；触及 `.agents` 的提交 1572 次 | A-5 |
| F-27 | 最近一次触及 `.agents` 的提交 `2cb1cf5ba`，时间 2026-12-04 17:02:37 +0800，标题「refactor(docs): 将复盘报告归入四组并收敛顶层板块」 | A-5 |
| F-28 | 物理文件 7759 与 git 跟踪 5792 的差为 1967；`.gitignore` 第 20 行忽略 `__pycache__/`、第 36 行忽略 `.agents/.stats-cache.json`、第 153 行忽略 `.coverage` | A-5 / A-9 |
| F-29 | 运行时目录内容：`.cache` 2 文件、`cache` 2 文件、`logs` 1 文件（`.gitkeep`）、`reports` 1 文件（`sg-dashboard.html`）、`.temp` 0 文件；`cmake` 2 个 `.cmake` 文件、`brand` 6 个静态资源 | A-9 |
| F-30 | `check-links.py --path .agents` 扫描 1567 个 md、4863 条内联链接、975 条外部链接、3888 条本地引用；失败 10 个断链，另有 4 条目录链接警告 | A-10 |
| F-31 | 10 个断链目标全部位于 `docs/retrospective/reports/` 下：`insight-extraction/` 3 条、`competitive-analysis/` 7 条；断链来源分布 `templates/` 6、`capabilities/` 1、`checklists/` 1、`commands/` 1、`skills/retrospective-cmd/` 1 | A-10 |
| F-32 | `docs/retrospective/reports/` 顶层为 engineering / governance / milestones / research 四组（274 / 460 / 427 / 1017 个 md）；`commands/retrospective.md` 写的 `reports/project-governance/` 路径在该顶层下不存在，实际为 `reports/governance/project-governance/`；根 `AGENTS.md` 第 177 行指向的 `agents-manifest-changelog-archive.md` 文件不存在 | A-11 |

### G1 自检

- [x] 事实 32 条（≥20）
- [x] 无「因为 / 所以 / 导致 / 错误 / 失误」等因果与判断词
- [x] 每条可追溯到附录 A 的具名命令或磁盘原文
- [x] 数字、路径、提交号、时间戳完整
- [x] 无原文未提及的内容
- [x] **同族口径机械比对**：§2、§11、结论速览中的关键计数逐词一致（32 条事实 / 4 条洞察 / 7 条意见 / 6 个批次 / 5 条行动项 / 10 个断链 / 1338 条引用）

## §3 I 阶段：四条洞察（G2 四元组）

### 洞察 I-1 · 体量结构：规范容器里装着的代码仓

- **陈述**：`.agents/` 的物理构成与 `governance-layers.md` 的 Core/Tools 双层描述不匹配；分层契约标注的是 27 个目录的职责，而 93.9% 的文件量集中在两个**内部未再分组**的巨型目录里。
- **证据**：F-01、F-03、F-04、F-05、F-06、F-13、F-24、F-25。
- **反常识**：默认假设「`.agents` 是规范库，按规范体裁重排顶层目录就够了」。实测表明顶层重排只触及不到 6% 的文件；`skills/` 的 239 个子目录混装 7 个命名族、`scripts/` 的 198 个散落文件混装 20+ 个前缀族，这两处才是体量主体。
- **行动**：分组重组做**两级**——顶层按链路角色分桶，同时在 `skills/` 与 `scripts/` 内部各建一层分组索引；只重排 27 个顶层目录的方案不计入完成。

### 洞察 I-2 · 划分轴：27 个目录不是太多，是轴太多

- **陈述**：同一层级并列了至少 4 种划分轴——体裁（`rules`/`commands`/`protocols`/`workflows`/`templates`/`checklists`）、组织形态（`roles`/`modules`/`teams`/`worlds`/`systems`/`cases`）、资产类型（`brand`/`cmake`/`config`）、运行时状态（`.cache`/`cache`/`logs`/`reports`/`.temp`）。项目已沉淀的判据是「同一层只允许一种划分轴」。
- **证据**：F-02、F-07、F-09、F-11、F-12、F-20、F-29。
- **反常识**：默认假设「目录多 = 乱，合并即可」。实测里两组同名对（`capability-registry.md` ↔ `capability-registry/`）并非重复文件，而是「入口文件 + 编号章节目录」的原子化产物——模式存在但无一处声明；合并目录会抹掉这个模式，轴歧义反而加剧。8 个未登记目录中有 5 个是可再生成的运行时产物，它们本就不该参与路由轴。
- **行动**：先做**轴归一**（顶层统一到「链路角色」单轴），再消解同名对（补声明而非合并），最后把运行时产物整体移出路由层。

### 洞察 I-3 · 引用成本：上一次同类重组留下的 10 个断链还没修

- **陈述**：全仓 24767 条相对链接中 1338 条显式点名 `.agents/<dir>/`，精确链接里 `scripts` 592、`templates` 155、`rules` 124；同日 17:02 的「四组收敛」提交之后，`.agents` 内仍有 10 个指向旧 `reports/` 分组路径的断链，另有 4 条目录链接警告。
- **证据**：F-19、F-22、F-23、F-27、F-30、F-31、F-32。
- **反常识**：默认假设「重组 = `git mv` + 改索引」。实际上索引至少 4 份且口径已分叉（README 目录树 19 个 / 实际 27 个；169 技能 / 239 目录；约 100 行 / 177 行）；Sphinx `{toctree}` 条目不带 `.md`，只替换「旧名.md」会漏掉全部 toctree 形成静默断链，而 `check-links.py` 不解析 toctree。刚发生的同类重组已经证明这一路径会产生残留。
- **行动**：物理迁移前先建引用反查索引（仓库已有 `scripts/docs-metadata/build-ref-index.py`），把「内联链接解析 0 失败 + toctree 解析 0 失败 + 无孤儿页」设为硬门；B0 批次先清零存量 10 个断链。

### 洞察 I-4 · 门禁作用域：57.1% 的 frontmatter 覆盖率与 1967 个不计入 git 的文件

- **陈述**：675 个 md 无 frontmatter（其中 635 个在 `skills/`）；同时 1967 个物理文件被 gitignore 忽略，`Path.rglob` 与 `git ls-files` 两个口径相差 1967。
- **证据**：F-10、F-26、F-28、F-29、F-30。
- **反常识**：默认假设「有门禁就安全」。门禁的作用域由它扫描哪里决定；此外任何基于文件系统遍历的盘点都会把缓存计入分母，与 git 口径不可直接比较。
- **行动**：统一统计口径为 `git ls-files`，在分组注册文件里显式列出 5 类被排除产物；把「门禁作用域清单」作为 B0 的一项交付。

### G2 自检

- [x] 4 条洞察（≥3），维度独立：体量结构 / 划分轴 / 引用成本 / 门禁作用域
- [x] 每条含陈述 + F 编号证据 + 反常识 + 具体行动
- [x] 行动指向可执行行为（两级分组 / 轴归一 / 双解析硬门 / 口径统一），非空泛口号

## §4 F 阶段：第一性原理

### 公理

| # | 公理 | 依据 |
|---|---|---|
| AX-1 | `.agents` 的唯一存在理由：让任意智能体在一次启动中，用最小 token 找到「此刻该读的规范」与「此刻可调用的工具」 | 根 `AGENTS.md` 启动协议、L0/L1/L2 渐进披露 |
| AX-2 | 目录的第一职能是**路由**，不是归档 | `AGENTS.md`「入口 ↔ 容器」关系 |
| AX-3 | 路由的代价由引用承担；任何路径变更都必须可机械重写并双解析验证 | F-22、F-30、F-32 |
| AX-4 | 可再生成、永不作为信源的文件不进入路由层 | 根 `AGENTS.md` 对非版本控制工作区的三条硬约束 |
| AX-5 | Core → Tools 单向依赖不可违背；重组只能改变分组的**表达**，不能改变依赖方向 | `governance-layers.md` |

### 假设剥离

| 假设 | 判定 | 依据 |
|---|---|---|
| H1「目录名即职责」 | 剥离 | `brand/`、`cmake/`、`cache/` 分别是品牌资产、构建片段与运行时缓存，不承载规范职责（F-29） |
| H2「顶层目录越少越好」 | 剥离 | 成本来自 1338 条引用与轴歧义，不来自数量（F-22、F-11） |
| H3「Core/Tools 标注已落地到物理结构」 | 剥离 | 标注只存在于 README 文本；9 个顶层目录无 README、0 个有 AGENTS.md（F-07、F-08、F-13） |
| H4「重组应一次做完」 | 剥离 | 1572 次提交、当日 17:02 仍在变更，属全活跃区；一次性迁移与原子提交规范冲突（F-26、F-27） |

### 自下而上重构

由 AX-1 与 AX-2 推出：分组的唯一合法轴是**「在启动 / 执行链路中的角色」**。由 AX-3 推出：改路径前必须先有引用反查与基线清零；由 AX-4 推出：运行时产物先隔离；由 AX-5 推出：G1+G2 组对应 Core、G3 对应 Tools，依赖方向保持单向。

结论是**两阶段结构**：阶段 A 建立零移动的逻辑分组注册层，阶段 B 才在审批后按批次做物理迁移。这不是折中，是 AX-3 在当前基线（10 个未清零断链）下的直接推论。

## §5 分组重组方案（G1–G5）

### 单轴定义

**顶层唯一划分轴 = 在智能体启动 / 执行链路中的角色**。每个目录只归一组，判定顺序自上而下，先命中者胜。

| 组 | 角色 | 现有目录 | 放入判据 | 现有文件示例 | 不放什么 |
|---|---|---|---|---|---|
| **G1 契约与路由** | 启动时必读，决定「读什么」 | 根级 9 个 md、`capabilities/`、`capability-registry/` | 定义启动协议、路由表、能力索引、分层契约 | `context-routing.md`、`global-core-rules.md` | 具体规则正文、可执行脚本 |
| **G2 规范定义** | 被 G1 索引，定义「应该怎么做」 | `roles/`、`rules/`、`protocols/`、`commands/`、`workflows/`、`tools/`、`modules/`、`systems/`、`worlds/`、`teams/`、`cases/`、`checklists/`、`templates/`、`prompts/` | 纯规范 / 模板 / 提示词，无独立可执行实现 | `rules/content-sensitivity-precheck.md` | 可 `python`/`ps1` 直接运行的文件 |
| **G3 能力供给** | 被 G1 索引，提供「可调用什么」 | `skills/`、`scripts/` | 含可执行实现或 SKILL.md | `scripts/docs-metadata/check-links.py`、`skills/ci-check-cmd/SKILL.md` | 规范正文、运行时缓存 |
| **G4 配置与静态资产** | 不参与路由，被引用 | `config/`、`brand/`、`cmake/` | 配置、二进制资源、构建片段 | `config/spec-loader.toml` | 任何会被智能体「读取以决策」的内容 |
| **G5 运行时产物（不入库）** | 可再生成，不作信源 | `.cache/`、`cache/`、`logs/`、`reports/`、`.temp/`、各级 `__pycache__/`、`.pytest_cache/`、`.coverage`、`.stats-cache.json` | 由工具生成、无人工维护价值 | `reports/sg-dashboard.html` | 人工撰写的任何 md |

**与 Core/Tools 契约的对应**：G1 + G2 + G4 = Core 侧（G4 为静态资产附加项），G3 = Tools 侧，G5 不参与分层。依赖方向仍为 Tools → Core。

### 阶段 A · 逻辑分组注册（零移动，零新增断链）

| 动作 | 内容 | 路径变更 |
|---|---|---|
| A1 | 新增 `.agents/GROUPING.md`：G1–G5 映射表 + 判定顺序 + 排除清单 + 口径来源 | 0 |
| A2 | `.agents/README.md` 与根 `AGENTS.md` 各增一行指向 `GROUPING.md` | 0 |
| A3 | `skills/README.md` 增 7 族分组索引（按 F-24 命名族），`scripts/README.md` 增前缀族索引（按 F-25） | 0 |
| A4 | `capability-registry/` 与 `vendor-integration/` 各补 `README.md`，声明「入口文件 + 编号章节目录」关系 | 0 |

### 阶段 B · 物理分组（待单独授权，逐批原子执行）

保留在 §6 的 B0–B5 批次中。**B5（顶层物理重排）标注为不建议本轮执行**：其收益是导航可读性，成本是 1338 条引用改写 + toctree 静默断链风险；在 B0–B4 全绿之前不启动。

## §6 A 阶段：原子批次（G4）

| 批次 | 单一职责 | Owner | 验收标准 | 独立回滚 |
|---|---|---|---|---|
| **B0** 基线清零 | 修复 / 登记 10 个存量断链，建立引用反查索引与门禁作用域清单 | 治理执行者 | `check-links.py --path .agents` 本地断链 10→0；内联链接与 toctree **双解析**各 0 失败；无孤儿页。目标文件需先实证存在，不存在者只登记不改写 | 单文件级 revert |
| **B1** 阶段 A 注册 | 新增 `GROUPING.md` + 两处索引指针 | 治理执行者 | 27 个目录全部且仅归一组；README 声明 19→27；新增断链 0 | 删除新增文件 + 回退 2 行 |
| **B2** 口径收敛 | 更新 5 处声明数字（169→239、650+→686、136→137、15→16、约 100 行→177 行） | 治理执行者 | §11 口径核对表逐行通过；同族计数机械比对一致 | 单文件 revert |
| **B3** 运行时隔离 | 将 G5 语义统一登记；核实 `.gitignore` 覆盖；运行时目录移出路由层描述 | 治理执行者 | `Path.rglob` 与 `git ls-files` 差值口径在 `GROUPING.md` 中显式说明；G5 目录字符串引用热度合计 ≤ 33 | 登记类改动，直接回退 |
| **B4** 二级分组索引 | `skills/` 7 族、`scripts/` 20+ 前缀族索引落 `README.md`，并由脚本从 frontmatter / 文件名生成 | 治理执行者 | 239 个 skill 与 198 个散落文件各有且仅有一个归属；索引可重跑复现 | 单文件 revert |
| **B5** 顶层物理重排（**不建议本轮**） | 按 G1–G4 建物理分组目录并迁移 | 需用户裁决 | 每批：引用反查 → 路径改写 → 双解析 → 门禁 → 原子提交；`git show --stat` 验真 | 每批独立提交，可逐批 revert |

**G4 自检**：[x] 单一职责 · [x] 可独立验证 · [x] 有 Owner · [x] 有验收标准 · [x] 可独立交付 / 回滚 · [x] 提交信息按 Conventional Commits 且中文写「为什么」 · [x] 预提交验证含链接与格式检查。

## §7 V 阶段：四视角对抗审查

> 审查对象为 §5 方案全文与 §6 批次表，非仅结论。7 条意见全部采纳，修正已落到对应章节。

| # | 视角 | 具体攻击 | 采纳与修正落点 |
|---|---|---|---|
| V-01 | 🔴 魔鬼代言人 | 「零移动的逻辑分组」是否偷换概念，把用户要的「重组」降格成写一份索引表 | **采纳**。§5 保留完整阶段 B 物理分组，§6 给出 B0–B5 可独立执行批次；同时说明阶段 A 是 AX-3 与 10 个存量断链共同推出的前置条件，不是回避 |
| V-02 | 🔴 魔鬼代言人 | 引用热度用字符串计数，会把纯文本提及算成链接，引力数字可能高估 | **采纳**。§1 增加两套口径定义，§2 的 F-19/F-21 与 F-22/F-23 分列「字符串热度」与「精确链接数」，§11 增加口径定义列，全报告不混用 |
| V-03 | 🟢 新人 | 看完 G1–G5 仍不知道「我新写一个文件该放哪」 | **采纳**。§5 每组补「放入判据 / 现有文件示例 / 不放什么」三列，并给出自上而下先命中者胜的判定顺序 |
| V-04 | 🟠 老板 | 动 1338 条引用的重组，投入产出比是多少；不做会怎样 | **采纳**。§6 增加成本分层（B0–B4 零路径变更、B5 才动路径），§8 增加可量化验收：断链 10→0、登记覆盖 19→27、声明数字偏差 5→0、新增断链 0；B5 标为不建议本轮 |
| V-05 | 🔵 未来 | 一年后 skill 数量再翻倍，5 组还成立吗；手工索引会不会再次过期 | **采纳**。分组轴定为「链路角色」而非当前数量（AX-1/AX-2）；§6 B4 要求索引由脚本从文件名 / frontmatter 生成并可重跑复现，避免手工索引复刻 F-14–F-17 的偏差 |
| V-06 | 🔴 魔鬼代言人 | 本轮报告自身若只落文件不进 Sphinx toctree，就是又一个孤儿页，与 I-3 自相矛盾 | **采纳**。本轮交付执行四处登记：报告、TOML 镜像、`project-governance/index.md` toctree 一行（不带 `.md`）、`README.md` 独立报告清单（5→6 份）；§6 B0 把 toctree 双解析列为硬门 |
| V-07 | 🟢 新人 | R/I/F/V/A/C、G1–G4、双解析这些术语首次出现没有解释 | **采纳**。§1 增加术语表与链路判据说明 |

**V 门自检**：[x] 4 视角全覆盖 · [x] 7 条意见（≥5）且每条有具体攻击点 · [x] 采纳 7 条（≥2）并落到具体章节 · [x] V 在 F 之后执行 · [x] 非表演式（V-01 与 V-06 直接质疑方案与主报告自身）。

## §8 C 阶段：行动项

| # | 行动 | Owner | 时间节点 | 验收标准 |
|---|---|---|---|---|
| ACT-1 | 裁决是否授权阶段 B 物理分组；未授权前只执行 B0–B4 | 用户（daoyi） | 本轮报告阅读后 | 明确「授权 / 暂缓」二选一；暂缓时 B0–B4 仍可独立推进 |
| ACT-2 | 执行 B0：10 个断链逐条核对目标真实存在，存在者改写、不存在者登记 | 治理执行者 | ACT-1 后首个批次 | 本地断链 10→0；内联 + toctree 双解析各 0 失败 |
| ACT-3 | 执行 B1 + B2：新增 `GROUPING.md`，收敛 5 处声明数字 | 治理执行者 | B0 通过后 | 27 个目录归组无遗漏；§11 核对表全绿 |
| ACT-4 | 执行 B3 + B4：运行时隔离登记、`skills/` 与 `scripts/` 二级分组索引 | 治理执行者 | B2 通过后 | 239 / 198 个条目各有唯一归属；索引可重跑复现 |
| ACT-5 | B5 立项评估（仅在 B0–B4 全绿且用户授权后） | 用户 + 治理执行者 | 前四项闭环后 | 提交独立评估报告，含引用改写清单与逐批回滚方案 |

> **C 阶段边界**：本轮为**前瞻方案审查**，无 `.agents/` 文件变更产出，故不执行 git 原子提交；报告与索引登记作为一次独立的文档交付。若后续执行 B0–B5，每个批次各自走 `atomic-commit-cmd`，提交信息写「为什么」。

## §9 口径核对表（机械比对）

| 关键计数 | 出现位置 | 实测值 | 口径定义 |
|---|---|---|---|
| 事实条数 | 结论速览 / §1 CMD-LOG / §2 / §11 | 32 | 编号 F-01 – F-32 的行数 |
| 洞察条数 | 结论速览 / §1 / §3 / §11 | 4 | I-1 – I-4 |
| 对抗意见 / 采纳 | 结论速览 / §1 / §7 | 7 / 7 | V-01 – V-07 |
| 原子批次 | §1 / §6 / §8 | 6 | B0 – B5 |
| 行动项 | 结论速览 / §1 / §8 | 5 | ACT-1 – ACT-5 |
| 顶层目录 | 标题 / 结论速览 / F-02 / F-07 / F-09 | 27 | `iterdir()` 中 `is_dir()` |
| 物理文件 | F-01 / F-28 | 7759 | `rglob('*')` 中 `is_file()`，含被忽略项 |
| git 跟踪 | F-26 / F-28 | 5792 | `git ls-files .agents` 行数 |
| 两口径差值 | I-4 / F-28 | 1967 | 7759 − 5792 |
| 技能目录 / SKILL.md | F-04 / F-14 / §6 B4 | 239 / 238 | `skills/` 一级子目录数 / `rglob('SKILL.md')` |
| md 总数 / 带 frontmatter | F-01 / F-10 / I-4 | 1575 / 900（57.1%） | `rglob('*.md')` / 首 300 字符以 `---` 起始 |
| 字符串引用热度 | F-19 / F-21 / V-02 | 6061 个 md 中计数 | 正文含 `.agents/<dir>/` 的次数，含纯文本 |
| 精确链接数 | F-22 / F-23 / V-02 | 24767 条相对链接中 1338 条 | Markdown 链接目标显式含 `.agents/<dir>/` |
| 断链基线 | 结论速览 / F-30 / §6 B0 / §8 | 10（+4 目录链接警告） | `check-links.py --path .agents`，跳过外部检查 |
| README 声明目录 | F-09 / §6 B1 / §8 | 19 → 27 | 代码块中 `├── xxx/` 条目数 |
| 声明数字偏差 | F-14 – F-17 / §6 B2 / §8 / **§10.4 订正** | 前版判 5 → **订正后真偏差 2 → 0** | 169→239、约100行→177行 为真偏差；650+ 为下界；136 / 15 / 7 经口径校准为正确声明 |

## §10 执行更新（2026-12-04 20:28）

> 本轮链路：方案执行 → **A（批次落地）→ V（等价性验证）→ E（判据萃取）→ C（交付，暂缓提交）**。
> 用户「继续推进」未点名 B5，按「最小可回滚」原则只推进零路径变更的 B0–B4；B5 继续留在待授权区。
> **本轮仍不移动、不删除、不重命名任何 `.agents/` 条目**；所有变更为「新增文件 + 干净路径上的行级修改」。

### §10.1 CMD-LOG（执行阶段）

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0  | event=CMD_START        | session=sc-20261204-agents-regrouping | msg=执行阶段启动：B0-B4 | ctx={"phase":"execution","scope":"zero-path-change"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1  | event=SCENARIO_DETECTED | session=sc-20261204-agents-regrouping | msg=方案执行，非新复盘 | ctx={"override":"延续前瞻方案审查"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=A1  | event=CONCEPT_COMPLETED | session=sc-20261204-agents-regrouping | msg=B0 断链 10→3 | ctx={"fixed":7,"registered":3}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=A2  | event=CONCEPT_COMPLETED | session=sc-20261204-agents-regrouping | msg=B1-B4 分组注册层落盘 | ctx={"new_files":2,"edited_files":2}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V1  | event=CONCEPT_COMPLETED | session=sc-20261204-agents-regrouping | msg=等价性验证 7 项通过 | ctx={"wip_untouched":14}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=E1  | event=CONCEPT_COMPLETED | session=sc-20261204-agents-regrouping | msg=萃取 2 条判据，L1 待验证 | ctx={"patterns":2}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G4  | event=GATE_FAILED       | session=sc-20261204-agents-regrouping | msg=并发工作树下暂缓原子提交 | ctx={"blocker":"other-party WIP","release_condition":"WIP 清理或用户授权隔离暂存"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED   | session=sc-20261204-agents-regrouping | msg=落盘交付，C 阶段挂起 | ctx={"commits":0}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G4  | event=GATE_PASSED          | session=sc-20261204-agents-regrouping | msg=用户授权隔离暂存，C 阶段闭环 | ctx={"commits":3,"strategy":"HEAD+仅本束增量逐文件清单"}
```

### §10.2 B0：断链基线清零（10 → 3）

| 处置 | 数量 | 明细 |
|---|---|---|
| **已修**（目标在 `research/` 四组下真实存在） | 7 | `capabilities/ARCHITECTURE.md`（含 `source` 字段）、`checklists/release-visual-acceptance-dual-gate.md`、`commands/atomic-commit.md`、`templates/subagent-output-quality-checklist.md` 2 条、`templates/subagent-wiki-delivery-checklist.md` 1 条、`skills/retrospective-cmd/SKILL.md` 1 条 |
| **只登记**（目标查无对应文件，按「目标不真实存在则不改写」） | 3 | `retrospective-sunlogin-bootbox-analysis-20260704/README.md`（2 处引用）、`retrospective-sunlogin-camera-su1-wiki-20260704/README.md` |

修法统一为在 `docs/retrospective/reports/` 后插入 `research/` 一层；6 个文件共 8 行改动，`git diff --unified=0` 逐行审计确认无词干误伤。复跑门禁：**失败 3 个断链（本地 3、外部 0）+ 4 条目录链接警告**，与「7 修 3 登记」分账一致。

### §10.3 B1–B4：分组注册层与口径收敛

| 动作 | 产出 |
|---|---|
| 新增 | `.agents/GROUPING.md`（G1–G5 单轴、27 目录归组、判定清单、G5 排除清单、skills/scripts 二级索引、口径真值表、5 条缺口台账、复跑命令） |
| 新增 | `.meta/toml/.agents/GROUPING.toml`（frontmatter 镜像） |
| 修改 | `.agents/README.md` 7 处精确替换：目录树加 `GROUPING.md` 行、169→239、约100行→177行、650+→686、两处指针、Changelog 一条 |
| 修改 | `.agents/subdirectory-responsibilities.md` 3 处：650+→686、169→239、表尾指向 `GROUPING.md` |
| **未碰** | 根 `AGENTS.md`、`.agents/context-routing.md`、`.agents/scripts/README.md` 等**他方 WIP 路径**；对应缺口登记为 `GROUPING.md` GAP-2 / GAP-3 |

### §10.4 ★ 前版判据订正（口径误判）

> 机械比对声明数字之前，必须先统一三件事：**① 分母是否含 `README.md` 等索引文件；② 声明的是概念数还是文件数；③ 声明是下界还是精确值**。

| 声明 | 前版（F-16/F-17、§6 B2）判定 | 订正 | 依据 |
|---|---|---|---|
| 169 个技能目录 | 偏差 | **维持：真偏差** → 239 | 239 个一级子目录 / 238 个 SKILL.md |
| AGENTS.md 约 100 行 | 偏差 | **维持：真偏差** → 177 行 | `splitlines()` 实测 177 |
| 650+ Python 脚本 | 偏差 | **订正：非错误**，可精确化为 686 | `650+` 是下界，686 满足 |
| 136 个规则文件 | 偏差 | **订正：误判，不改** | `rules/` 递归 137 个 md = 136 规则文件 + `README.md` |
| 15 个指令集 | 偏差 | **订正：误判，不改** | `commands/` 16 个 md = 15 指令集 + `README.md` |
| 7 个角色定义 | 偏差 | **订正：误判，不改** | 概念数，不可与 `roles/` 递归 md 数比对 |

因此 §6 B2 的「更新 5 处声明数字」应读作「更新 2 处真偏差 + 1 处精确化」；§9 口径核对表中「声明数字偏差 5→0」应读作「真偏差 2→0」。**原文保留以存真，本表为订正记录。**

### §10.5 V 门：等价性验证记录

| 项 | 结果 |
|---|---|
| 权威门禁 `check-links.py --path .agents` | 断链 10→3（+4 目录链接警告），无新增断链 |
| 内联链接解析（GROUPING / README / subdirs / 本报告） | 4 份文档各 0 断链 |
| frontmatter + TOML 镜像 | `id` / `source` / `x-toml-ref` 齐全，镜像存在 |
| 分组覆盖 | 五组并集 27、实际 27、遗漏 0、重叠 0 |
| 行尾与结构不变式 | 全部 CRLF=0（LF），围栏配对偶数 |
| **口径差实证** | 自建朴素正则报 103 条「断链」（含模板占位符与 vendor/playground 路径），权威门禁报 10 条 ⇒ **验收一律以门禁口径为准** |
| **在途修改文件未触碰** | 14 个 `M` 文件（12 个他方 WIP + 2 个上轮报告索引登记）mtime 全部早于本轮开始 20:28:17（最近者 20:27:58） |
| **自指漂移订正** | `GROUPING.md` 落盘后物理文件 7759→7760、差值 1967→1968；已在 §3 标注基线时刻。`check` 前缀族拆分订正为 `check-` 59 + `check_` 2 = 61，复跑命令同步 |

### §10.6 E：萃取的可复用判据（L1，单案例待验证）

**判据一 · 口径先于计数**
- *触发*：拿「声明值」与「实测值」比对并准备判定漂移时。
- *步骤*：① 校准分母（是否含索引文件）；② 校准量纲（概念数 vs 文件数）；③ 校准精度（下界 vs 精确值）；④ 三项通过后才做差。
- *反模式*：拿递归 md 数比「规则文件数」；拿概念数比文件数；把 `650+` 判为错误；把自建正则的结果当权威门禁。
- *检验标准*：订正后不存在「正确声明被误判」；同族计数逐词一致。

**判据二 · 引用基线优先于物理迁移**
- *触发*：准备对有大量入站引用的目录做分组 / 重命名 / 迁移时。
- *步骤*：① 先跑权威门禁取断链基线；② 只改目标真实存在的链接，其余登记；③ 逻辑分组层先行（零路径变更）；④ 基线清零后再评估物理迁移。
- *反模式*：`git mv` 后统一 `sed` 改路径；只解析内联链接不解析 `{toctree}`；在并发工作树里顺手提交他方 WIP。
- *检验标准*：门禁断链单调不增、内联 + toctree 双解析各 0 失败、他方 WIP 文件 mtime 未变。

**失败案例**：本轮前版 F-16/F-17（判据一）；今日 17:02「四组收敛」后 `.agents` 内残留 10 个旧 `reports/` 路径断链（判据二）。
**早期预警信号**：统计口径里出现「+」「约」「个规则/指令」等模糊量词却未注明分母；同一族数字在两个文件里写法不同；门禁输出与自建脚本数量级不一致。
**适用边界**：判据一适用于**可机械计数**的声明；对「持续演进」「视情况而定」等定性表述不适用。判据二适用于**已入版本控制、有交叉引用**的目录；对完全无引用的新建命名空间可跳过基线步骤。
**跨领域迁移示例**：CI 流水线里「通过 80 / 跳过 12 / 总数 92」三个分母不同，直接拿「通过率 80/92」与「门禁阈值 85%」比较会得出错误结论——与「136 规则文件 vs 137 md」是同一类口径错配。

### §10.7 C：交付边界、暂缓提交与解除条件

**C 阶段已于 2026-12-04 20:40 在用户授权后闭环**：按「一提交一逻辑变更」拆为三个原子提交（链接同步 / 分组注册 / 报告归档），全程逐文件清单、暂存区先验空、每次提交前重验 HEAD、提交后 `git show --stat` 与 `git cat-file -p` 验真。此前挂起的原因与并发纪律保留如下，供同类场景复用：工作树有 14 个在途修改文件（12 个他方 WIP + 2 个上轮报告索引登记）、大量 `.meta/toml/` 删除与未跟踪文件，且 HEAD 在 19:50 与 20:39 两次前进；直接提交会把在途改动卷入。

| 缺口 | 解除条件 | 解除人 | 最小动作 |
|---|---|---|---|
| ~~原子提交挂起~~ **已解除** | 用户于 20:40 授权隔离暂存 | 用户（daoyi） | 已执行：三个逐文件清单提交，`git log` / `git show --stat` 验真 |
| GAP-1：3 条 sunlogin 断链 | 确认旧报告归档 / 删除 / 改名 | 用户 | 给出真实新路径，或标注历史链接失效 |
| GAP-2 / GAP-3：两处指针未加 | 同提交挂起 | 用户 / 治理执行者 | 各补一行 |
| GAP-4：二级索引未提取为独立脚本 | `.agents/scripts/` 门禁面收敛 | 治理执行者 | 提取脚本，先查 `lib/README.md` 再跑 `check-duplication.py` |
| GAP-5：B5 顶层物理重排 | B0–B4 全绿且单独授权 | 用户 | 逐批引用反查 → 改写 → 双解析 → 门禁 → 原子提交 |

> **提交闭环 ≠ 重组闭环**：C 阶段已交付，但本轮产物仍是「零路径变更的分组注册层 + 干净的引用基线」，物理重组 B5 尚未发生。这也正是 §5 两阶段设计的目的——先把账结清，再动路径。

## 附录 A · 复跑命令

```
A-1  python: Path('.agents').rglob('*') 中 is_file() 全量清点，按后缀与顶层目录聚合
A-2  python: 对 .agents/skills 与 .agents/scripts 取一级子目录，逐个 rglob 计数
A-3  python: 逐顶层目录检查 README.md / AGENTS.md 存在性；逐 md 读前 300 字符判 frontmatter
A-4  python: 扫描 [AGENTS.md] + .agents/**/*.md + docs/**/*.md（共 6061 个），
            用 re.findall(r'\[[^\]]*\]\(([^)]+)\)') 取链接；分别统计字符串热度与精确链接数；
            re.search(r'```\n(\.agents/.*?)```') 解析 README 目录树声明
A-5  git ls-files .agents | wc -l ; git status --porcelain -- .agents | wc -l ;
     git rev-list --count HEAD -- .agents ; git log -1 --format="%h %ci %s" -- .agents
A-6  find .agents/skills -mindepth 1 -maxdepth 1 -type d | wc -l ;
     find .agents/skills -name SKILL.md | wc -l ;
     find .agents/scripts -type f -name '*.py' | wc -l ; 以及 rules/commands/roles 的 md 计数
A-7  读取 capability-registry/、vendor-integration/ 文件列表与两个同名入口文件的行数
A-8  python: 读取 AGENTS.md / .agents/README.md / context-routing.md 的 splitlines() 长度
A-9  git check-ignore -v 三条；列出 .cache / cache / logs / reports / .temp / cmake / brand 内容
A-10 python .agents/scripts/docs-metadata/check-links.py --path .agents   （只读，不加 --fix）
A-11 python: 遍历 docs/retrospective/reports 一级子目录并计数 md；
     验证 commands/retrospective.md 与 AGENTS.md 第 177 行所指路径是否存在
```

> **口径说明**：A-1 的 7759 含被 `.gitignore` 忽略的物理文件；A-5 的 5792 只计 git 跟踪项。两者不可互换，差值 1967 见 F-28。A-4 的两套引用数字口径不同，见 §1 术语表。

## 关联资源

- [规范分层治理](https://github.com/xinetzone/SpecWeave/blob/main/.agents/governance-layers.md)
- [.agents 目录说明](https://github.com/xinetzone/SpecWeave/blob/main/.agents/README.md)
- [上下文路由表](https://github.com/xinetzone/SpecWeave/blob/main/.agents/context-routing.md)
- [七概念方法论体系](../../../../../docs/retrospective/patterns/methodology-patterns/governance-strategy/README.md)
- [同日先例：仓库根目录治理全面复盘](root-directory-governance-audit-20261204.md)
