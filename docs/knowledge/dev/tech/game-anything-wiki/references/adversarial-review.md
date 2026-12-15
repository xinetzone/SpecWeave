---
okf_version: "0.2"
id: "game-anything-adversarial-review"
type: Reference
title: "V 对抗审查记录（8 条）"
description: "四视角（魔鬼代言人/新人/老板/未来）对知识包初稿的 8 条攻击与回归处置：时点数字、单源叙事、门禁自证、迁移过度、成本、版本漂移、教学效果证据、可复现性。"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "game-anything-facts"
sources:
    - id: wechat-article
    - id: github-readme
    - id: github-repo-meta
category: "tech"
tags: [对抗审查, V阶段, 质量门, OKF]
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "8 条攻击全部回归：4 条改事实表述、2 条补边界声明、1 条降级结论、1 条新增元检查；无一条以「原文如此」豁免。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/game-anything-wiki/references/adversarial-review.toml"
---

# V 对抗审查记录（8 条）

> 规则：每条攻击必须落到「改了哪一处」，否则视为未处置。攻击对象是**初稿**，不是源文；源文错误已在 [verification](verification.md) 处理。

## 1. 四视角攻击与处置

| # | 视角 | 攻击 | 处置 | 落点 |
|---|---|---|---|---|
| A-1 | 🔴 魔鬼代言人 | 「7,510 stars」会立刻过期，写进正文等于制造下一个过期数字 | 全文所有规模数字强制带采集时点；index 设「先看时点」提示 | [index](../index.md) F-002、[facts](facts.md) |
| A-2 | 🔴 魔鬼代言人 | 「知识变成游戏更好学」是源文的隐含主张，本包没有学习效果证据，不能顺着写 | 机制层 I-1 的因果显式标 `假设`；迁移层末尾加「不成立的部分」声明 | [knowledge-map](knowledge-map.md) I-1、§3 尾注 |
| A-3 | 🔴 魔鬼代言人 | 把六检写成「业界最佳实践」是过度背书——它是**一个项目**的验收契约 | concepts/03 开头写明「这是 Game-Anything 的六检，不是行业标准」，并给出改写成本 | [03 六检](../concepts/03-six-checks.md) |
| A-4 | 🟢 新人 | 「greybox」「blind play」「dominance」「held-out」等术语直接出现，新人读不懂 | 03 与 04 各加一张术语对照表，用一句话解释每个词「在看什么」 | [03](../concepts/03-six-checks.md)、[04](../concepts/04-human-agent-shared-env.md) |
| A-5 | 🟠 老板 | 只说好，不说要付出什么：Node 20.10、编码 agent、一次安装要下载 Chromium/Python/FFmpeg | concepts/02 增「真实前置成本」表，把下载物与磁盘/时间成本写明 | [02 流水线](../concepts/02-pipeline-and-commands.md) |
| A-6 | 🟠 老板 | 六检看起来能自动化，但谁来跑？项目自己承认门禁曾被误报（模板读数算覆盖） | 在 I-2 补「门禁自身要被验」的元检查要求，并在 03 给出反例样本做法 | [knowledge-map](knowledge-map.md) I-2、[03](../concepts/03-six-checks.md) |
| A-7 | 🔵 未来 | 项目处于日更节奏（12-06 首发 → 12-14 v0.1.3，30 个 PR 合入），半年后本文的命令可能失效 | `stale_after` 设 2027-06-15；02 开头声明「命令以 `ga help --all` 与 CHANGELOG 为准」；版本号全部带日期 | 全包 frontmatter + [02](../concepts/02-pipeline-and-commands.md) |
| A-8 | 🔵 未来 | 竞技场与玩家数这类平台侧数据会变，写进「事实」会腐烂 | 一律降级为 `author_claim` + `❓ 单源`，并在 verification §3 单列「不可裁决项」 | [facts](facts.md) F-050、[verification](verification.md) §3 |

## 2. 采纳统计

| 类型 | 数量 | 说明 |
|---|:---:|---|
| 改事实表述（加时点/降级/拆型） | 4 | A-1、A-2、A-3、A-8 |
| 补边界或成本声明 | 2 | A-5、A-7 |
| 补解释性材料（术语表） | 1 | A-4 |
| 新增元检查要求 | 1 | A-6 |

## 3. 未处置与残留风险

| 项 | 状态 | 原因 |
|---|---|---|
| AGX 平台竞技场场次、玩家数 | 未核（保留单源） | 无公开结构化接口；不为补证而抓业务接口 |
| 学习效果（是否真的学得更好） | 未取得证据 | 项目未提供对照实验；本包不宣称 |
| 本机端到端复现（装一次、做一个游戏、跑一次 `ga verify`） | 未执行 | 用户任务为学习+洞察+产出教程与技能，未要求安装运行；因此所有「能跑通」的描述均为项目方口径 |
| 未来版本命令漂移 | 已声明边界 | 以 `stale_after` 与「以 `ga help --all` 为准」双重提示 |
