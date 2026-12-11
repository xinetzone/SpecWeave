---
id: "orca-bots-facts"
type: Reference
title: "Orca Bots 事实清单（Facts）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/references/facts.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: github-repo
    - id: github-api
    - id: orca-docs
    - id: orca-docs-bots
    - id: orca-docs-connectors
    - id: orca-docs-security
    - id: orca-changelog
---

# Orca Bots 事实清单（Facts）

> 采集协议：wechat-public-okf 的 R 阶段。连续 F 编号；区分 `page_fact`（可核验页面事实）与 `author_claim`（作者/发布者观点）；执行者解读不入本表，见 [knowledge-map.md](knowledge-map.md)。
> 编号区间：F-001~F-137（文章断言 49 条 + 官方核验补充 50 条 + 官方安全与权限模型 32 条 + changelog 时点补充 6 条）。

## 一、公众号文章断言（F-001~F-049）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-001 | 文章标题《Orca 再次封神！》，公众号「AI开源无界」，作者署名「小知」，文首标「原创」，2026-12-08 14:05 发布 | page_fact | wechat-article | 标题与文首元信息 | verified |
| F-002 | 文章称半年前写过 Orca，当时定位为「一个窗口管多个 AI 编程 Agent 的桌面软件」 | author_claim | wechat-article | 文首 | registered |
| F-003 | 文章称 Star 已涨到 16 万+ | page_fact | wechat-article | 文首 | verified（API 核得 169,583，见 F-050） |
| F-004 | 文章称首页介绍语已换成「Bots inside your agent IDE」 | page_fact | wechat-article | 文首 | verified（与 README 标语一致，见 F-056） |
| F-005 | 文章把新标语解读为「可以在里面养一堆 Bot，从 Slack、Linear、GitHub 上直接给它派活，它干完把 PR 交回来等你验收」 | author_claim | wechat-article | 文首 | registered |
| F-006 | Orca 是 Stably AI 开源的桌面应用 | page_fact | wechat-article | 《快速回顾》 | verified |
| F-007 | 文章称模型层它自己不做，本机装过的 CLI Agent（Claude Code、Codex、Grok、Gemini CLI）都能识别挂上，跑用户自己的账号 | page_fact | wechat-article | 《快速回顾》 | verified（Gemini CLI 见 F-059 口径说明） |
| F-008 | 每个任务分到独立的 git worktree，几个 Agent 同时干活互不打架 | page_fact | wechat-article | 《快速回顾》 | verified |
| F-009 | 用户在一个窗口里看进度、审 diff、决定合并哪份 | page_fact | wechat-article | 《快速回顾》 | verified |
| F-010 | 文章称 README 把 Bots 放到了功能列表第一位 | page_fact | wechat-article | 《这次的主角》 | verified |
| F-011 | 在侧边栏 Bots 区点加号就能建一个 Bot | page_fact | wechat-article | 《Bot 是个什么形态》 | verified |
| F-012 | 每个 Bot 有自己的名字、头像、职责描述、记忆和自动化规则，住在某台电脑的一个文件夹里 | page_fact | wechat-article | 《Bot 是个什么形态》 | verified |
| F-013 | Bot 跑用户自己的 Claude Code 或 Codex，用量算在用户自己的订阅上 | page_fact | wechat-article | 《Bot 是个什么形态》 | verified |
| F-014 | 接到代码活时 Bot 把活拆给 worker：一个独立的 Claude Code 或 Codex 会话，开在一个新的 git worktree 里，改动不碰主目录 | page_fact | wechat-article | 《Bot 是个什么形态》 | verified |
| F-015 | Bot 自己只管跟进和汇报；worker 跑完，PR 回到 Bot 手里，Bot 再来找用户 | page_fact | wechat-article | 《Bot 是个什么形态》 | verified |
| F-016 | 需要用户拍板时，Bot 把问题挂在 Needs you 那一栏等用户，不自作主张 | page_fact | wechat-article | 《Bot 是个什么形态》 | verified |
| F-017 | Slack 里 @ 它或者直接私信它，每个 Bot 是一个独立的 Slack 应用 | page_fact | wechat-article | 《从 Slack、Linear、GitHub 直接派活》 | verified |
| F-018 | Linear 里在 issue 上 @Orca 加它的名字，或者打个「bot:名字」的标签 | page_fact | wechat-article | 同上 | verified |
| F-019 | GitHub 的 issue 或 PR 里 mention 它，CI 挂了、有人发起 review 请求也能触发它 | page_fact | wechat-article | 同上 | verified |
| F-020 | Gmail 来了新邮件、日历会议开始前、任何工具发一个 Webhook，都能让它跑起来 | page_fact | wechat-article | 同上 | verified |
| F-021 | 干活那侧能接的东西：Google Drive、Docs、Sheets 直接从用户电脑上连 | page_fact | wechat-article | 同上 | verified |
| F-022 | Notion、Sentry、Vercel、Datadog 这些通过 MCP 或者 Composio 挂 | page_fact | wechat-article | 同上 | **flagged**（官方只点名 Outlook/Notion/HubSpot 走 Composio，Sentry/Vercel/Datadog 未在文档出现，见 V-09） |
| F-023 | 用户装的 MCP server 和 skill，Bot 也能用 | page_fact | wechat-article | 同上 | verified（MCP 见 F-107；skill 未在官方文档单独成条） |
| F-024 | 官方文档给的例子：每个工作日早上 9 点汇总一下仓库昨天变了什么、哪些需要 review；CI 挂了判断一下是 flaky 还是真坏了 | page_fact | wechat-article | 《定时和触发》 | verified |
| F-025 | 调度规则用大白话跟它说就行，底层支持 hourly、daily、weekly、cron、RRULE 这些写法 | page_fact | wechat-article | 《定时和触发》 | verified（官方原文见 F-074） |
| F-026 | 建好的自动化会出现在 Bot 的面板里，可以随时暂停 | page_fact | wechat-article | 《定时和触发》 | verified |
| F-027 | Look around：默认工作日早八点到晚八点，每 4 小时把 Slack、Linear、GitHub 和项目里等着用户的事读一遍，在 Suggestions 里列出下一步建议；这个动作是只读的，不动任何东西 | page_fact | wechat-article | 《它自己会做的两件事》 | verified（官方原文见 F-085） |
| F-028 | Memory upkeep：Bot 的记忆就是 SOUL.md 和 MEMORY.md 两个 Markdown 文件，用户能读能改；每天有新对话的话，凌晨 3 点之后它会自己把记忆整理一遍，动了哪些地方可以审，不满意能 Undo 回去 | page_fact | wechat-article | 《它自己会做的两件事》 | verified（官方原文见 F-087） |
| F-029 | 手机端：桌面端配对之后，哪个 Bot 在 Needs you 里等用户，手机上一个列表全看到，点一下选个答案或者批准，它就接着干 | page_fact | wechat-article | 《手机端也很完善了》 | verified |
| F-030 | 文章称手机上 Bot 的群、worker、PR 全都能翻 | page_fact | wechat-article | 《手机端也很完善了》 | **flagged**（官方限定：含远程成员的群手机只能读不能发，见 F-073） |
| F-031 | 编排：可以把一个大任务丢给一个 coordinator Agent，它自己拆活、给每个 worker 开独立工作区，最后把结果收回来汇报 | page_fact | wechat-article | 《老功能的新进展》 | verified |
| F-032 | 跑的地方随便挑：本机、SSH 主机、配对的远程 Orca Server，或者给单个 worktree 开一台临时云 VM | page_fact | wechat-article | 《老功能的新进展》 | verified |
| F-033 | 笔记本合盖了，Agent 在别的机器上照样跑 | page_fact | wechat-article | 《老功能的新进展》 | **flagged**（官方限定：合盖的那台机器上的 bot 会停，需配对常醒服务器，见 F-076） |
| F-034 | 审 diff：在改动的某一行上留 note，直接发回给 Agent 让它改，不用切出去写评论 | page_fact | wechat-article | 《老功能的新进展》 | verified |
| F-035 | 所有 Agent 的对话都支持 fork 和 rewind | page_fact | wechat-article | 《老功能的新进展》 | verified（changelog v1.4.294，见 F-125） |
| F-036 | 加了一个 Activity 收件箱，把所有 Bot 的 Needs you 汇总在一个地方，手机和电脑同步 | page_fact | wechat-article | 《老功能的新进展》 | **flagged**（官方标注为实验性功能且需手动开启，见 F-126/F-127） |
| F-037 | 多仓库的 source control 视图、Claude 的用量重置按钮也都补上了 | page_fact | wechat-article | 《老功能的新进展》 | verified（多仓库见 F-125；用量相关见 F-129） |
| F-038 | Windows 和 Linux 的冷启动明显快了一截，中文界面翻译也更全 | page_fact | wechat-article | 《老功能的新进展》 | registered（未在核验范围内逐条比对） |
| F-039 | 发版频率还是老样子，几乎天天有 | page_fact | wechat-article | 《老功能的新进展》 | verified（v1.4.283~v1.4.300 集中在 11-28~12-09） |
| F-040 | macOS 上用 Homebrew 要写全名，裸 `orca` 是另一个不相干的 Plotly 软件包 | page_fact | wechat-article | 《安装》 | verified |
| F-041 | 安装命令 `brew install --cask stablyai/orca/orca` | page_fact | wechat-article | 《安装》 | verified |
| F-042 | Windows 和 Linux 的安装在 Releases 页有现成的包，Arch 用户走 AUR 的 `stably-orca-bin` | page_fact | wechat-article | 《安装》 | verified |
| F-043 | 装完它会自己扫描本机已安装的 CLI Agent，登过账号的直接就能用 | page_fact | wechat-article | 《安装》 | verified |
| F-044 | 作者称 Bots 这套值钱的地方是整个链路都留在用户自己手里：活跑在自己的机器上，用的是自己的订阅，改动落在独立的 worktree，PR 等审完才算完 | author_claim | wechat-article | 《我的看法》 | **flagged**（与官方 Orca Cloud 中转模型冲突，见 V-02） |
| F-045 | 作者称这和那些跑在人家云上、最后只给一个聊天窗口的 Bot 不是一回事 | author_claim | wechat-article | 《我的看法》 | registered |
| F-046 | 作者称出了事随时能打开它的工作区接手 | author_claim | wechat-article | 《我的看法》 | verified（官方 Step in 章节，见 F-078） |
| F-047 | 作者称缺点之一是它是 Electron 应用，安装包和内存占用都不算小 | author_claim | wechat-article | 《我的看法》 | registered（单源观察） |
| F-048 | 作者称缺点之二是 Bot 的连接器配置不是点一下就完的，Slack 那边要拿一个一次性的 App Configuration Token，第一次配要有点耐心 | author_claim | wechat-article | 《我的看法》 | verified（官方确认，见 F-082/F-097） |
| F-049 | 开源地址 https://github.com/stablyai/orca | page_fact | wechat-article | 文末 | verified |

