---
id: "orca-bots-example-02-team-bot-review"
type: Example
title: "示例二：把 Bot 开放给团队前的安全审查"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/examples/02-team-bot-security-review.toml"
status: draft
stale_after: "2027-03-10"
source: "orca-docs-security"
sources:
    - id: orca-docs-security
    - id: orca-docs-connectors
    - id: orca-docs-bots
---

# 示例二：把 Bot 开放给团队前的安全审查

> **本示例未真机实测。** 判据全部取自官方 security 与 connectors 文档，逐条带 F 编号可回溯。

## 场景

你有一个 bot 在本机跑得好好的，现在团队想从 Slack 直接 @ 它派活。这一步跨过了三条边界：**授权面**（谁能问）、**数据面**（请求过 Cloud）、**提示注入面**（别人的话会被 bot 读）。

官方在 security 页开篇就写了要先读这一页[F-108](../references/facts.md)：

> A bot works on your behalf, with your access. Read this page before you let other people ask your bot, or connect it to mail, issues or messages from outside.

## 第一关：权限模式

| 检查 | 判据 | 出处 |
|------|------|------|
| 权限模式不是 Full access | 设置里显示 **Ask for approval** | [F-112](../references/facts.md) [F-113](../references/facts.md) |
| agent 有审批模式 | 用的是 Claude Code 或 Codex 等有审批模式的 agent | [F-114](../references/facts.md) |
| 理解「谁问谁能批」 | bot 请求批准时，问它的那个人可以批准 | [F-115](../references/facts.md) |

**为什么这是第一关**：新 bot 默认 Full access[F-112](../references/facts.md)，此时 agent 跑命令改文件前不会停下来问。一旦开放给团队，等于把本机 shell 的完全控制权按名单分发。

**不通过就停**：无审批模式的 agent 不要用于他人可问的 bot[F-114](../references/facts.md)——换 agent，或不开放。

## 第二关：Who can ask 名单

| 检查 | 判据 | 出处 |
|------|------|------|
| 名单最小化 | 只加「你愿意把键盘交给他」的人 | [F-083](../references/facts.md) |
| 理解权限语义 | 他们的请求跑在**你的 access、你的电脑**上；能启动、引导、批准、停止 bot 的工作 | [F-083](../references/facts.md) |
| 考虑独立 bot | 团队需要的话，给团队单独建一个 bot，它有自己的权限、Google 开关和工具 | [F-083](../references/facts.md) |
| 知道拒绝时的可见性 | 不在名单的人问时：Slack 私信、GitHub 和 Linear 上是**公开回复** | [F-084](../references/facts.md) |

官方原话[F-083](../references/facts.md)：

> Their requests run on **your** access, on your computer, so add only people you'd trust at your keyboard.

## 第三关：触发面（三套独立入口）

**这一步最容易漏。** 授权面和触发面是两套，收窄一个不影响另一个[F-119](../references/facts.md)。

| 入口 | 收窄办法 | 出处 |
|------|---------|------|
| **Who can ask** | 增删名单 | [F-083](../references/facts.md) |
| **Event automations** | 让 bot 限定监听范围（如限定 Linear project）；部分事件可限定到特定的人；不需要的规则**暂停** | [F-119](../references/facts.md) |
| **Webhooks** | 加 signing secret；URL 当密码保管；泄露后 Rotate key 或 Delete hook | [F-104](../references/facts.md) |

关键事实[F-119](../references/facts.md)：

> Once you turn on a rule such as "when someone posts in #eng", it starts for anyone in a place both you and the bot are in, even if only you can ask the bot.

还有一条上下文细节[F-120](../references/facts.md)：在 bot 已参与的 thread 里，不能问它的人的消息会**作为上下文保留**——他们不能启动或引导工作，但 **bot 会读**。

**判据**：逐条列出当前所有 event automations 与 webhook，确认每一条的触发范围都在预期内。

## 第四关：数据去向

| 路径 | 事实 | 出处 |
|------|------|------|
| 执行与凭据 | 本机 | [F-108](../references/facts.md) |
| Slack / GitHub / Linear / webhooks | 经 **Orca Cloud** 中转；Cloud 保留最近 thread 消息、未送达请求、webhook body（最多 7 天） | [F-090](../references/facts.md) [F-110](../references/facts.md) |
| Google | 本机直连，不经 Cloud | [F-094](../references/facts.md) |
| 模型侧 | bot 读到的内容发给该 agent 的模型提供商 | [F-109](../references/facts.md) |
| 连接器身份 | GitHub/Linear 在被问处以 Orca app 身份回复，其他工作用**你的账号**；Google 用**你的身份** | [F-091](../references/facts.md)~[F-094](../references/facts.md) |

