---
id: "orca-bots-06-run-anywhere-and-mobile"
type: Tutorial
title: "运行环境与手机端：本机、SSH、远程服务器、云 VM，以及电脑必须醒着"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/06-run-anywhere-and-mobile.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: github-repo
    - id: orca-docs
    - id: orca-docs-bots
---

# 运行环境与手机端：本机、SSH、远程服务器、云 VM，以及电脑必须醒着

## 四种跑法

README 的 Run Anywhere 原文[F-032](../references/facts.md)："Pair a Remote Orca Server, work on any SSH host, or give a worktree its own cloud VM. Your agents keep running when your laptop sleeps."

| 跑法 | 说明 | 适合 |
|------|------|------|
| **本机** | 默认方式，跑在你桌面上 | 工作时段助手 |
| **SSH 主机** | 在任意 SSH 主机上工作 | 已有开发服务器 |
| **Remote Orca Server** | 配对的远程 Orca 服务器 | 需要 7×24 可达 |
| **单 worktree 云 VM** | 给某个 worktree 分配独立云 VM | 需要隔离算力或环境 |

文档站的「What Orca is not」里对应一条：**Not a hosted VPS product**——远程算力用的是**你自己控制的机器和云账号**[F-060](../references/facts.md)。

## 电脑必须醒着：最容易误判的硬前提

quickstart 专门用一个提示块写这件事[F-076](../references/facts.md)："A bot works while the computer it lives on is awake and online. The **Keep computer awake** setting in Orca prevents idle sleep while agents work; on a Mac, closing the lid still sleeps it."

| 事实 | 影响 |
|------|------|
| bot 只在所住电脑**醒着且在线**时工作 | 睡着 = bot 停摆 |
| **Keep computer awake** 防**空闲**睡眠 | 开着能防空闲休眠 |
| Mac 上**合盖仍然会睡** | 最常见的踩坑点 |
| 请求最多等**一天** | 不会丢，但会延迟 |

### 与文章的冲突

文章写「笔记本合盖了，Agent 在别的机器上照样跑」[F-033](../references/facts.md)。核验结论（V-11）：

- **成立**：bot 跑在**别的机器**上（SSH / Remote Orca Server / 云 VM），本机合盖不影响它；
- **不成立**：bot 跑在**你这台笔记本**上，合盖即停，Mac 尤其明确。

准确说法是：**「跑在别的机器上的 bot 不受你合盖影响」**。要 7×24 派活，就把 bot 放在已配对且常醒的服务器上[F-076](../references/facts.md)；本机 bot 只当工作时段助手，并打开 Keep computer awake。

## 手机端

README 的 Mobile App 原文[F-029](../references/facts.md)："Pair with your desktop app to monitor and steer your agents from your phone."

商店入口[F-131](../references/facts.md)：iOS 在 App Store（id `6766130217`），Android 在 Google Play（包名 `dev.orca.app`）。

**能做什么**[F-029](../references/facts.md)：桌面端配对后，哪个 bot 在 **Needs you** 里等你，手机上一个列表全看到；点一下选个答案或批准，它就接着干。

**不能做什么**：文章称「手机上 Bot 的群、worker、PR 全都能翻」[F-030](../references/facts.md)——「能翻」成立，「全都能操作」不成立（V-10）。明确[F-073](../references/facts.md)："Phones and paired windows can read the group, but cannot post to a group with remote members."

- **含远程成员的群，手机和配对窗口只能读，不能 post**；
- post 里的图片不会传给远程成员；
- 停止 room 不会停止远程成员的工作。

> ⚠️ **时点冲突（V-21）**：文档站说「不能 post」，但 changelog v1.4.274（2026-11-24）写手机已可「post to groups across computers」[F-132](../references/facts.md)。两者矛盾，说明**文档站可能滞后于 v1.4.274**。
>
> 实际使用前请以当前版本行为为准：先在测试群里从手机发一条，看能不能 post 出去。

### 手机端能力清单（changelog 口径）

文档站讲得简略，changelog 更全：

| 能力 | 版本 |
|------|------|
| 处理工作区文件：搜索、编辑、上传、分享 | v1.4.283[F-136](../references/facts.md) |
| 给配对电脑添加、克隆、创建项目 | v1.4.283[F-136](../references/facts.md) |
| 更新配对电脑上的 Orca、agent CLI 与可达服务器 | v1.4.283[F-136](../references/facts.md) |
| 管理 Google、GitHub、Linear 账号 | v1.4.274[F-132](../references/facts.md) |
| 处理跨配对电脑的 Needs you 请求 | v1.4.274[F-132](../references/facts.md) |
| 编辑自动化、连接服务、管理 agent 记忆与技能 | v1.4.271[F-135](../references/facts.md) |

这些功能**需要匹配的移动端构建版本**[F-136](../references/facts.md)。另[F-073](../references/facts.md)：把配对电脑上的 bot 加进群之前，**若 Orca 要求更新那台电脑，先更新**。

## Activity 收件箱：实验性功能

文章称 Activity 收件箱汇总所有 Bot 的 Needs you，手机电脑同步[F-036](../references/facts.md)。核验后要加两个限定（V-12）：**实验性功能**（changelog 原文 "the **experimental** Activity inbox"[F-126](../references/facts.md)）、**默认不开**（开启路径 **Settings → Experimental → Activity Center**[F-127](../references/facts.md)）。

收件箱内容[F-126](../references/facts.md)：未读 agent 回复、正在等你的 agent、需你输入的 bot items，最新在前；后续版本加了保留已读项与跨设备同步[F-127](../references/facts.md)。

## 编排与审查

**编排**[F-031](../references/facts.md)：README 原文 "Hand a big task to one agent. It splits the work, starts worker agents in their own workspaces, and brings their results back to you."——给 coordinator agent 一个大任务，它自己拆活、给每个 worker 开独立工作区、收回结果汇报，你不用自己当调度员。与 [01 Bot 与 worker](01-bots-and-workers.md) 是同一套机制，只是粒度不同。

**审 diff**[F-034](../references/facts.md)：README 原文 "Review diffs, leave notes on exact changed lines, and send focused feedback back to an agent."——在改动的**具体某一行**留 note 直接发回 agent。

**fork 与 rewind**[F-035](../references/facts.md)：changelog v1.4.294 原文 "Fork and rewind chats with any agent, and choose to rewind workspace files along with the conversation."[F-125](../references/facts.md) **注意后半句**——可选择把 workspace 文件**连同对话一起** rewind，回退文件会丢掉之后的改动。

**多仓库**[F-037](../references/facts.md)：同版新增，把含多个仓库的文件夹作为一个 project，**每仓库一个 worktree**，共享 Source Control 视图与合并的 PR / CI 徽标[F-125](../references/facts.md)。

## 本页结论

> 跑法有四种，但**「电脑必须醒着」是所有跑法的前提**——bot 不会因你合盖而转移到别处，它就停在那里。想 7×24 派活，唯一可靠的做法是放在一台常醒的机器上。手机端能读能批，但含远程成员的群只能读；Activity 收件箱是实验性功能，默认关闭。

## 下一步

- [07 安全模型](07-security-permissions.md)：默认权限、Who can ask、数据去向
- [09 安装与选型](09-install-and-fit.md)：装不装、怎么装