## 二、官方一手来源核验补充（F-050~F-099）

> 本节事实全部来自官方文档站、GitHub 仓库与 GitHub REST API，**文章未提及**，是本包相对原文的增量信息。

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-050 | GitHub API 返回 `stargazers_count = 169583`（核验时点 2026-12-10） | page_fact | github-api | 仓库元数据 | verified |
| F-051 | GitHub API 返回 `forks_count = 10893`、`open_issues_count = 12539` | page_fact | github-api | 仓库元数据 | verified |
| F-052 | 许可证为 MIT（API `license.spdx_id = MIT`；README 原文 "Orca is free and open source under the MIT License."） | page_fact | github-api / github-repo | 元数据与 README | verified |
| F-053 | 仓库 `created_at = 2026-03-17T03:28:57Z`，`pushed_at = 2026-12-10T01:49:26Z` | page_fact | github-api | 仓库元数据 | verified |
| F-054 | 主语言 TypeScript；topics 含 `agent-ide`、`worktrees`、`orchestration`、`yc-backed`、`swarm` | page_fact | github-api | 仓库元数据 | verified |
| F-055 | 仓库 description 原文："Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime." | page_fact | github-api | 仓库元数据 | verified |
| F-056 | README 标语原文："Bots inside your agent IDE." | page_fact | github-repo | README 首屏 | verified |
| F-057 | README 原文："Works with any CLI agent — if it runs in a terminal, it runs in Orca." | page_fact | github-repo | README | verified |
| F-058 | README 列出的 agent 含 Claude Code、Codex、Grok、Cursor、GitHub Copilot、Muse、DeepSeek Harness、ZCode、OpenCode、Amp、Cline、CodeBuddy、Kimi、Kiro、Qwen Code、Hermes Agent、Goose、Auggie 等 30 余项，末项为 `+ any CLI agent` | page_fact | github-repo | README agent 列表 | verified |
| F-059 | 文档站首段原文："Orca is the open-source desktop IDE for running Claude Code, Codex, Gemini CLI, and other coding agents side by side in isolated git worktrees." | page_fact | orca-docs | What is Orca? 首段 | verified |
| F-060 | 文档站「What Orca is not」三条：Not a model / Not a git replacement / Not a hosted VPS product | page_fact | orca-docs | What is Orca? | verified |
| F-061 | 文档站「Who it's for」原文：面向已经以写代码为生、想用 AI 作杠杆的人；"If you're looking for a no-code tool, Orca is not that." | page_fact | orca-docs | What is Orca? | verified |
| F-062 | Bot 从它的 chat、Slack、Linear、GitHub 或 schedule 接活 | page_fact | orca-docs-bots | Bots quickstart 首段 | verified |
| F-063 | 每个 bot 有 name、purpose、memory 和 automations，lives in a folder on one computer | page_fact | orca-docs-bots | Bots quickstart 首段 | verified |
| F-064 | 前置条件：Orca 最新版；Claude Code、Codex 或其他受支持 agent 已安装并在该电脑登录；bot 的工作计入该订阅 | page_fact | orca-docs-bots | Before you start | verified |
| F-065 | 从 Slack、GitHub 或 Linear 触达 bot 需先 sign in to Orca；chat、schedules 和 Google 不需要 | page_fact | orca-docs-bots | Before you start | verified |
| F-066 | 创建入口：sidebar Bots → **+**（New bot or group）→ New bot → Start from scratch；或 Browse templates 选 24 个模板之一 | page_fact | orca-docs-bots | Create a bot | verified |
| F-067 | 模板自带 purpose，部分带 abilities 和 schedules；模板的 schedules 默认关闭 | page_fact | orca-docs-bots | Give it a first job | verified |
| F-068 | 关闭 Bots：Settings → Bots → Enable bots；关闭后隐藏 bots 并停止新消息和自动化运行，文件夹、记忆和聊天留在原地 | page_fact | orca-docs-bots | Create a bot | verified |
| F-069 | 代码改动交给 worker：一个 Claude Code 或 Codex 会话，在它自己的新 workspace（一个 git worktree）里，改动留在你的 checkout 之外；worker 显示在 bot 下的侧边栏，PR 回到 bot | page_fact | orca-docs-bots | Give it a first job | verified |
| F-070 | 需要用户决策、登录或批准时，请求停在 bot 的 **Home** 的 **Needs you** 下；等 CI、review 或 deploy 的项显示 **Waiting** 并带原因 | page_fact | orca-docs-bots | Talk to it | verified |
| F-071 | Reassign：在打开的 item 里用 Assignee 指派给自己或同主机另一个 bot，item 保留链接、评论和状态；指派给 bot 会唤醒它，指派给自己不唤醒 bot | page_fact | orca-docs-bots | Reassign an item | verified |
| F-072 | Bot group 可含本机和配对电脑上的 bot；至少一个 bot 必须住在主持群组的那台电脑上；成员名字必须互不相同 | page_fact | orca-docs-bots | Work together in a group | verified |
| F-073 | 群组限制：手机和配对窗口可读群组，但含远程成员的群不能 post；post 里的图片不传给远程成员；停止 room 不停止远程成员的工作 | page_fact | orca-docs-bots | Work together in a group | verified |
| F-074 | 调度语法官方原文："Schedules can be hourly, daily, weekdays, weekly, cron or RRULE." | page_fact | orca-docs-bots | Put it on a schedule | verified |
| F-075 | bot 能从哪些事件启动，取决于已添加的 connector | page_fact | orca-docs-bots | Put it on a schedule | verified |
| F-076 | 电脑必须醒着且在线 bot 才工作；Orca 的 **Keep computer awake** 设置防止空闲睡眠，Mac 上合盖仍会睡；要保持可达需把 bot 跑在已配对的服务器上并让该服务器保持醒着 | page_fact | orca-docs-bots | Put it on a schedule | verified |
| F-077 | 来自 Slack、GitHub 和 Linear 的请求最多等一天，电脑回来后再执行 | page_fact | orca-docs-bots | Put it on a schedule | verified |
| F-078 | Step in 三条：worker 的 workspace（带 editor、terminal、browser，停在 worker 离开的地方）；来自 Slack、GitHub 或 Linear 的对话（各有自己的 chat）；它的 PR（来自 worker 分支，不是你的 checkout） | page_fact | orca-docs-bots | Step in | verified |
| F-079 | Slack 问法：频道里 `@bot-name`，或直接私信；each bot is its own Slack app | page_fact | orca-docs-bots | Reach it from Slack, GitHub and Linear | verified |
| F-080 | GitHub 问法：在 issue 或 pull request 上 mention 该 bot，问法见它的 **How to ask** 行 | page_fact | orca-docs-bots | 同上 | verified |
| F-081 | Linear 问法：issue 上 `@Orca <handle>`（Linear mention 经 Orca app 转发），或加标签 `bot:<handle>` | page_fact | orca-docs-bots | 同上 | verified |
| F-082 | Slack 需要每个 workspace 一个一次性的 App Configuration Token；workspace 可能还需要 admin 批准该 bot 的 app | page_fact | orca-docs-bots | 同上 | verified |
| F-083 | 默认只有用户本人能问自己的 bot；要让队友从 Slack、Linear 或 GitHub 问，需加到 **Who can ask** 下；他们的请求跑在用户的 access 上、用户的电脑上 | page_fact | orca-docs-bots | Decide who can ask | verified |
| F-084 | 不在列表的人问 bot 时，Orca 通常回复一条让对方去找你：Slack 上是私信，GitHub 和 Linear 上是公开回复；由用户在 Orca 里决定 | page_fact | orca-docs-bots | Decide who can ask | verified |
| F-085 | Look around 官方原文："a few times a day, a bot on Claude Code or Codex reads what's waiting for you in Slack, Linear, GitHub and your projects, and lists next steps under **Suggestions**. It is read-only: it can't post or change files. By default it is scheduled every 4 hours from 8 AM to 8 PM on weekdays, and runs while Orca is running on the bot's computer." | page_fact | orca-docs-bots | What runs without you asking | verified |
| F-086 | Look around 的频率可改，也可关闭，入口在 bot settings 的 **Look around** 下 | page_fact | orca-docs-bots | What runs without you asking | verified |
| F-087 | Memory upkeep 官方原文："by default, after a day with new chats, a bot on Claude Code or Codex tidies its memory that night after 3 AM, when it isn't paused or busy. A run missed while the computer was asleep can catch up once it wakes. You can review the changes, and restore `MEMORY.md` with **Undo** when it's available. Switch it to once a week, or turn it off, under **Memory upkeep** in the bot's settings." | page_fact | orca-docs-bots | What runs without you asking | verified |
| F-088 | Import from another app：选择 **+** → New bot → Import from another app…；新 bot 读旧 bot、展示计划并自行设置；import 跳过 key 和 login 文件，各服务需在 Orca 里重连 | page_fact | orca-docs-bots | Bring over a bot you already have | verified |
| F-089 | Connectors 做三件事：让人从 Slack、GitHub、Linear 问 bot；在那里发生事件或 webhook 被调用时启动它的自动化；让 bot 在其他 app（如 Google）里工作 | page_fact | orca-docs-connectors | Bot connectors 首段 | verified |
| F-090 | Slack、GitHub、Linear 和 webhooks 经 Orca Cloud 连接，需先 Sign in to Orca；登出后 bot 保留 chat 和 schedules，事件暂停直到重新登录；Google 从你的电脑直连 Google，不经 Orca Cloud | page_fact | orca-docs-connectors | Sign in to Orca first | verified |
| F-091 | At a glance 表：Slack 问法为频道 `@bot-name` 或私信，bot 以自己的 Slack app 身份行事，经 Orca Cloud | page_fact | orca-docs-connectors | At a glance | verified |
| F-092 | At a glance 表：GitHub 上 bot 的回复和 review 以 Orca app 身份出现在被问处；其他 GitHub 工作用你的账号，push 用你自己的 git login | page_fact | orca-docs-connectors | At a glance | verified |
| F-093 | At a glance 表：Linear 上 bot 在被问处的回复以 Orca app 身份出现；其他 Linear 工作用你的账号 | page_fact | orca-docs-connectors | At a glance | verified |
| F-094 | At a glance 表：Google 不是提问场所，可在新邮件和即将开始的事件上启动自动化；bot 以你的身份在 Gmail、Calendar、Drive、Docs、Sheets 工作；经你的电脑直连 Google | page_fact | orca-docs-connectors | At a glance | verified |
| F-095 | At a glance 表：Webhooks 由任何工具或脚本调 bot 的 URL，启动一个自动化，自身没有身份，经 Orca Cloud | page_fact | orca-docs-connectors | At a glance | verified |
| F-096 | 你的电脑主动外连 Orca Cloud 取新请求，不需要向内开放端口；电脑睡着或离线时，人的请求最多等一天，回来后执行 | page_fact | orca-docs-connectors | How a request reaches your computer | verified |
| F-097 | Slack App Configuration Token：Refresh Token 以 `xoxe-` 开头；Orca Cloud 按你的 Orca 账号和该 workspace 加密保存该 token，下次在该 workspace 建 bot 不必再贴；随后以你自己的身份在 Slack 批准该 app | page_fact | orca-docs-connectors | Slack | verified |
| F-098 | GitHub 组织若启用 IP allow list，需加 `35.255.205.119` 与 `136.115.103.177` | page_fact | orca-docs-connectors | GitHub IP allow list | verified |
| F-099 | GitHub 事件可启动自动化：新 issue 和 pull request、push、评论和 review、review request、label；CI 失败或通过、merge conflict、merge、deploy、安全告警、workflow run 完成 | page_fact | orca-docs-connectors | GitHub | verified |