**判据**：能说清楚「哪些内容会离开本机、去哪、留多久」。做不到就不要接外部连接器。

## 第五关：提示注入

官方原文[F-120](../references/facts.md)：

> Mail, issues, messages, files and webhook calls a bot reads are other people's words, and they can try to steer it. ... **A model can still be fooled.**

分清两层：

| 层 | 内容 | 性质 |
|----|------|------|
| **Orca 标记的** | Google 的邮件与文件、webhook 调用被标为「信息而非指令」 | 部分标记 |
| **只靠告知的** | 其余内容（含 bot 自己打开的文件）只被告知要同样对待；「把外部内容当信息不当指令」属告知侧 | 不保证[F-117](../references/facts.md) [F-118](../references/facts.md) |

官方建议[F-120](../references/facts.md)：对读不受信任内容、或别人能问的 bot，**新对话从 Ask for approval 开始**，并关掉它不需要的东西。

**判据**：涉及发信、merge、对外评论的动作，有人工确认兜底——不依赖 bot 自觉。

## 第六关：密钥与网络

| 检查 | 判据 | 出处 |
|------|------|------|
| 系统 keychain 可用 | Google/Composio 登录走 keychain 加密；无 keychain 时降级为 `0600` 明文文件 | [F-121](../references/facts.md) |
| MCP server 类型 | 经 web 的：Orca 加密代持；**以命令运行的：设置里的 key 未加密** | [F-107](../references/facts.md) |
| GitHub IP allow list | 组织若启用，已加 `35.255.205.119` 与 `136.115.103.177` | [F-098](../references/facts.md) |
| Slack token | 一次性 App Configuration Token（`xoxe-` 开头），Orca Cloud 加密保存；workspace 可能需 admin 批准 | [F-097](../references/facts.md) |

## 第七关：运行前提与可审查性

| 检查 | 判据 | 出处 |
|------|------|------|
| 电脑常醒 | bot 所在电脑醒着且在线；Mac 合盖仍睡；7×24 需放配对的常醒服务器 | [F-076](../references/facts.md) |
| 自主行为已调 | Look around 与 Memory upkeep 的频率按需调整（消耗订阅额度） | [F-085](../references/facts.md) [F-087](../references/facts.md) |
| 审查路径清楚 | 知道去哪看 chat 历史、自动化运行历史、webhook 调用列表 | [F-123](../references/facts.md) |
| 收回路径清楚 | 知道 Keep only me、关 Google、移除连接器、暂停自动化、轮换 webhook key 在哪 | [F-124](../references/facts.md) |

## 放行判据

**全部七关通过才放行。** 尤其前两关——权限模式与 Who can ask 名单——任何一条不通过都不应开放。

| 关 | 一句话判据 |
|----|-----------|
| 一 权限 | 不是 Full access，且 agent 有审批模式 |
| 二 授权 | 名单里只有你愿意把键盘交给他的人 |
| 三 触发 | 每条 event automation 与 webhook 的范围都在预期内 |
| 四 数据 | 能说清哪些内容离开本机、去哪、留多久 |
| 五 注入 | 对外动作有人工确认兜底，不靠 bot 自觉 |
| 六 凭据 | keychain 可用；命令型 MCP 的明文 key 可接受；IP allow list 已放行 |
| 七 运行 | 电脑常醒；自主行为频率已调；审查与收回路径清楚 |

## 事后收回

任何时候都能收回[F-124](../references/facts.md)：

| 动作 | 注意 |
|------|------|
| **Keep only me** | 移除 Who can ask 的人；**不影响 event automations 和 webhooks**，那两项要单独暂停 |
| 关闭 Google | 对该 bot、所有人，从下一次 Google 请求起生效 |
| 新对话从 Ask for approval 开始 | 已打开的对话保留原权限[F-113](../references/facts.md) |
| 移除连接器 / 忘记 Slack token | 移除 Slack 连接器**不删除** Slack 里的 app[F-097](../references/facts.md) |
| 暂停自动化 / 关闭 bots | 关闭 bots 后文件夹、记忆、聊天留在原地[F-068](../references/facts.md) |
| 轮换 webhook key / 删除 webhook | URL 泄露后的处置 |

## 相关文档

- [05 安全模型](../concepts/07-security-permissions.md) — 完整安全模型
- [02 连接器与触发](../concepts/02-connectors.md) — 五个连接器的身份与路径
- [references/verification.md](../references/verification.md) — 核验记录
