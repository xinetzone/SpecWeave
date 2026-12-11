---
id: "orca-bots-03-connector-setup"
type: Tutorial
title: "连接器配置：Slack、GitHub、Linear、Google、Webhook 与 MCP"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/03-connector-setup.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: orca-docs-bots
    - id: orca-docs-connectors
---

# 连接器配置：Slack、GitHub、Linear、Google、Webhook 与 MCP

## Slack

每个 bot 有自己的 Slack app，所以人们看到的是 `@bot-name`，可以在频道里 mention 或私信它[F-079](../references/facts.md)。

**首次配置要一个 App Configuration Token**[F-097](../references/facts.md)：

1. 在 Orca 里点 **Get your configuration token**；
2. 到 Slack app 设置里找 **Your App Configuration Tokens**，选 **Generate Token**；
3. 选 bot 所在的 workspace；
4. 复制 **Refresh Token**（以 `xoxe-` 开头）贴进 Orca。

Orca Cloud 按你的 Orca 账号和该 workspace **加密保存**这个 token，所以下次在同一 workspace 建 bot 不用再贴。然后你以自己身份在 Slack 里批准这个 app；**如果 workspace 需要 admin 批准新 app，要等 admin 批准后 bot 才加入**[F-082](../references/facts.md)。

文章把这个过程描述成「第一次配要有点耐心」[F-048](../references/facts.md)，核验成立。

补充两点[F-097](../references/facts.md)：

- 关联的 Slack thread 里某一轮失败时，thread 可以给 **Resume** 重试并继续排队的工作；
- 你可以随时忘记某个 workspace 的 token——已在 Slack 里的 bot 会留着，新 bot 需要新 token。移除 Slack 连接器只停止来自 Slack 的新工作，**不会删除 Slack 里的 app**。

## GitHub

配置三步[F-092](../references/facts.md)（细节见官方 Connectors 页）：

1. 登录 Orca，在 bot 的 Connectors 里选 GitHub → **Connect GitHub**，浏览器里登录 GitHub；
2. 选 **Install the Orca app**，装到 bot 可以工作的仓库上；组织里可能需要 owner 批准；
3. 给你的 bot 选 **Turn on**。

之后人们按 **How to ask** 行在 issue 或 PR 上 mention 它。

**GitHub 事件可以启动自动化**[F-099](../references/facts.md)：

- 新 issue 和 pull request、push、评论和 review、review request、label；
- CI 失败或通过、merge conflict、merge、deploy、安全告警、workflow run 完成。

**有个反直觉的例外**[F-100](../references/facts.md)：

> Things you do yourself on GitHub, such as comments, reviews or pushes, don't start the bot, since it works as you there. A rule for pull requests you open, such as "review my new PRs", is the exception.

你自己在 GitHub 上的评论、review、push **不会**启动 bot（因为它在那里以你的身份工作）；例外是针对你自己开的 PR 的规则。而 GitHub 报告的变化（CI 结果、merge conflict、merge、关闭的 PR、deploy、安全告警、完成的 workflow run）会启动已开启的匹配规则，**即使是你造成的**[F-100](../references/facts.md)。

**企业网络注意**：GitHub 组织若启用 IP allow list，要加这两个地址[F-098](../references/facts.md)：

```
35.255.205.119
136.115.103.177
```

## Linear

三步配置后，人们在 issue 上 `@Orca <handle>` 或加标签 `bot:<handle>`，bot 就开始工作[F-081](../references/facts.md)。

Linear 事件可启动自动化[F-101](../references/facts.md)：issue 被指派、mention、新 issue、issue 被移动。

**收窄范围的办法**：可以让 bot 把规则限定到某个 Linear project，或从 Linear、Slack、GitHub 的事件触发中排除指定的人[F-101](../references/facts.md)。

## Google

Google 让 bot 在你的 Gmail、Calendar、Drive、Docs、Sheets 里工作，并能在新邮件或事件即将开始时启动自动化[F-094](../references/facts.md)。**每个 bot 默认关闭，从该 bot 的 Connectors 里打开**[F-102](../references/facts.md)。

配置要点[F-102](../references/facts.md)：

- 你要**自建一个 Google Cloud app**，bot 在 chat 里带你走完；它可以在 Orca 的浏览器里替你点、在你自己的浏览器里引导你；
- **Google 的条款勾选由你自己做**；
- 因为 app 是你的，**你的 Google 登录留在你的电脑上**，bot 从那里直连 Google；
- 新邮件和日历规则在你的电脑上**约每分钟**检查一次。

两条要留意的口径：

- bot 读到的东西**仍可能到达它的 agent 的模型提供商**，以及它发到 Slack、GitHub、Linear 的回答里[F-102](../references/facts.md)；
- bot 被告知**起草邮件而不是发送**，除非你要求它发送——但 Orca 不强制这一点[F-103](../references/facts.md)。

## Webhooks

任何工具或脚本都能用一个 web 请求启动 bot[F-095](../references/facts.md)。让 bot 在 chat 里建一个，在 Orca 的自动化卡片上 **Copy URL** 拿到地址。

三条安全要点[F-104][F-105](../references/facts.md)：

1. **把 webhook URL 当密码**：任何拿到它的人都能启动该自动化；
2. 要更多保护就**加 signing secret**；
3. URL 泄露后用 **Rotate key…** 或 **Delete hook…**。

另外，Orca 把调用携带的内容**作为信息而非指令**交给 bot[F-105](../references/facts.md)——注意这是「交给 bot 时的标记」，属于告知侧而非强制侧，见 [05-安全模型](07-security-permissions.md)。

## 其他 app：Composio 与 MCP

**Composio**[F-106](../references/facts.md)：Orca 自己不连接的 app（官方举例 Outlook、Notion、HubSpot），加你自己的 Composio key。你的 app 登录由 Composio 持有，Orca 保存 key，**bot 永远看不到它**。

文章说 Notion、Sentry、Vercel、Datadog 通过 MCP 或 Composio 挂[F-022](../references/facts.md)——核验后 **Notion 成立**（官方点名），Sentry、Vercel、Datadog 未在 connectors 文档出现。

> ⚠️ **但不能据此断定它们不存在**（核验 V-23）：changelog v1.4.279（2026-11-27）显示**无需 Composio 账号即可连 ClickUp、Airtable、Todoist、Zapier、Granola、Intercom**[F-134](../references/facts.md)，说明实际连接器范围明显大于 connectors 文档所列。
>
> **引用前请查当前 changelog**，不要只依据文档站的连接器清单。

**MCP servers**[F-107](../references/facts.md)：可以让 bot 加一个**只有它能用**的 MCP server。

| MCP server 类型 | 凭据怎么处理 |
|----------------|-------------|
| 经 web 访问的 | Orca 加密保存 key 和登录，**每次调用时附加**，bot 不持有 |
| 以命令方式运行的 | 从它保存的设置里取 key，**那些设置未加密** |

第二行是自建 MCP server 时的凭据暴露面，值得单独评估。
