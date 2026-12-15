---
okf_version: "0.2"
id: "game-anything-wiki"
type: bundle
title: "Game-Anything：把知识编译成能玩的规则（OKF 教程）"
description: "以一篇公众号文章为线索、以官方仓库与 npm 注册表为准绳的 Game-Anything 系统教程：知识如何变成可玩规则、31 个题材模板与三轴解耦、九步制作流程、六类验收检查、人机共用同一模拟的双通道设计，以及源文 19 项声明的逐条核验。"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: github-repo-meta
    - id: github-readme
    - id: github-tree
    - id: ga-mod-skill
    - id: npm-registry
    - id: hkuds-org
    - id: hkuds-siblings
    - id: wechat-runtime-meta
category: "dev/tech"
tags: [Game-Anything, 游戏化学习, 教学游戏, 验收门, RL环境, HKUDS, OKF]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（方法论编排 /七概念 R→I→E→V，depth=standard）"
summary: "一句话：它卖的不是「AI 生成游戏」，而是「把学习目标编译成可判定规则 + 用六类检查证明规则真的在教」。本包用 50 条编号事实、5 条四元组洞察、1 个「知识→规则→六检」生产法与 19 项源文核验，讲清它在什么条件下成立、在哪些地方会被误读。"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/dev/tech/game-anything-wiki/index.toml"
---

# Game-Anything：把知识编译成能玩的规则

> **一句话**：你把「想让人学会什么」交给编码 agent，它按模板与画风包产出一个浏览器游戏，再用六类检查证明**规则确实在改变结果**——它的核心资产不是生成能力，而是「把知识点改写成决策」的设计约束与验收契约。

- **编排**：`/七概念` 知识沉淀场景，链路 `R→I→E→V`，depth=standard
- **采集时点**：2026-12-15 14:05–14:40（Asia/Shanghai）；源文发布 2026-12-08 15:31
- **事实编号**：F-001～F-050，见 [事实台账](references/facts.md)；信源 S01～S09，见 [信源台账](references/source-manifest.md)
- **核验**：源文 19 项声明逐条比对官方仓库/注册表，11 成立 / 6 口径偏移 / 2 单源 / 0 不成立，见 [P0 核验](references/verification.md)
- **对抗审查**：8 条攻击全部回归，见 [V 记录](references/adversarial-review.md)
- **证据等级**：本包**未在本机安装或运行 Game-Anything**；项目事实来自 GitHub API、README、仓库文件树、内置 skill 与 npm 注册表，均标采集时点；学习曲线为项目方口径，不是本包实测

## 0. 先看结论：三种读法

| 你的处境 | 本教程的建议 | 去读 |
|---|---|---|
| 想把某个知识点做成小游戏，但不确定能不能做 | 先写「决策句」；写不出就别做游戏 | [01 知识编码](concepts/01-knowledge-as-rules.md) |
| 已经做出来了，想知道它到底在不在教 | 跑反事实：抽掉那条规则，结果会变吗 | [03 六检](concepts/03-six-checks.md) |
| 想让 AI 也在这套规则里练，或想给游戏做评测 | 先补状态/动作/终止/种子四件套，再谈训练 | [04 人机共用环境](concepts/04-human-agent-shared-env.md) |
| 想装来试 / 想评估上手成本 | 三条安装路径 + 真实下载物清单 | [02 流水线](concepts/02-pipeline-and-commands.md) |
| 想知道源文哪些说法靠得住 | 19 项逐条核验 | [P0 核验](references/verification.md) |

**三条必读限定**：

1. **它不证明「游戏比讲解学得好」**——项目没有对照实验；本包只主张「规则确实在改变结果」，不主张学习效果（[A-2](references/adversarial-review.md)）。
2. **所有规模数字都带时点**——7,510 stars 是 2026-12-15 的值；源文的「2 天 2,900 star」是 2026-12-08 的值（[F-002](references/facts.md)、[F-010](references/facts.md)）。
3. **命令会漂移**——项目 12-06 首发、12-14 已到 v0.1.3 并合入 30 个 PR；执行前以 `ga help --all` 与 CHANGELOG 为准（[F-003](references/facts.md)）。

