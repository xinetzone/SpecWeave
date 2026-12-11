---
id: "orca-bots-07-security-permissions"
type: Tutorial
title: "默认权限、谁可以问、数据去向"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/07-security-permissions.toml"
status: draft
stale_after: "2027-03-10"
source: "orca-docs-security"
sources:
    - id: orca-docs-security
    - id: orca-docs-connectors
    - id: orca-docs-bots
---

# 默认权限、谁可以问、数据去向

> **本页是本包相对原文增量最大的一篇。** 公众号文章对权限、授权、数据流向、密钥处理只字未提，而这几项决定了「能不能在团队里用」。本页全部内容来自官方 Security 与 Connectors 文档。

## 先读这一句

Security 页开篇[F-108](../references/facts.md)："A bot works on your behalf, with your access. Read this page before you let other people ask your bot, or connect it to mail, issues or messages from outside."

**bot 用你的身份、你的权限工作。** 在让别人问你的 bot、或把它接到外部邮件/issue/消息**之前**，先读这一页。

## 一、默认权限是 Full access

四档权限模式，与任何 Orca chat 相同[F-111](../references/facts.md)：

| 模式 | 含义 |
|------|------|
| **Ask for approval** | 动作前停下来问你 |
| **Accept edits** | 接受编辑 |
| **Approve for me** | 替你批准 |
| **Full access** | **跑命令或改文件前不会停下来问** |

具体有哪些模式取决于 agent[F-111](../references/facts.md)。但默认值是关键[F-112](../references/facts.md)："**Orca's default chat permission is Full access**, so a new bot starts there too unless you change it."

**新 bot 从 Full access 起步**，除非你改它。官方给的解法[F-113](../references/facts.md)："For a bot other people can ask, or one that reads mail, issues or messages from outside, switch it to **Ask for approval** in its settings."

两个补充[F-114][F-115](../references/facts.md)：

- 有些 agent **没有审批模式**，它们的 bot 始终跑在 Full access；需要审批就选有审批模式的 agent，如 Claude Code 或 Codex；
- bot 请求批准时，**问它的那个人可以批准**——不是只有你能批。

> ⚠️ 这是本包洞察 I-2：**默认 Full access 与「别人可以问」是一对危险组合**。默认态下 agent 跑命令改文件不问你，而别人一旦进了 Who can ask，用的就是你的 access、你的电脑。官方解法是手动切 Ask for approval——**它不会自动帮你切**。

## 二、Who can ask：授权面的真实语义

默认只有你能问自己的 bot[F-083](../references/facts.md)。要让队友从 Slack、Linear、GitHub 问，需把他们加到 **Who can ask** 下。

官方把代价写得很直白[F-083](../references/facts.md)：

> Their requests run on **your** access, on your computer, so add only people you'd trust at your keyboard.

三条要点：

| 要点 | 说明 | 出处 |
|------|------|------|
| 请求跑在**你的 access** 上，不是他们自己的 | 他们能做的 = bot 能做的 | [F-083](../references/facts.md) |
| 他们能远程控制 bot | 启动、引导、批准、停止它的工作，用的是它在那台电脑上的 access | [F-083](../references/facts.md) |
| 不在列表的人问时 | Orca 通常回复让对方去找你：Slack 上私信，GitHub 和 Linear 上**公开回复**；由你在 Orca 里决定 | [F-084](../references/facts.md) |

官方给了一条建议：如果团队需要一个 bot，**考虑给团队单独建一个 bot**——它有自己的权限、Google 开关和工具，虽然仍然在那台电脑上以你的身份运行[F-083](../references/facts.md)。

### 事件自动化与 webhook 是另外两套

> Event automations are separate from **Who can ask**. Once you turn on a rule such as "when someone posts in #eng", it starts for anyone in a place both you and the bot are in, even if only you can ask the bot.[F-119](../references/facts.md)

> Webhooks are separate too. Anyone who has a webhook's URL can start its automation, unless you add a signing secret.[F-104](../references/facts.md)

**收窄 Who can ask 不会收窄事件触发面。** 收窄办法：让 bot 限定监听范围、把某些事件限定到特定的人、暂停不需要的规则[F-119](../references/facts.md)。

授权面实际有**三个独立入口**：Who can ask、event automations、webhooks——收窄一个不影响另外两个（可迁移实践 T-5）。

另有一条上下文细节[F-120](../references/facts.md)：bot 已参与的 thread 里，不能问它的人的消息**会作为上下文保留**——他们不能启动或引导工作，但 **bot 会读**。

## 三、数据去向：本机执行 ≠ 本机闭环

### bot 能碰到什么

| 在哪 | 能做什么 |
|------|---------|
| 它的电脑 | 你的文件、命令和账号，以你的身份，在权限允许范围内[F-108](../references/facts.md) |
| Slack | 以自己的 app 身份发帖（`@bot-name`）[F-091](../references/facts.md) |
| GitHub | 被问处以 Orca app 身份回复；评论、review、push 用你的身份[F-092](../references/facts.md) |
| Linear | 被问处以 Orca app 身份回复；评论、更新、创建 issue 用你的身份[F-093](../references/facts.md) |
| Google | 你为它打开的服务：读写邮件、用日历、读写 Drive/Docs/Sheets[F-094](../references/facts.md) |

**连接器只有在你添加之后才增加触达范围**[F-108](../references/facts.md)。

### 三条数据路径

| 路径 | 谁经手 | 保留多久 |
|------|--------|---------|
| **执行与凭据** | 本机 | — [F-108](../references/facts.md) |
| **Slack / GitHub / Linear / webhooks** | 经 Orca Cloud 中转 | 最近 thread 消息、未送达请求、webhook body（最多 7 天）[F-090](../references/facts.md)[F-110](../references/facts.md) |
| **Google** | 本机直连，不经 Cloud | — [F-094](../references/facts.md) |
| **模型侧** | bot 读到的内容发给该 agent 的模型提供商 | 取决于提供商[F-109](../references/facts.md) |

原文[F-110](../references/facts.md)："Some text can stay in Orca Cloud for a while after delivery. For example: recent thread messages the bot uses as context, a request that wasn't delivered (so you can send it again), and the bodies of webhook calls, kept for up to 7 days so you can look at them."

以及[F-109](../references/facts.md)："As with any agent session, what the bot reads is sent to that agent's model provider."

### 与文章口径的冲突

文章称「整个链路都留在你自己手里」[F-044](../references/facts.md)，核验判定为**口径冲突**（V-13）：

| 成立 | 不成立 |
|--------|--------|
| 执行在本机 | 请求经 Orca Cloud 中转 |
| 凭据在本机 | Cloud 保留部分文本最多 7 天 |
| 改动落在独立 worktree | bot 读到的内容会到模型提供商 |

准确说法：**「执行与凭据留在本机」，但「链路」不闭环**——四个连接器里只有 Google 本机直连。

> 本包洞察 I-4：出站连接 + 免开入站端口是**部署利好**，但同一机制意味着请求内容必然过 Cloud 中转。「本机执行」与「本机闭环」是两件事。
