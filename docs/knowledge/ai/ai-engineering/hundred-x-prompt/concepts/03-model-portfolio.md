---
id: "hundred-x-prompt-03-model-portfolio"
type: Concept
title: "03 模型分工：探索、验证、实现三种角色"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/hundred-x-prompt/concepts/03-model-portfolio.toml"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: google-gemini4neon
    - id: google-antigravity-swarm
    - id: openai-codex-ultra
    - id: anthropic-fable52
category: "ai"
tags: ["100倍提示词", "提示词工程", "模型路由", "独立验证", "OKF", "概念"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "文章把三角分工写得非常明确"
---

# 03 模型分工：探索、验证、实现三种角色

## 角色表（本包核心可执行产出）

L3 文章把三角分工写得非常明确[F-031](../references/facts.md)：

| 角色 | 承担者 | 任务 | 期望的行为特征 | 关键约束 |
|------|-------|------|--------------|---------|
| 探索者 | Gemini（文中为 Gemini 4 Neon） | 从第一性原理重审系统，给出可能的优化方向 | **尽可能疯狂**，甚至给出看起来匪夷所思的方案 | 只出方案，不改代码 |
| 验证者 | Claude（文中为 Fable 5.2） | 独立判断方向是否成立、数据是否正确 | **极其挑剔**，最好把探索者的方案全部质疑一遍 | 必须自己读原始代码/数据/日志 |
| 实现者 | Codex | 把通过验证的方案落成改动 | 工程规范、可测试、可回滚 | 只做已验证的方向 |

配套的一句话原则是：**探索时要疯狂，验证时要挑剔**——两者由不同模型承担，不能由同一个模型既生成又验证[F-031](../references/facts.md)。

## 为什么要换模型，而不是换提示词

同一个模型做「生成」和「验证」时，共享同一套先验与同一批盲点。让它在同一次会话里自我批评，得到的通常是措辞层面的修补，而不是方向层面的否定。

L3 文章给出的实证是：Claude Fable 5.2 把 Gemini 的方案「驳斥了一大半」[F-028](../references/facts.md)，而且把结果发回给 Gemini 后，Gemini 也承认自己起初引以为傲的两个提速倍数确实有问题[F-030](../references/facts.md)。

> ⚠️ 这两条都是作者自述，没有对话记录可核[V-18](../references/verification.md)。但「换模型交叉检验」这个做法本身有独立理由，不必依赖该自述成立。

## 三模型性格差异（作者描述 vs 官方口径）

| 模型 | L3 作者描述[F-017](../references/facts.md) | 可核验的官方口径 |
|------|------------------------------------|----------------|
| Gemini 4 Neon | 世界知识极高、幻觉拉满、力大砖飞、敢下判断 | 官方卖点是 `fast end-to-end task completion` 与 `adapting cleanly to mid-task user corrections`（可控性榜单第 2）[F-046](../references/facts.md)[F-047](../references/facts.md)；家族中定位居中，速度是旗舰 Carbon 的 3 倍、成本 60%[F-045](../references/facts.md) |
| Claude Fable 5.2 | 高傲；会直接说「几乎没啥优化空间」[F-018](../references/facts.md) | 官方定位是「质疑并验证自己的工作、编排 subagents 循环改进」，能力位阶高于 Opus[F-055](../references/facts.md)[F-056](../references/facts.md) |
| GPT / Codex | 严谨；先跑数小时实验再称「实验不能证明」[F-018](../references/facts.md) | Codex Ultra 是并行子 agent 编排，4 agent 并行、Plus 起可用[F-052](../references/facts.md)[F-053](../references/facts.md) |

> 💡 **读法**：「世界知识高 + 幻觉拉满」在作者口中是优点，因为探索阶段需要的是**假设产量**而非准确率。同一条特征在验证阶段会变成致命缺陷——这正是必须换模型的原因。

## 多 Agent 并行：`/swarm` 到底是什么

L3 文章的表述是：`/swarm` 类似 Codex 的 Ultra，但「做得比 Codex 和 Claude 还要好」[F-020](../references/facts.md)；作者用它给 AIHOT 开了 6 路[F-019](../references/facts.md)，理由是「Gemini 4 实在是太粗心大意了，这样稳一些」[F-027](../references/facts.md)。

官方口径不同[F-048](../references/facts.md)[F-049](../references/facts.md)：

| 维度 | 官方说法 | L3 说法 |
|------|---------|--------|
| 设计动因 | **任务超出单会话**（如跨数十文件的迁移） | 弥补模型粗心 |
| 机制 | 一个 agent 成为 coordinator，按需增加各自独立会话的 worker agents，通过共享留言板协作；各 agent 在隔离工作区，改动不冲突 | 「开 6 路」 |
| 质量保障 | 另配 **verifier agents** 跑测试并挑战 diff | 未提及 |
| 模型编排 | 可让 Carbon 主导架构与验证、由更快模型并行做例行改动 | 未提及 |

> ⚠️ 两者不矛盾，但**动因不同**：官方是规模问题，作者是可靠性问题[V-04](../references/verification.md)。用 `/swarm` 之前先确认自己属于哪一种——如果是「怕模型出错」，官方的答案是加 verifier agents，而不是简单开多路。

### 截图里的真实形态

补采截图后可以看到这次运行的实际结构[F-070](../references/facts.md)[F-073](../references/facts.md)[F-074](../references/facts.md)：

| 项 | 截图显示 |
|----|---------|
| 输入框标签 | `/swarm (Preview & Quota Heavy)`——官方 UI 直接标注「配额消耗大」 |
| 模型与档位 | `Gemini 4 Neon Extra High` |
| 并行结构 | 系统与全部 13 个模块拆成 **6 条线**并行深查，另设 **1 位复核官** |
| 复核官职责 | 对照对外兼容规则与线上真实负载做交叉校验，避免「纸上谈兵」 |
| 交接方式 | 作者 4 项决策全回「同意」并指示「派给 Codex 做，你负责验收」；Codex 写完后由复核官**逐行审改动、跑全套构建与检查**，通过才上线 |

这张表比文章正文更有信息量：它把「三角分工」落成了可观察的角色（6 条执行线 + 1 复核官 + Codex 实现），也把官方说的 verifier agents 落成了具体职责。同时它给了成本侧第一个一手证据——**官方自己写着 Quota Heavy**。

> 💡 另一个可复用的旁证：`@rxin` 让 Neon 与 Opus 5.5 处理同一代码库，Neon 给出「基础表 121→98、视图 90→72、触发器 66→0」，Opus 回应「数据库已经很整洁，大幅简化不会带来什么收益，只删 7 张只写不读的表」[F-082](../references/facts.md)。这正是「探索者敢下判断 / 验证者保守」的一次真实对照。

## 成本侧的已知数字

| 项 | 数字 | 口径 |
|----|------|------|
| Codex Ultra 并行度 | 4 个 agent | 第三方汇总[F-053](../references/facts.md) |
| Codex Ultra 的 token 倍数 | 无官方数字；第三方估计 2–4 倍至 6–12 倍 | 区间估计[F-054](../references/facts.md) |
| Ultra 的收益 | Terminal-Bench 2.1 由 88.8% → 91.9% | 官方数字经第三方转述[F-053](../references/facts.md) |

> 💡 并行不是免费的。作者自己的结论也只是「提速蛮多」，未给倍数；把多 Agent 当默认选项会把成本放大数倍而收益不明。

## 一条可复用的分工判据

| 你的目标 | 该用什么 |
|---------|---------|
| 想要更多、更野的假设 | 换一个「敢下判断」的模型做探索 |
| 想砍掉错误方向 | 换一个**不同厂商**的模型做验证，且让它读原始数据 |
| 想把方向落成代码 | 用工程能力强的模型，只做已验证的方向 |
| 单会话装不下（跨数十文件） | 开并行 Agent，并**同时**配置 verifier agents |
| 只是怕模型出错 | 先补 verifier，别先加并行 |

## 下一步

分工解决「谁来说」，下一步解决「怎么判断它说的对不对」：[04 验证协议](04-verification-protocol.md)。