## 1. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/00-overview
concepts/01-knowledge-as-rules
concepts/02-pipeline-and-commands
concepts/03-six-checks
concepts/04-human-agent-shared-env
references/source-manifest
references/facts
references/verification
references/knowledge-map
references/adversarial-review
log
```

| 文档 | 回答的问题 |
|---|---|
| [00 这是什么](concepts/00-overview.md) | 定位、不是什么的三个限定、学习循环五步、21 款游戏与 10 学科的分布 |
| [01 知识编码为规则](concepts/01-knowledge-as-rules.md) | 决策句怎么写、三轴如何解耦、八维评审、四条否决项 |
| [02 流水线与成本](concepts/02-pipeline-and-commands.md) | 三条安装路径、ga 命令表、九步流程、被源文省略的下载物 |
| [03 六检验收](concepts/03-six-checks.md) | 六检各在看什么、10 个术语、反事实与「门禁自证」做法、改写到别的领域 |
| [04 人机共用环境](concepts/04-human-agent-shared-env.md) | 契约四件套、双通道、训练/留出分离、四档基线、学习曲线怎么读 |
| [信源台账](references/source-manifest.md) | S01～S09 的级别、URL、采集时间、公开性判定结论 |
| [事实台账](references/facts.md) | F-001～F-050，按页事实/作者主张/外部核验三型分离 |
| [P0 核验](references/verification.md) | 19 项声明逐条结论与四类偏差归类 |
| [知识地图](references/knowledge-map.md) | 事实/机制/迁移三层，5 条四元组洞察与 6 条可迁移做法 |
| [V 对抗审查](references/adversarial-review.md) | 8 条攻击与落点，未处置残留风险 |
| [log](log.md) | 本包的生成、校验与幂等重跑规则 |

## 2. 它到底是什么（三句话讲清）

1. **是一条生产流水线**：澄清 → 画风确认 → 模板起步 → 灰盒 → 可玩切片 → 带人修订 → 验收 → 打包 → 发布（[F-016](references/facts.md)）。
2. **是一套设计约束**：知识必须内嵌在规则里、不做被动测验；玩法/画风/题材三轴独立；先设计后模板，并否决「带你走一遍流程」式设计（[F-014](references/facts.md)、[F-018](references/facts.md)、[F-019](references/facts.md)）。
3. **是一份验收契约**：六类检查，其中最不像「游戏评审」的两项——「领域规则决定结果」与「可重放且 agent 可训练」——恰是它区别于玩具的地方（[F-022](references/facts.md)）。

## 3. 三个最容易被误读的点

| 误读 | 实际 |
|---|---|
| 「AI 一键出游戏，随便要什么都有」 | 模板池 31 个、题材靠 `design/knowledge.json` 补；没有规则来源与终止判定的想法会被验收拦下（[F-043](references/facts.md)、[F-017](references/facts.md)） |
| 「竞技场就是打比赛」 | 竞技场是 agent 侧的展示面；仓库侧可复核的是 `ga arena/window/runcard` 三个结果 CLI（[F-038](references/facts.md)、[V-14](references/verification.md)） |
| 「支持 10 个 AI 助手，所以都一样」 | 10 个宿主里只有 5 个支持自动评审、4 个可当模型宿主；能力不同（[F-039](references/facts.md)） |

## 4. E 阶段：可复用模式「知识→规则→六检」

> 完整步骤见 [01](concepts/01-knowledge-as-rules.md) 与 [03](concepts/03-six-checks.md)。已独立沉淀为 Skill：[teaching-game-design-gate](../../../../../.agents/skills/teaching-game-design-gate/SKILL.md) 与 [human-agent-shared-env](../../../../../.agents/skills/human-agent-shared-env/SKILL.md)。

**模式名**：知识→规则→六检（Knowledge-as-Rule Compilation）
**触发场景**：有一份「要让人学会」的知识，且希望用交互而不是讲解来承载。
**不适用**：知识本身是事实集合且无法产生决策（术语表、年表）；不能接受验收成本；目标读者没有设备/时间交互。

**六步**：

1. **写决策句**：`玩家在第 N 步选 A/B；选错会让 M 变差`。写不出 → 退回讲解形态。
2. **拆三轴**：玩法外壳（模板）/ 画风（风格包）/ 内容（规则与来源）分别可替换。
3. **留规则出处**：每条决定结果的规则记来源，并写简化与反例。
4. **先灰盒再美术**：用占位素材验证「陌生人能不能走下去」。
5. **反事实验收**：抽掉一条决定规则，结果必须变；不变则规则是装饰。
6. **可重放 + 基线**：同种子两次一致；留出任务上优于冻结基线。

**反模式（7 条）**：① 选择题换皮；② 用动画掩盖规则缺失；③ 在屏幕上标「点这里」；④ 只做固定任务评测（不看留出集）；⑤ 把训练曲线当教学效果；⑥ 关闭 claims 后当作已验收；⑦ 用平台热度数字（Star/玩家数）证明教学有效。

**检验标准**：决策句可复述；三轴表无互相引用；反事实实验有前后差异；同种子重放逐位一致；留出集与训练集无交集；门禁有至少 1 个必败样本证明它会报红。

**跨域迁移**：课件练习、内部培训、仿真演练、评测基准、Agent 训练环境；非教育场景同样适用——把「讲完」换成「做对才算过」，并保留反事实与留出集。

**成熟度（L1-draft）**：基于官方文档与仓库结构的文档级验证，无本机端到端制作案例。升级 L2 的条件：用该模式完成 ≥2 个真实游戏/练习，并回填「首次通过六检的返工次数」。

**G3 模式质量门**：✅ 通过——触发条件、六步、7 条反模式、检验标准、跨域迁移齐备。

## 5. 质量门与局限

- **G1 事实**：✅ 50 条，三型分离，数量带时点。
- **G2 洞察**：✅ 5 条四元组，单源因果已标假设。
- **G3 模式**：✅ 六步 + 反模式 + 检验 + 迁移。
- **V 门**：✅ 8 条攻击全部有落点。

**局限声明**：

1. 未在本机安装/运行，无 `ga verify` 实测截图与耗时数据；
2. 项目处于日更节奏，命令、模板数、宿主流派可能变化；
3. 源文「7 场比赛」「六百多人玩过」属平台侧数据，本包只记录、不背书；
4. 未取得任何学习效果证据，「是否学得更好」超出本包范围；
5. 本教程不构成对第三方工具的推荐承诺；许可证与供应链风险请自行复核（MIT，但需审依赖与素材授权）。
