---
id: "hundred-x-prompt-00-overview"
type: Concept
title: "00 这是什么：一条把目标写成 100 倍的提示词"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/hundred-x-prompt/concepts/00-what-is-it.toml"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: poteto-prompt-digest
category: "ai"
tags: ["100倍提示词", "提示词工程", "模型路由", "独立验证", "OKF", "概念"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "它不要求模型「写得更好」，而是要求模型「做到一件沿现有路径不可能做到的事」——目标被故意设到不可达，从而迫使模型放弃对现有架构的默认信任。"
---

# 00 这是什么：一条把目标写成 100 倍的提示词

## 一句话

它不要求模型「写得更好」，而是要求模型「做到一件沿现有路径不可能做到的事」——**目标被故意设到不可达，从而迫使模型放弃对现有架构的默认信任**。

## 现象：两周内的一条推文扩散成一种做法

微信公众号「数字生命卡兹克」2026-12-08 的文章记录了这个扩散过程：一条主张「提示词应该有点妄想」的推文，在两周内被大量转述和实测，作者把当时的气氛称为「大优化时代」[F-001](../references/facts.md)[F-007](../references/facts.md)。

`@poteto` 的原始措辞（经第三方整理保留英文原句）是 `your prompts should feel a little delusional`，紧跟着五个具体示范[F-057](../references/facts.md)：

> `make this 100x faster` · `delete half the codebase without breaking anything` · `turn every bug we've ever fixed into a property test` · `find all implicit invariants, formally prove them or find counterexamples`

注意这五条的共同结构：**每一条都同时给出了「极端的量」和「不能破的底线」**。这一结构后来被 L3 文章显式写进了它的模板[F-034](../references/facts.md)。

## 文章给出的四种用法

| 用法 | 目标写法 | 出处 |
|------|---------|------|
| 提速 | 不增加资源、不牺牲功能与正确性前提下，把某项能力提升 100 倍 | [F-034](../references/facts.md) |
| 瘦身 | 不减少功能前提下，把整个代码库砍掉一半 | [F-035](../references/facts.md) |
| 提效 | 不降低交付质量前提下，把开发流程时间缩短到原来的十分之一 | [F-035](../references/facts.md) |
| 降本 | 不降低生成质量前提下，把业务 Token 成本干掉 90% | [F-035](../references/facts.md) |

另有两个不针对性能的用法，作者认为「比单纯的性能优化还要有意思」：假设用户量增长 100 倍，今天的架构决策还有哪些成立；假设 AI 调用成本降低 100 倍，现在哪些设计还有必要[F-037](../references/facts.md)。

## 必须先建立的两个限定

> ⚠️ **限定一：所有倍数都不可复核。** 全文出现 100 倍、1500 倍、10000 倍、9 个 PR、2–3 倍等数字，但**没有一处附带基线、测量方法或可访问产物**（无仓库、无提交链接、无原始数据）[F-061](../references/facts.md)。因此本包把数字一律当「现象」引，不当「方法有效性」的证据。
>
> ⚠️ **限定二：人物归属存在硬冲突。** 关于 `@poteto`（中文圈称「土豆姐」）的任职，两份来源互斥[F-059](../references/facts.md)[V-05](../references/verification.md)。本包引用时只用账号标识，不转述任何机构头衔。

## 三件套：它不是一条提示词，而是一套流程

L3 文章的原创贡献不在于那句「100 倍」，而在于它把三件东西捆在了一起[F-019](../references/facts.md)[F-031](../references/facts.md)[F-034](../references/facts.md)：

1. **一个妄想目标**——把目标设到旧路径不可达；
2. **一套模型分工**——Gemini 探索、Claude 独立验证、Codex 实现；
3. **一条多 Agent 开关**——项目维度多时用 `/swarm` 并行。

少了第 2 件，这套方法就是「让模型乱猜」；少了第 1 件，它退化成普通优化；少了第 3 件，大项目上单会话会撞到上下文与并发瓶颈。

## 文章自身的可读性问题

| 问题 | 表现 | 影响 |
|------|------|------|
| 无结构 | 单一连续叙事，无分节标题、无编号步骤、无代码块[F-006](../references/facts.md) | 无法照做，只能体会 |
| 无证据 | 全部效果以截图呈现[F-061](../references/facts.md) | 无法复核，也无法判断适用条件 |
| 自相矛盾处 | 「1500 倍」一例，作者自己说「意义也不是特别大」[F-062](../references/facts.md) | 说明作者知道量级 ≠ 价值 |

本包的处理方式是：**按机制重写为可执行流程**，把数字降到「现象」位，把模板、分工、验证协议升到「可执行」位。

## 接下来读什么

- 想知道**为什么**一个不可能的目标反而更好用 → [01 目标量级](01-target-level.md)
- 想直接**用**这条模板 → [02 模板拆解](02-prompt-anatomy.md)
- 想知道怎么配**模型与并行** → [03 模型分工](03-model-portfolio.md)
- 想知道怎么**防幻觉** → [04 验证协议](04-verification-protocol.md)
- 想知道**什么时候别用** → [05 边界与反模式](05-boundaries-and-antipatterns.md)
- 想把这套**搬到非代码领域** → [06 迁移](06-beyond-code.md)
