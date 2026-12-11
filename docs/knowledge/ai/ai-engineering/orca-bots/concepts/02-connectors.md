---
id: "orca-bots-02-connectors"
type: Tutorial
title: "五个连接器：谁在问、以谁的身份、走哪条路"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/02-connectors.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: orca-docs-bots
    - id: orca-docs-connectors
---

# 五个连接器：谁在问、以谁的身份、走哪条路

## 连接器做三件事

官方定义[F-089](../references/facts.md)：

> Connectors do three things: let people ask your bot from Slack, GitHub and Linear; start its automations when something happens there, or when a webhook is called; and let it work in your other apps, such as Google.

也就是：**问它**、**触发它**、**让它在你的其他 app 里干活**。

添加方式：打开 bot 的 **Connectors** 标签 → **Add a connector** → 选服务。也可以直接在对话里让 bot 连，它会给你一张 **Connect** 卡片，**在你完成之前什么都不会连上**[F-089](../references/facts.md)。

## 一张表看清五个连接器

这张表来自官方 At a glance[F-091](../references/facts.md)~[F-095](../references/facts.md)，本包按「谁问 / 以谁的身份 / 走哪条路」重排：

| 连接器 | 人怎么问它 | bot 以谁的身份行事 | 走哪条路 |
|--------|-----------|------------------|---------|
| **Slack** | 频道里 `@bot-name`，或直接私信 | bot 自己，作为独立的 Slack app | Orca Cloud |
| **GitHub** | 在 issue 或 PR 上 mention，问法见 **How to ask** 行 | 在被问处以 Orca app 身份回复；其他 GitHub 工作用**你的账号**，push 用**你自己的 git login** | Orca Cloud |
| **Linear** | issue 上 `@Orca <handle>`，或加标签 `bot:<handle>` | 在被问处以 Orca app 身份回复；其他 Linear 工作用**你的账号** | Orca Cloud |
| **Google** | 不是提问场所；可在新邮件、即将开始的事件上启动自动化 | **你**，在 Gmail、Calendar、Drive、Docs、Sheets 里 | **你的电脑直连 Google** |
| **Webhooks** | 任何工具或脚本调它的 URL | 启动一个自动化，自身没有身份 | Orca Cloud |

**这张表里最该记住的是最后一列**：五个里四个走 Orca Cloud，只有 Google 是本机直连[F-090](../references/facts.md)。这直接决定了数据边界，详见 [05-安全模型](07-security-permissions.md)。

## 前置：Slack/GitHub/Linear/Webhooks 需要登录 Orca

> Slack, GitHub, Linear and webhooks connect through Orca Cloud, so you need to **Sign in to Orca** before you add them. Signed out, a bot keeps its chat and schedules, and its events pause until you sign in again.[F-090](../references/facts.md)

登出不会丢东西：chat 和 schedules 还在，只是事件暂停，直到重新登录。Google 不受影响，它不经 Cloud。

## 请求怎么到达你的电脑

> Your computer connects out to Orca Cloud and picks up new requests; nothing has to reach in. If the computer is asleep or offline, a person's request waits up to a day and then runs when it's back.[F-096](../references/facts.md)

**出站连接，不需要开入站端口**——这是部署上的利好。但同一机制意味着：请求内容必然经过 Cloud 中转，且电脑睡着时请求最多排队一天[F-077](../references/facts.md)。
