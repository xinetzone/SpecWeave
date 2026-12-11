---
id: "orca-bots-05-autonomy-and-memory"
type: Tutorial
title: "自主行为与记忆：Look around、Memory upkeep 与两个 Markdown 文件"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/05-autonomy-and-memory.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: orca-docs-bots
    - id: orca-docs-security
---

# 自主行为与记忆：Look around、Memory upkeep 与两个 Markdown 文件

除了你主动派的活和设的自动化，bot 自己会做两件小事[F-085][F-087](../references/facts.md)。这两件事都**用你 agent 的订阅额度**[F-085](../references/facts.md)。

## Look around：只读巡检

原文[F-085](../references/facts.md)：

> **Look around:** a few times a day, a bot on Claude Code or Codex reads what's waiting for you in Slack, Linear, GitHub and your projects, and lists next steps under **Suggestions**. It is read-only: it can't post or change files. By default it is scheduled every 4 hours from 8 AM to 8 PM on weekdays, and runs while Orca is running on the bot's computer.

拆成参数表：

| 项 | 默认值 |
|----|--------|
| 频率 | 每 4 小时 |
| 时间窗 | 工作日 8:00–20:00 |
| 读什么 | Slack、Linear、GitHub 和你的项目里等着你的事 |
| 产出 | 在 **Suggestions** 下列出下一步建议 |
| 权限 | **只读**：不能发帖、不能改文件 |
| 运行条件 | Orca 正在 bot 所在电脑上运行 |
| 适用 agent | Claude Code 或 Codex |

频率可以改，也可以关掉，入口在 bot 设置的 **Look around** 下[F-086](../references/facts.md)。

### 「只读」是平台强制的

这一条不在「告知」清单里，而在 Orca 的**强制**清单里[F-116](../references/facts.md)：

> **Looking around is read-only.** The scheduled run where a bot looks at your projects and suggests next steps can only read; anything that would write, run or send is refused.

也就是说，任何会写、运行或发送的动作都会被拒绝——**这是硬约束，不依赖模型自觉**。本包把它列为可迁移实践 T-6：无人值守的巡检动作必须无写权限。

## Memory upkeep：夜间整理记忆

原文[F-087](../references/facts.md)：

> **Memory upkeep:** by default, after a day with new chats, a bot on Claude Code or Codex tidies its memory that night after 3 AM, when it isn't paused or busy. A run missed while the computer was asleep can catch up once it wakes. You can review the changes, and restore `MEMORY.md` with **Undo** when it's available. Switch it to once a week, or turn it off, under **Memory upkeep** in the bot's settings.

| 项 | 默认行为 |
|----|---------|
| 触发条件 | 那天有新对话 |
| 时间 | 当晚 **凌晨 3 点之后** |
| 跳过条件 | bot 处于暂停或忙碌状态 |
| 补跑 | 电脑睡着错过的运行，醒来后补一次 |
| 可审 | 改动可以审 |
| 可回滚 | `MEMORY.md` 可用 **Undo** 恢复（可用时） |
| 可调 | 改成每周一次，或关掉 |

### 「无工具」也是平台强制的

> **Memory tidy-up has no tools.** The nightly memory tidy-up only replies; it can't run commands.[F-116](../references/facts.md)

夜间整理记忆的运行**只有回复能力，不能跑命令**。这和 Look around 的只读是同一类设计：给自主行为最小权限。

## 记忆就是两个 Markdown 文件

README 原文[F-028](../references/facts.md)：

> **Bot Memory in Markdown:** a bot's soul and memory are plain Markdown files (`SOUL.md`, `MEMORY.md`) you can read and edit.

| 文件 | 作用 |
|------|------|
| `SOUL.md` | bot 的「灵魂」：它是谁、怎么行事 |
| `MEMORY.md` | bot 的记忆：学到的东西、上下文 |

两条性质值得强调[F-108](../references/facts.md)：

- bot 的 soul、memory、abilities 都是**它文件夹里的普通文件**；
- 你可以读、可以改，也可以审夜间整理做的改动。

**可读可改可审可回滚**——这是本包推荐迁移的实践 T-7。把 agent 记忆存成纯文本，比黑箱向量库更可治理：能 diff、能审、能 Undo。

安全侧还有一条相关约束[F-122](../references/facts.md)：**bot 被告知永不把 secret 存进它的记忆**。注意这是「被告知」，属告知侧，不是强制。

## 三个自主行为的权限对照

把两件事和普通对话放在一起看，权限差异很清楚：

| 行为 | 触发 | 权限 | 强制还是告知 |
|------|------|------|-------------|
| 普通对话 / 接活 | 你或别人问 | 按权限模式（默认 Full access）[F-112](../references/facts.md) | 由 agent 决定问什么 |
| **Look around** | 工作日 8–20 点每 4 小时 | 只读，写/运行/发送一律拒绝 | **强制**[F-116](../references/facts.md) |
| **Memory upkeep** | 有新对话的当晚 3 点后 | 无工具，只能回复 | **强制**[F-116](../references/facts.md) |
| 事件自动化 | 连接器事件 | 按权限模式 | Who can ask 校验是强制的[F-116](../references/facts.md) |

这张表是理解 Orca 安全模型的关键切面：**自主行为的权限被压到最低，接活行为的权限默认最高**。

## 成本口径

两件事都**用你 agent 的 plan**[F-085](../references/facts.md)。Look around 默认每 4 小时跑一次（工作日 8–20 点，一天最多 4 次），如果 bot 接的 Slack 频道、Linear 项目、GitHub 仓库多，每次都要读一遍等着你的事。

文章没有提成本，本包按官方口径补一条提醒：**频繁的 Look around 是一笔持续的订阅消耗**，不需要就调低频率或关掉。

## 三问速判：要不要开着

| 问题 | 是 → 建议 | 否 → 建议 |
|------|----------|----------|
| 每天跨多个工具攒了一堆待办，需要有人替你排下一步？ | 开着 Look around，它只读、风险低[F-116](../references/facts.md) | 关掉，省订阅额度 |
| bot 跨多轮对话累积上下文，怕它忘事？ | 开着 Memory upkeep，凌晨 3 点后跑，可审可 Undo[F-087](../references/facts.md) | 每周一次或关掉 |
| bot 被别人从 Slack/Linear 问？ | **先处理权限**，再谈自主行为——见 [05 安全模型](07-security-permissions.md) | — |

## 本页结论

> Orca 的两个自主行为权限被压到最低：Look around 只读、Memory upkeep 无工具，且都是**平台强制**而非模型自觉。这与「接活时默认 Full access」形成鲜明对比——**自主的反而更安全，被人触发的反而更危险**。

## 下一步

- [04 运行环境与手机端](06-run-anywhere-and-mobile.md)：电脑必须醒着这条硬前提
- [05 安全模型](07-security-permissions.md)：默认权限、强制六条与告知五条
