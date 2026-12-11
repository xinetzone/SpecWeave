---
id: "orca-bots-example-01-first-bot"
type: Example
title: "示例一：从零建一个只读巡检 Bot"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/examples/01-first-readonly-bot.toml"
status: draft
stale_after: "2027-03-10"
source: "orca-docs-bots"
sources:
    - id: orca-docs-bots
    - id: orca-docs-security
    - id: orca-docs-connectors
---

# 示例一：从零建一个只读巡检 Bot

> **本示例未真机实测。** 步骤与判据取自官方 quickstart 与 security 文档，本包制作中未安装运行 Orca（见 [verification.md](../references/verification.md) 未覆盖边界）。执行时请以官方文档当前版本为准。

## 目标

建一个 bot，只做一件事：**每个工作日早上 9 点汇总某个仓库昨天变了什么、哪些需要我 review**。不接外部连接器，不让别人问。

这是官方 quickstart 给的第一个示例任务[F-024](../references/facts.md)，也是风险最低的起步形态。

## 前置条件

| # | 条件 | 判据 | 出处 |
|---|------|------|------|
| 1 | 本机装了最新版 Orca | 能启动 Orca | [F-064](../references/facts.md) |
| 2 | 本机已安装并**登录** Claude Code 或 Codex | 该 agent 能独立跑起来 | [F-064](../references/facts.md) |
| 3 | 目标仓库在本机有 checkout | 能 `git status` | — |
| 4 | 知道这会消耗你的订阅额度 | bot 的工作计入你选的 agent 的 plan | [F-064](../references/facts.md) |

## 步骤

### 1. 建 bot

侧边栏 **Bots** → **+**（New bot or group）→ **New bot** → **Start from scratch**[F-066](../references/facts.md)。

- 给它名字和头像；
- 「Who it is and what it does」里写一句职责，例如「汇总 acme/web 的每日变更并标出需要 review 的部分」；
- 检查「跑在哪台电脑、哪个 agent」那行，需要换点 **Change**——**bot 会一直留在你选的那台电脑上**[F-066](../references/facts.md)；
- 点 **Create**。在你点之前，什么都不会被创建。

### 2. 先把权限拧紧

**这一步官方 quickstart 没有强制，但本包按 security 文档强烈建议先做。**

新 bot 默认从 **Full access** 起步[F-112](../references/facts.md)。进 bot 设置，把权限模式从 Full access 改成 **Ask for approval**[F-113](../references/facts.md)。

判据：设置里显示的权限模式不再是 Full access。

> 哪怕这个 bot 只有你自己能问，默认全放行也意味着 agent 跑命令、改文件前不会停下来问你[F-112](../references/facts.md)。

### 3. 确认 Who can ask

默认只有你能问[F-083](../references/facts.md)。这个示例不需要加人，**保持默认**。

判据：**Who can ask** 列表里只有你自己。

### 4. 派第一个任务

在 bot 的 chat 里用大白话说[F-074](../references/facts.md)：

```
每个工作日早上 9 点，汇总一下 acme/web 昨天变了什么、哪些需要我 review。
```

官方说明[F-074](../references/facts.md)：bot 会建好自动化，并告诉你**它在哪跑、结果去哪**。

判据：

- bot 回复里说明了运行位置与结果去向；
- bot 的面板里出现这条自动化。

### 5. 核对自动化参数

官方口径[F-074](../references/facts.md)："Schedules can be hourly, daily, weekdays, weekly, cron or RRULE."

判据：自动化卡片上的调度类型是 **weekdays**（或等价的 cron/RRULE 表达），时间为 09:00。

> 文章列的语法里漏了 `weekdays` 一档[F-025](../references/facts.md)，核验见 V-04。

### 6. 决定 Look around 与 Memory upkeep

两个自主行为默认开着[F-085][F-087](../references/facts.md)：

| 行为 | 默认 | 本示例建议 |
|------|------|-----------|
| **Look around** | 工作日 8:00–20:00 每 4 小时，只读 | 不接 Slack/Linear/GitHub 连接器时，它读不到外部待办，**建议关掉**省额度[F-086](../references/facts.md) |
| **Memory upkeep** | 有新对话的当晚 3 点后 | 保留；它的改动可审、`MEMORY.md` 可 Undo[F-087](../references/facts.md) |

入口都在 bot 设置里[F-086][F-087](../references/facts.md)。

### 7. 验证第一次运行

等到下一个工作日 9 点后，检查[F-123](../references/facts.md)：

- bot 的 chat 历史里有这次自动化启动的对话；
- 这条自动化有**运行历史**；
- 输出里有「昨天变了什么」和「需要 review 的部分」两块。

## 验收清单

- [ ] bot 建好，职责描述与运行位置符合预期[F-066](../references/facts.md)
- [ ] 权限模式已从 Full access 改为 **Ask for approval**[F-112][F-113](../references/facts.md)
- [ ] **Who can ask** 只有自己[F-083](../references/facts.md)
- [ ] 自动化出现在 bot 面板，调度为工作日 09:00[F-026][F-074](../references/facts.md)
- [ ] bot 说明了它在哪跑、结果去哪[F-074](../references/facts.md)
- [ ] Look around 按需关闭[F-086](../references/facts.md)
- [ ] 首次运行后能在 chat 历史与自动化运行历史里查到[F-123](../references/facts.md)

## 不要在这一步做的事

| 别做 | 原因 |
|------|------|
| 立刻加 Slack / Linear / GitHub 连接器 | 连接器经 Orca Cloud 中转[F-090](../references/facts.md)，先把本机闭环跑通 |
| 立刻加队友进 Who can ask | 他们的请求跑在**你的 access、你的电脑**上[F-083](../references/facts.md) |
| 立刻开 webhook | 任何拿到 URL 的人都能启动自动化[F-104](../references/facts.md) |
| 接 Google | bot 读到的内容会到 Cloud 与模型提供商[F-090][F-109](../references/facts.md) |

## 常见失败信号

| 现象 | 可能原因 | 出处 |
|------|---------|------|
| 到点没跑 | bot 所在电脑睡着或离线；请求最多等一天 | [F-076](../references/facts.md) [F-077](../references/facts.md) |
| 合盖后停了 | Mac 合盖仍会睡；Keep computer awake 只防空闲睡眠 | [F-076](../references/facts.md) |
| 找不着结果 | 看 bot 的 chat 历史与自动化运行历史 | [F-123](../references/facts.md) |
| 记忆被改乱了 | 夜间整理的改动可审；`MEMORY.md` 可用 **Undo** 恢复 | [F-087](../references/facts.md) |

## 下一步

跑通这个只读 bot 之后，再按需逐步加能力——每加一项，先读 [05 安全模型](../concepts/07-security-permissions.md) 对应章节：

- 加连接器 → [02 连接器与触发](../concepts/02-connectors.md)
- 加队友 → [05 安全模型](../concepts/07-security-permissions.md) 的 Who can ask 一节
- 放常醒服务器 → [04 运行环境与手机端](../concepts/06-run-anywhere-and-mobile.md)