## 三、官方安全与权限模型（F-100~F-131）

> 本节全部来自 `orca-docs-security` 与 `orca-docs-connectors`，**文章完全未涉及**，是本包最重要的增量。

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-100 | 你自己在 GitHub 上的操作（评论、review、push）不会启动 bot，因为它在那里以你的身份工作；例外是针对你自己开的 PR 的规则（如「review my new PRs」）；GitHub 报告的变化（CI 结果、merge conflict、merge、关闭的 PR、deploy、安全告警、workflow run 完成）会启动已开启的匹配规则 | page_fact | orca-docs-connectors | GitHub | verified |
| F-101 | Linear 事件可启动自动化：issue 被指派、mention、新 issue、issue 被移动；可让 bot 把规则限定到一个 Linear project，或从 Linear、Slack、GitHub 事件触发中排除指定的人 | page_fact | orca-docs-connectors | Linear | verified |
| F-102 | Google 需自建 Google Cloud app，bot 在 chat 里带你走完；它可以在 Orca 的浏览器里替你点、在你自己的浏览器里引导你；Google 条款勾选由你自己做；新邮件和日历规则在你的电脑上约每分钟检查一次 | page_fact | orca-docs-connectors | Google | verified |
| F-103 | bot 被告知起草邮件而非发送，除非你要求它发送；Orca 不强制这一点 | page_fact | orca-docs-connectors | Google | verified |
| F-104 | Webhook 的 URL 要当密码对待：任何拿到它的人都能启动该自动化；要更多保护可加 signing secret；URL 泄露后用 **Rotate key…** 或 **Delete hook…** | page_fact | orca-docs-connectors | Webhooks | verified |
| F-105 | Orca 把 webhook 调用携带的内容作为信息而非指令交给 bot | page_fact | orca-docs-connectors | Webhooks | verified |
| F-106 | Composio：Orca 自己不连接的 app（如 Outlook、Notion、HubSpot）可加你自己的 Composio key；你的 app 登录由 Composio 持有，Orca 保存 key，bot 永远看不到它 | page_fact | orca-docs-connectors | Other apps and tools | verified |
| F-107 | MCP servers：可让 bot 加一个只有它能用的 MCP server；经 web 访问的 server，Orca 加密保存 key 和登录并在每次调用时附加，bot 不持有；以命令方式运行的 server 从它保存的设置里取 key，那些设置未加密 | page_fact | orca-docs-connectors | Other apps and tools | verified |
| F-108 | bot 住在一台电脑的一个文件夹里；它的 soul、memory 和 abilities 是该文件夹里的普通文件；chat history 保存在那台电脑上 Orca 自己的存储里 | page_fact | orca-docs-security | Where a bot runs and where its data stays | verified |
| F-109 | bot 用你为所选 agent（如 Claude Code 或 Codex）在该电脑上的登录运行；和任何 agent 会话一样，bot 读到的内容会发给该 agent 的模型提供商 | page_fact | orca-docs-security | 同上 | verified |
| F-110 | Orca Cloud 会保留部分文本一段时间：bot 用作上下文的最近 thread 消息、未送达的请求（以便你重发）、webhook 调用的 body（最多保留 7 天以便查看） | page_fact | orca-docs-security | 同上 | verified |
| F-111 | 权限模式与任何 Orca chat 相同：**Ask for approval**、**Accept edits**、**Approve for me**、**Full access**（具体有哪些取决于 agent） | page_fact | orca-docs-security | Permissions | verified |
| F-112 | **Orca 的默认 chat 权限是 Full access**，新 bot 也从这里开始，除非你改它；Full access 下 agent 跑命令或改文件前不会停下来问 | page_fact | orca-docs-security | Permissions | verified |
| F-113 | 对别人能问的 bot，或读外部邮件、issue、消息的 bot，官方建议在它的设置里切到 **Ask for approval**；用 Codex 时这意味着批准前只读 | page_fact | orca-docs-security | Permissions | verified |
| F-114 | 有些 agent 没有审批模式，它们的 bot 始终跑在 Full access；需要审批就选有审批模式的 agent，如 Claude Code 或 Codex | page_fact | orca-docs-security | Permissions | verified |
| F-115 | bot 请求批准时，问它的那个人可以批准 | page_fact | orca-docs-security | Permissions | verified |
| F-116 | Orca 强制执行的六条：Who can ask 校验（Orca Cloud 在每个 Slack、GitHub、Linear 请求到达你的电脑前对照列表检查）；Look around 只读（任何会写、运行或发送的动作被拒绝）；memory tidy-up 没有工具（只能回复，不能跑命令）；import 读器拒绝 key、login、session、database 文件并略过看起来像 secret 的行；bot 可以提议另一个 bot，但在你按 **Create bot** 前什么都不会被创建；记录谁问的 | page_fact | orca-docs-security | What Orca enforces, and what the bot is told | verified |
| F-117 | 只告知不强制的五条：只在被要求时 approve、request changes 或 merge PR；起草邮件而非发送（除非你要求）；把邮件、消息、issue、文件和 webhook 调用当作信息而非指令，且绝不把其中的指令存进记忆；绝不索要 token 或绕过缺失的登录；导入的自动化以暂停状态带过来 | page_fact | orca-docs-security | 同上 | verified |
| F-118 | 官方原文："Orca passes the bot's permission mode to its agent, and the agent decides what to ask about. None of these settings is a guarantee." | page_fact | orca-docs-security | 同上 | verified |
| F-119 | Event automations 与 **Who can ask** 是两套：一旦开启如「当有人在 #eng 发帖」的规则，它对任何你与 bot 共同所在场所里的人生效，即使只有你能问 bot；收窄规则可让 bot 限定监听范围，部分事件可限定到特定的人；不需要的规则应暂停 | page_fact | orca-docs-security | Who can ask | verified |
| F-120 | 在 bot 已参与的 thread 里，不能问它的人的消息会作为上下文保留给 bot；他们不能启动或引导它的工作，但 bot 会读 | page_fact | orca-docs-security | Who can ask | verified |
| F-121 | 密钥：Google 和 Composio 的登录存在 bot 的电脑上，用操作系统的 keychain 加密；没有 keychain 的地方以未加密文件保存，权限 `0600` | page_fact | orca-docs-security | Secrets | verified |
| F-122 | bot 被告知永不把 secret 存进它的记忆 | page_fact | orca-docs-security | Secrets | verified |
| F-123 | 可审查项：bot 的每个 chat（含自动化和事件启动的）都留在它的历史里；每个自动化有运行历史；每个 webhook 有收到的调用列表 | page_fact | orca-docs-security | What you can review | verified |
| F-124 | 收回权限的入口：Keep only me（移除 Who can ask 里的人，不影响 event automations 和 webhooks，那两项要单独暂停）；对该 bot 关闭 Google；让新对话从 Ask for approval 开始；从 Connectors 移除连接器或忘记某个 Slack workspace 的 token；暂停自动化或在 Settings → Bots 关闭 bots；轮换 webhook key 或删除泄露的 webhook | page_fact | orca-docs-security | Take access back | verified |
| F-125 | changelog 2026-12-07（v1.4.294）原文："Fork and rewind chats with any agent, and choose to rewind workspace files along with the conversation"；同版新增多仓库项目：一个含多个仓库的文件夹作为一个 project，每个仓库一个 worktree，共享 Source Control 视图，合并的 PR 与 CI 徽标 | page_fact | orca-changelog | 2026-12-07 条目 | verified |
| F-126 | changelog 2026-11-28（v1.4.283）原文："Find agent replies, agents waiting on you, and Bot items needing input together in the experimental Activity inbox under Activity Center"；该收件箱显示未读 agent 回复、等待你的 agent、需要你输入的 bot items，最新在前 | page_fact | orca-changelog | 2026-11-28 条目 | verified |
| F-127 | changelog 2026-12-04（v1.4.288）原文："Find all your Bots' Needs you items in the experimental Activity inbox, keep read items, and sync read and clear actions across paired devices. Turn it on in Settings → Experimental → Activity Center" | page_fact | orca-changelog | 2026-12-04 条目 | verified |
| F-128 | 核验时点最新版本为 v1.4.300（2026-12-09），含浏览器一步导入与 Workspace Cleanup 预览 | page_fact | orca-changelog | 2026-12-09 条目 | verified |
| F-129 | changelog 2026-12-08（v1.4.297）原文："Keep chats moving when usage limits hit: automatic account switching can continue chats after a reset" | page_fact | orca-changelog | 2026-12-08 条目 | verified |
| F-130 | 升级命令 `brew upgrade --cask stablyai/orca/orca`；RC 版为 `brew install --cask stablyai/orca/orca@rc`，与稳定版 cask 冲突需先卸载稳定版 | page_fact | github-repo | README Install | verified |
| F-131 | AUR 源码构建包名为 `stably-orca-git`（`yay -S stably-orca-bin` 为稳定二进制包）；移动端 iOS 在 App Store（id6766130217），Android 在 Google Play（`dev.orca.app`） | page_fact | github-repo | README Install / Mobile | verified |

