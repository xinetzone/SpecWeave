---
id: "orca-bots-01-bots-and-workers"
type: Tutorial
title: "Bot 与 worker：谁接活、谁干活、谁拍板"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/01-bots-and-workers.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: orca-docs-bots
---

# Bot 与 worker：谁接活、谁干活、谁拍板

## Bot 是什么

官方一句话：

> Each bot has a name, a purpose, a memory and automations, and lives in a folder on one computer.[F-063](../references/facts.md)

拆开看四个属性[F-012](../references/facts.md)：

| 属性 | 说明 |
|------|------|
| **名字与头像** | 决定它在 Slack、Linear 里长什么样、怎么被 @ |
| **职责描述（purpose）** | 一句话说明它干什么；创建时可选，也可以在第一次对话里告诉它[F-066](../references/facts.md) |
| **记忆** | `SOUL.md` 与 `MEMORY.md` 两个 Markdown 文件，你能读能改[F-028](../references/facts.md) |
| **自动化规则** | 定时或事件触发的任务，可在面板里随时暂停[F-026](../references/facts.md) |

**「住在一台电脑的一个文件夹里」是理解一切的起点**：bot 的 soul、memory、abilities 都是那个文件夹里的普通文件，chat history 存在那台电脑上 Orca 自己的存储里[F-108](../references/facts.md)。它不是云端账号，是一个本机目录。

## 创建路径

quickstart 的步骤[F-066](../references/facts.md)：

1. 侧边栏 **Bots** 区点 **+**（New bot or group）→ **New bot** → **Start from scratch**；
2. 给它名字和头像；
3. 在「Who it is and what it does」框里用一句话描述职责（可选）；
4. 检查它跑在哪台电脑、哪个 agent 上，需要换就点 **Change**——**bot 会一直留在你选的那台电脑上**；
5. 点 **Create**。在你点之前，什么都不会被创建。

想省事可以走 **Browse templates**，官方提供 24 个模板[F-066](../references/facts.md)。模板自带 purpose，部分带 abilities 和 schedules，但**模板的 schedules 默认是关的**[F-067](../references/facts.md)。

看不到 Bots 区？Bots 默认开启；侧边栏没有就打开 Settings → Bots → Enable bots[F-068](../references/facts.md)。关掉它会隐藏 bots 并停止新消息与自动化运行，但**文件夹、记忆和聊天都留在原地**[F-068](../references/facts.md)。

## worker：真正动代码的那一层

Bot 自己不直接改你的仓库。> For code changes, the bot hands the work to a worker: a Claude Code or Codex session in its own new workspace (a git worktree), so its changes stay out of your checkout. Workers show up under the bot in the sidebar, and their pull requests come back to the bot.[F-069](../references/facts.md)

三句话讲清分工[F-014][F-015](../references/facts.md)：

- **Bot** = 接活、跟进、汇报；
- **worker** = 一个独立的 Claude Code 或 Codex 会话，开在**新的 git worktree** 里；
- **PR** = worker 跑完，PR 回到 bot 手里，bot 再来找你。

安全文档把这条写成了硬边界：

> When a bot hands off code work, the worker runs in a new git worktree under the bot, not in your checkout. Its changes reach your repository as a branch and pull request you can review.[F-116](../references/facts.md)

**worktree 是这套设计里唯一的并发支点**（本包洞察 M-2）：没有它就没有「多个 agent 同时改同一仓库而不打架」。

## Needs you：人在环上的显式状态

Bot 需要你时会明说，请求停在 bot 的 **Home** 的 **Needs you** 下，直到你回答[F-070](../references/facts.md)。文章举的例子是「这个修复是直接全量发布还是先挂在 flag 后面」——它把问题挂起来等你，不会自作主张[F-016](../references/facts.md)。

官方把等待分成了两种状态[F-070](../references/facts.md)：

