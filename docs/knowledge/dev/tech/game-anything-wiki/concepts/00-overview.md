---
okf_version: "0.2"
id: "game-anything-00-overview"
type: Concept
title: "00 这是什么：把想学的东西编译成能玩的规则"
description: "Game-Anything 的定位、不是什么、以及它的学习循环与两种创建模式；含 21 款游戏与 10 个学科的实际分布，以及「一句话需求 → 可玩规则」的最小理解路径。"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "github-readme"
sources:
    - id: github-repo-meta
    - id: github-readme
    - id: github-tree
category: "tech"
tags: [Game-Anything, 游戏化学习, 定位, OKF]
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "conceptual"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "它不是游戏引擎也不是题库，而是一条「把学习目标写成规则、用模板与画风包生成、用六检验收、再交给玩家或 agent 玩」的流水线；核心主张是知识必须体现在结果里。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/game-anything-wiki/concepts/00-overview.toml"
---

# 00 这是什么：把想学的东西编译成能玩的规则

> 位置：项目自述的定位见 [F-011](../references/facts.md)、双模式见 [F-015](../references/facts.md)、学习循环见 [F-013](../references/facts.md)。

## 1. 一句话与三句限定

**一句话**：它是一个**教学游戏的生成与验收流水线**——你把「想让人学会什么」交给编码 agent，它按模板与画风包产出一个浏览器游戏，并用一套六类检查证明「规则确实在教那件事」。

三句限定（避免把它读大或读小）：

1. **不是游戏引擎**。它不渲染底层，产出建立在 Phaser / Three.js / Godot / Unity 等既有引擎之上；它的价值在流程与验收，不在渲染（[F-020](../references/facts.md)、[S03](../references/source-manifest.md)）。
2. **不是题库**。项目明确排斥被动测验：「知识内嵌在规则里」（[F-014](../references/facts.md)）。
3. **不是一个已证明有效的教学法**。项目**没有**提供「玩游戏比看讲解学得更好」的对照实验；它提供的是「知识如何变成可玩规则」的工程路径（[A-2](../references/adversarial-review.md)）。

## 2. 学习循环：五步，但重音在第三、四步

| 步 | 名称 | 具体发生什么 | 关键产物 |
|---|---|---|---|
| 1 | Learn | 选一个概念、技能或学科 | 一句学习目标 |
| 2 | Build | 把目标描述给编码 agent，转成规则内嵌的浏览器游戏 | 游戏工程 + 规则声明 |
| 3 | Play | 做决策、看结果；要赢必须应用所学 | 一次完整游玩 |
| 4 | Reflect | 回看哪些选择有效、哪些失败、为什么 | 玩家自己的判断 |
| 5 | Improve | 换策略重玩，或让 agent 改游戏 | 修订版游戏 |

> 这五步是 README 的原样结构（[F-013](../references/facts.md)）。注意第 5 步的「改游戏」——它把「学不会」的两个可能（我没懂 / 游戏没教对）都留在循环里，这是与固定课程最大的差别。

## 3. 两种创建模式：先想清楚谁做决定

| 模式 | 谁定规则/引擎/视觉/音效 | 什么时候选 | 代价 |
|---|---|---|---|
| Native | agent 自己定（从空白项目开始） | 你有明确brief、愿意接受 agent 的设计判断、想快 | 结果不可控，需要更严的验收 |
| Guided | 你先审设计、画风与首个可玩场景，可用模板与画风包 | 你要控制教学点与观感，或需要交给别人审 | 多出 2–3 轮评审，流程更长 |

判断口诀：**能不能说清「哪些决定必须由人拍板」**。说得清 → Guided；说不清但能验收 → Native（[F-015](../references/facts.md)）。

## 4. 实际内容盘：21 款游戏、10 个学科、31 个模板

| 维度 | 现状（2026-12-15） | 出处 |
|---|---|---|
| 游戏 | 目录 21 个；首发 16 款，2026-12-14 新增 5 款 | [F-020](../references/facts.md) |
| 学科 | 10 类：数学/AI/计算机、交通与城市规划、物理与工程、生命科学与医学、化学与材料、地球与环境、社科与心理、语言与语言学、设计与艺术、商业与经济 | [F-049](../references/facts.md) |
| 题材模板 | 31 个（另有 `_shared`）：room-management、policy-turns、truss-bridge、courtroom-reaction、production-chain、card-roguelite… | [F-043](../references/facts.md) |
| 画风包 | 每个 2D 模板三种画风，画风改变「怎么画」而非只改配色 | [F-018](../references/facts.md) |
| 宿主 Mod | 6 款玩家已拥有的游戏（Minecraft / Civ VI / Cities: Skylines / GTA V / Stardew / Terraria） | [F-044](../references/facts.md) |

**读法**：游戏数是**结果**，模板数与画风数才是**产能**；判断这类系统能不能持续扩科，看模板与规则的表达力，不看已经做出来多少款（见 [I-3](../references/knowledge-map.md)）。

## 5. 最小理解路径（推荐阅读顺序）

```text
先读 00（本页，10 分钟）
  ├─ 想做游戏 → 01 知识如何变成规则 → 02 环境与命令 → 03 六检验收
  ├─ 想验收     → 03 六检（含术语表与反例样本做法）
  └─ 想要训练   → 04 人机共用环境（状态/动作/终止/种子四件套）
```

| 想解决 | 去读 |
|---|---|
| 「我这个知识点能不能做成游戏」 | [01 知识编码为规则](01-knowledge-as-rules.md) |
| 「怎么装、怎么跑、要下多少东西」 | [02 流水线、命令与真实成本](02-pipeline-and-commands.md) |
| 「做完怎么证明它真的在教」 | [03 六检验收](03-six-checks.md) |
| 「怎么让 AI 也在这套规则里练」 | [04 人机共用环境](04-human-agent-shared-env.md) |
| 「源文说的都对吗」 | [P0 核验](../references/verification.md) |