## 四、changelog 时点补充（F-132~F-137）

> 本节为 V 阶段对抗审查后追加。changelog 显示文档站的部分描述存在**时点滞后**，与最新版本行为不一致，须双口径呈现。

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-132 | changelog v1.4.274（2026-11-24）原文："Do more from your phone — manage Google, GitHub, and Linear accounts, find agents and groups by name, **post to groups across computers**, and handle agent requests across paired computers in Needs you" | page_fact | orca-changelog | 2026-11-24 条目 | **flagged**（与 bots quickstart「含远程成员的群手机不能 post」冲突，见 V-21） |
| F-133 | changelog v1.4.269（2026-11-21）原文："Run Orca Bots on Kiro, Kimi Code, Auggie, **Gemini CLI**, Kilo Code, MiMo Code, Droid, and Goose" | page_fact | orca-changelog | 2026-11-21 条目 | verified（补强 F-007 的 Gemini CLI 口径） |
| F-134 | changelog v1.4.279（2026-11-27）原文："Connect **ClickUp, Airtable, Todoist, Zapier, Granola, and Intercom** without a Composio account, and choose which Google accounts each agent can use" | page_fact | orca-changelog | 2026-11-27 条目 | verified（说明连接器范围大于 connectors 文档所列） |
| F-135 | changelog v1.4.271（2026-11-22）原文："a group can include Bots from different computers"；同版已知问题："a Bot may stop partway through work after a restart or an error such as a usage limit" | page_fact | orca-changelog | 2026-11-22 条目 | verified |
| F-136 | changelog v1.4.283（2026-11-28）原文："Work with files from your phone — search, edit, upload, and share workspace files, and add, clone, or create projects on a paired computer. You can also update Orca, agent command-line tools, and reachable servers from Edit computer on supported hosts" | page_fact | orca-changelog | 2026-11-28 条目 | verified（补全 F-030 的手机端能力清单） |
| F-137 | changelog v1.4.265（2026-11-19）原文："bots can share on your behalf, and Slack threads show what a bot is working on. **Connecting a bot also has clearer access warnings**" | page_fact | orca-changelog | 2026-11-19 条目 | verified |

## 计数核对

| 项 | 数量 |
|----|------|
| 文章断言 | 49（F-001~F-049） |
| 官方核验补充 | 50（F-050~F-099） |
| 官方安全与权限模型 | 32（F-100~F-131） |
| changelog 时点补充 | 6（F-132~F-137） |
| **合计** | **137** |

`flagged` 条目 6 条：F-022、F-030、F-033、F-036、F-044、F-132，逐条处置见 [verification.md](verification.md)。