| 状态 | 含义 | 你该做什么 |
|------|------|-----------|
| **Needs you** | 需要你决策、登录或批准 | 立刻处理，选它建议的回复之一，或用自己的话回答 |
| **Waiting** | 在等别的东西（CI、review、deploy） | 不用管，它带原因显示 |

这个区分是本包推荐迁移的实践之一（Transfer T-2）：把「等人」和「等系统」分成两个状态，人才能按优先级处理。

## Reassign：把活转走

打开一个 item，用 **Assignee** 可以指派给自己或**同一台主机上**的另一个 bot[F-071](../references/facts.md)：

- item 保留它的链接、评论和状态；
- 指派给 bot 会唤醒它接手；
- 指派给自己**不会**唤醒 bot。

## Bot group：跨机器协作

一个 bot group 可以包含本机和配对电脑上的 bot，但有硬约束[F-072](../references/facts.md)：

- 至少一个 bot 必须住在主持群组的那台电脑上；
- 成员名字必须互不相同；
- 在群里 mention 远程 bot，问题会发到它自己的电脑上，答案出现在你的帖子下。

限制也要知道[F-073](../references/facts.md)：

- 手机和配对窗口**可以读**群组，但**含远程成员的群不能 post**；
- post 里的图片不会传给远程成员；
- 停止 room 不会停止远程成员的工作。

文章说「手机上 Bot 的群、worker、PR 全都能翻」[F-030](../references/facts.md)——「能翻」成立，但「全都能操作」不成立，核验已加限定（V-10）。

## Step in：随时接手

Bot 的工作都留在 Orca 里，你可以在任何时刻接过来[F-078](../references/facts.md)：

| 接手什么 | 怎么接 |
|---------|--------|
| **worker 的 workspace** | 在侧边栏点 bot 下的 worker，得到它的 worktree——带 editor、terminal、browser，停在 worker 离开的地方 |
| **来自 Slack/GitHub/Linear 的对话** | 它在 bot 下有自己的 chat。Slack 里找 thread 里的 **Open this thread in Orca** 链接；Linear 里打开 issue 上的 bot agent session 选 **Open in Orca** |
| **它的 PR** | 当普通 PR 审就行——它们来自 worker 的分支，不是你的 checkout |

文章把这个点讲成「出了事你随时能打开它的工作区接手」[F-046](../references/facts.md)，核验成立。

## 导入已有 bot

已有 bot 可迁移：**+** → **New bot** → **Import from another app…**[F-088](../references/facts.md)

- 新 bot 读旧 bot、给你看一份计划、然后自己配置；
- **import 跳过 key 和 login 文件**，每个服务都要在 Orca 里重新连接。

该行为是平台强制的：import 读器拒绝 key、login、session、database 文件并略过疑似 secret 的行[F-116](../references/facts.md)。但这是 best effort——**从旧 bot 粘贴的回复会原样保存**[F-116](../references/facts.md)，别带凭据。

## 三条容易踩的边界

| 边界 | 后果 |
|------|------|
| bot 绑在一台电脑上 | 换机器要重新配；那台机器睡着 bot 就停[F-063](../references/facts.md)[F-076](../references/facts.md) |
| worker 用你的 agent 登录 | 用量计入你的订阅[F-064](../references/facts.md) |
| 默认 Full access | agent 跑命令改文件前不会停下来问[F-112](../references/facts.md)，见 [07 安全模型](07-security-permissions.md) |

## 本页结论

> Bot 负责接活与汇报，worker 负责在独立 worktree 里动代码，PR 回到 bot 手里等你审。**worktree 提供并发隔离，Needs you 提供人在环上**——这两件事是 Orca 工作台层的骨架。而默认 Full access 是这套骨架上最需要你手动拧紧的一颗螺丝。

## 下一步

- [02 连接器与触发](02-connectors.md)：别人从哪儿派活，时间和事件怎么触发
- [05 安全模型](07-security-permissions.md)：Who can ask、默认权限、数据去向
