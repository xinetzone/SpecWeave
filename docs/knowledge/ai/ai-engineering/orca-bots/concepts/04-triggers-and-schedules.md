---
id: "orca-bots-04-triggers-and-schedules"
type: Tutorial
title: "定时与触发：调度语法、事件与三套独立触发面"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/04-triggers-and-schedules.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: orca-docs-bots
    - id: orca-docs-connectors
---

# 定时与触发：调度语法、事件与三套独立触发面

## 调度语法与事件触发

原文[F-074](../references/facts.md)：

> Schedules can be hourly, daily, weekdays, weekly, cron or RRULE.

文章列的是 hourly、daily、weekly、cron、RRULE[F-025](../references/facts.md)，**漏了 `weekdays` 一档**（核验 V-04）。

**用大白话说就行**——官方给的例子是「every weekday at 9」或「when a pull request is opened in acme/web」[F-074](../references/facts.md)。bot 会建好自动化，并告诉你它在哪跑、结果去哪。自动化显示在 bot 的面板里，可以随时暂停或恢复[F-026](../references/facts.md)。

文章引的官方例子[F-024](../references/facts.md)：

- 每个工作日早上 9 点汇总一下仓库昨天变了什么、哪些需要 review；
- CI 挂了判断一下是 flaky 还是真坏了。

**能触发哪些事件，取决于你加了哪些连接器**[F-075](../references/facts.md)。

## 事件触发与「谁可以问」是两套

这条容易被漏掉，官方写得很明确[F-119](../references/facts.md)：

> Event automations are separate from **Who can ask**. Once you turn on a rule such as "when someone posts in #eng", it starts for anyone in a place both you and the bot are in, even if only you can ask the bot.

**收窄 Who can ask 并不会收窄事件触发面**。要收窄就单独让 bot 限定监听范围，或暂停不需要的规则。这条被本包列为可迁移实践 T-5。

还有一个上下文细节[F-120](../references/facts.md)：在 bot 已参与的 thread 里，不能问它的人发的消息会**作为上下文保留**给 bot——他们不能启动或引导它的工作，但 **bot 会读**。

## 本页结论

> 五个连接器里四个走 Orca Cloud、只有 Google 本机直连；Slack 要一次性 token、GitHub 要装 app 并可能被 IP allow list 挡住、webhook URL 要当密码。**派活面铺得越开，触发面就越是独立于授权面**——开规则之前先想清楚这两件事。

## 下一步

- [03 自主行为与记忆](05-autonomy-and-memory.md)：不用你发指令，它自己会做的两件事
- [05 安全模型](07-security-permissions.md)：Who can ask、默认权限、强制与告知的分界
