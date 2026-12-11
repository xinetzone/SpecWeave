---
id: "orca-bots-00-orca-overview"
type: Tutorial
title: "Orca 是什么：一个跑你自己 Agent 的编排器"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/00-orca-overview.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: github-repo
    - id: github-api
    - id: orca-docs
---

# Orca 是什么：一个跑你自己 Agent 的编排器

## 一句话定位

Orca 是 Stably AI 开源的**桌面 IDE**，用来把你本机已经装好的 CLI 编程 Agent（Claude Code、Codex、Grok、Gemini CLI 等）并排跑在互相隔离的 git worktree 里[F-006][F-059](../references/facts.md)。

官方文档首段原文：

> Orca is the open-source desktop IDE for running Claude Code, Codex, Gemini CLI, and other coding agents side by side in isolated git worktrees.[F-059](../references/facts.md)

## 先搞清楚它不是什么

这三条来自官方文档的「What Orca is not」，比「它是什么」更能避免误判[F-060](../references/facts.md)：

| 不是什么 | 含义 |
|---------|------|
| **不是模型** | 它不提供模型能力，跑的是你已有的 Claude Code / Codex / OpenCode 订阅 |
| **不是 git 的替代品** | 每个 worktree 都是真的 git worktree，你随时可以 `cd` 进去用原生 git |
| **不是托管 VPS 产品** | 默认跑在你桌面上；远程算力用的是你自己控制的机器与云账号 |

README 里那句「Works with any CLI agent — if it runs in a terminal, it runs in Orca」[F-057](../references/facts.md) 是最准确的边界描述：**只要能在终端跑，就能进 Orca**。

## 面向谁

官方写得很直白：

> Orca is designed for people who already write code for a living and want to use AI as leverage — not as a replacement. It assumes you read diffs, care about commits, and keep a worktree tidy. If you're looking for a no-code tool, Orca is not that.[F-061](../references/facts.md)

也就是说，它假设你会读 diff、在意提交质量、愿意维护 worktree。**如果你要的是免代码工具，Orca 不是那个东西**。

## 仓库体量（2026-12-10 核验）

| 项 | 值 | 来源 |
|----|----|------|
| Star | 169,583 | GitHub REST API[F-050](../references/facts.md) |
| Fork | 10,893 | 同上[F-051](../references/facts.md) |
| Open issues | 12,539 | 同上[F-051](../references/facts.md) |
| 许可证 | MIT | API `license.spdx_id`[F-052](../references/facts.md) |
| 主语言 | TypeScript | API[F-054](../references/facts.md) |
| 创建时间 | 2026-03-17 | API[F-053](../references/facts.md) |
| 官网 | orca.dev | API `homepage` |

公众号文章称「Star 已经涨到 16 万+」[F-003](../references/facts.md)，核验值为 16.9 万，成立。

## 半年里的定位变化

文章指出首页介绍语换过[F-004](../references/facts.md)：

- **半年前**：定位是「一个窗口管多个 AI 编程 Agent 的桌面软件」[F-002](../references/facts.md)
- **现在**：README 标语为「Bots inside your agent IDE」[F-056](../references/facts.md)

仓库 description 也同步改写为：

> Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.[F-055](../references/facts.md)

从「管多个 Agent」到「养一堆 Bot」，差别在于**谁来发起任务**：前者是你手动开几个会话，后者是别人（或时间、事件）从 Slack、Linear、GitHub 直接派活，它干完把 PR 交回来等验收[F-005](../references/facts.md)（发布者解读）。

## 两个层次的能力

Orca 现在有两层用法，可以只用第一层：

| 层 | 做什么 | 需要什么 |
|----|--------|---------|
| **工作台层** | 手动开多个 Agent 会话，每个任务一个 worktree，在同一个窗口看进度、审 diff、决定合并[F-008][F-009](../references/facts.md) | 装好 Orca + 至少一个已登录的 CLI Agent |
| **Bot 层** | 建有名字、记忆、自动化规则的 Bot，从 Slack/Linear/GitHub/定时/事件接活，拆给 worker，交回 PR[F-012](../references/facts.md)~[F-020](../references/facts.md) | 在工作台层之上，额外配连接器与权限 |

第二层是本次文章的重点，也是风险集中的地方——**默认权限、谁可以问、数据去哪，这三件事文章一项没提**，本包在 [05-安全模型](07-security-permissions.md) 单列一篇。

## 上手前的三个前置条件

quickstart 的 Before you start[F-064](../references/facts.md)：

1. 本机装了最新版 Orca；
2. 本机已安装并**登录**了 Claude Code、Codex 或其他受支持的 agent；
3. 心里清楚：**bot 的工作计入你选的那个 agent 的订阅**。

第 3 条是最容易被忽略的成本口径——Orca 自己不烧 token，烧的是你已有订阅的额度[F-013](../references/facts.md)。

## 常见误判

| 误判 | 实际 |
|------|------|
| 「装上 Orca 就有 AI 编程能力了」 | 不提供模型；没有已登录的 CLI Agent 就没东西可编排[F-060](../references/facts.md) |
| 「它是云端服务，数据在别人那」 | 执行与凭据在本机；但 Slack/GitHub/Linear/webhook 请求经 Orca Cloud 中转[F-090](../references/facts.md)，详见 [05-安全模型](07-security-permissions.md) |
| 「合盖了它还在跑」 | bot 只在所住电脑醒着且在线时工作，Mac 合盖仍会睡[F-076](../references/facts.md) |
| 「免费开源 = 零成本」 | MIT 许可[F-052](../references/facts.md)，但 agent 用量走你自己的订阅[F-064](../references/facts.md) |
| 「文档站写的就是最新行为」 | 文档站存在时点滞后——手机群组 post（V-21）与连接器范围（V-23）两处，changelog 的新版行为已超出文档描述 |

## 支持的 Agent（核验时点）

README 列了 30 余项，末项是 `+ any CLI agent`[F-058](../references/facts.md)。核验确认可作为 Bot 运行的包括[F-133](../references/facts.md)：

Kiro、Kimi Code、Auggie、**Gemini CLI**、Kilo Code、MiMo Code、Droid、Goose（v1.4.269）；Cursor、GitHub Copilot、Hermes（v1.4.268）；Qwen Code（v1.4.271）。

> Gemini CLI 值得单独说明：README 的 agent 清单里没有它，但**文档站首段**[F-059](../references/facts.md)与 **changelog v1.4.269**[F-133](../references/facts.md)都明确列出——**双源确认可用**（核验 V-22）。这也提示：README 清单不等于完整支持列表。

## 本页结论

> Orca 是**已有订阅的编排器**，不是模型平台。它的价值在并发隔离与人在环上的调度；评估它时该问「并发与审查体验好不好」，而不是「它写代码强不强」。（本包洞察 I-1，见 [knowledge-map.md](../references/knowledge-map.md)）

## 下一步

- [01 Bot 与 worker](01-bots-and-workers.md)：Bot 是什么形态、worker 怎么隔离、Needs you 怎么用
- [02 连接器与触发](02-connectors.md)：从 Slack/Linear/GitHub/定时/事件派活
- [03 自主行为与记忆](05-autonomy-and-memory.md)：Look around 与 Memory upkeep
- [04 运行环境与手机端](06-run-anywhere-and-mobile.md)：本机、SSH、远程服务器、云 VM
- [05 安全模型](07-security-permissions.md)：默认权限、谁可以问、数据去向（本包增量最大的一篇）
- [06 安装与选型](09-install-and-fit.md)：安装命令、平台差异、值不值得用
