---
id: "orca-bots-knowledge-map"
type: Reference
title: "Orca Bots 知识地图（Knowledge Map）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/references/knowledge-map.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: orca-docs-bots
    - id: orca-docs-connectors
    - id: orca-docs-security
---

# Orca Bots 知识地图（Knowledge Map）

> 采集协议：wechat-public-okf 的 I 阶段。三层结构：Fact（事实）/ Mechanism（机制与执行者洞察）/ Transfer（可迁移的中立实践）。执行者洞察与事实、作者观点严格分层；基于单源的机制洞察标注 hypothesis。

## 三层结构

### 1. Fact 层（事实映射）

- **产品定位**：Stably AI 开源的桌面 IDE，跑用户自己的 CLI Agent，每个任务一个 git worktree（F-006~F-009、F-059~F-061）。
- **仓库体量**：169,583 star、10,893 fork、MIT、TypeScript、2026-03-17 创建（F-050~F-054）。
- **Bot 形态**：名字、purpose、memory、automations，住在一台电脑的一个文件夹里；跑用户自己的 Claude Code/Codex（F-012~F-013、F-062~F-064）。
- **worker 隔离**：代码活交给 worker，worker 在自己的新 git worktree 里，改动不进用户 checkout，PR 回到 bot（F-014~F-015、F-069）。
- **人在环上**：需要决策时停在 Needs you，等 CI/review/deploy 的显示 Waiting（F-016、F-070）。
- **派活入口**：Slack（@bot-name 或私信，每 bot 一个 Slack app）、Linear（`@Orca <handle>` 或 `bot:<handle>` 标签）、GitHub（issue/PR mention）、webhook、schedule（F-017~F-020、F-079~F-081、F-095）。
- **自动行为**：Look around（工作日 8–20 点每 4 小时，只读）、Memory upkeep（凌晨 3 点后，SOUL.md/MEMORY.md，可 Undo）（F-027~F-028、F-085~F-087）。
- **运行环境**：本机、SSH 主机、配对 Remote Orca Server、单 worktree 云 VM；电脑须醒着（F-032、F-076~F-077）。
- **安全模型**：默认 Full access、四档权限、Who can ask、event automations 独立、强制六条与告知五条、密钥边界（F-111~F-124）。
- **安装**：brew 全名 cask、Releases、AUR 双包、移动端双平台（F-040~F-043、F-130~F-131）。

### 2. Mechanism 层（机制洞察 · hypothesis）

以下为执行者基于本次核验归纳的工作机制假设，非文章原文，须标注 hypothesis：

- **M-1（hypothesis）**：Orca 的核心设计是**把「谁来跑」和「在哪跑」解耦**——它自己不做模型、不做执行，只做调度面。证据：F-007（模型层不做）、F-057（任何终端 agent 都能跑）、F-060（明确 Not a model / Not a git replacement / Not a hosted VPS）。反常识：这类工具常被误当「AI 编程平台」，实际它是**已有订阅的编排器**，价值不在模型能力而在并发隔离与人在环上的调度。
- **M-2（hypothesis）**：**worktree 是隔离的唯一支点**，Bot、worker、PR、审 diff、fork/rewind 全部挂在它上面。证据：F-014、F-069（worker 在自己的 worktree）、F-078（PR 来自 worker 分支而非你的 checkout）、F-125（多仓库 = 每仓库一个 worktree）。反常识：多数人把 worktree 当「省磁盘的分支技巧」，在这里它是**并发安全的边界条件**——没有 worktree 就没有「多个 agent 同时改同一仓库」。
- **M-3（hypothesis）**：**Orca 把「自动化」分成两档：平台强制的与模型自觉的**，这个分界是它安全模型的真实边界。证据：F-116（强制六条：Who can ask 校验、Look around 只读、tidy-up 无工具、import 拒密钥文件、新 bot 需手动创建、记录谁问的）对比 F-117（告知五条：起草不发信、只在被要求时 merge、外部内容当信息不当指令、不索要 token、导入自动化默认暂停）+ F-118（"None of these settings is a guarantee"）。反常识：产品文档里「安全」章节读起来像保证，实际只有前六条是硬约束，后五条是提示词级约定——**提示注入的防线在告知侧，不在强制侧**。
- **M-4（hypothesis）**：**默认 Full access 是这套设计里最锋利的取舍**。证据：F-112（默认 Full access，新 bot 从此起步）、F-113（官方建议对别人能问的 bot 切 Ask for approval）、F-114（无审批模式的 agent 始终 Full access）。反常识：为了让 bot「别老来烦你」而默认全放行，与「让别人能问它」组合起来，等于把本机 shell 的完全控制权按 Who can ask 名单分发——**开箱默认态与多人协作场景直接冲突**。
- **M-5（hypothesis）**：**「链路留在自己手里」这句话在 Orca 上只对了一半**。证据：F-090（Slack/GitHub/Linear/webhooks 经 Orca Cloud）、F-096（电脑主动外连，不需开端口）、F-110（Cloud 保留最近 thread 消息、未送达请求、webhook body 最多 7 天）、F-094（Google 直连不经 Cloud）。反常识：出站连接 + 免开端口是**部署利好**，但同一机制意味着请求内容必然过 Cloud 中转；「本机执行」与「本机闭环」是两件事。

### 3. Transfer 层（可迁移的中立实践 · 尊重边界与同意）

与具体产品解耦的可复用实践：

- **T-1 并发先隔离，再谈调度**：多 agent 并行的前提是每个任务有独立工作区（worktree / 容器 / 分支），否则并发只会互相踩。
- **T-2 把「等人」做成显式状态**：把「需要你决策」和「等外部系统」分成两个状态（Needs you vs Waiting），并给每项带原因，人才能按优先级处理。
- **T-3 强制与告知分栏写**：任何带 agent 的系统，安全文档都应明确区分「平台拦得住的」与「只靠模型自觉的」，并在后者旁注明不保证。
- **T-4 默认权限按最坏情况设**：可被他人触发的自动化，默认应是需审批，而不是全放行后靠文档提醒。
- **T-5 触发面与授权面分开审计**：能问它的人（授权面）和能触发它的事件（触发面）是两套，单独收窄授权面不会收窄触发面。
- **T-6 无人值守动作必须无工具**：定期自跑的整理/巡检动作应限制为只读或无工具，巡检不该有写权限。
- **T-7 记忆落成可读可改的纯文本**：把 agent 记忆存成 Markdown（可 diff、可审、可 Undo），比黑箱向量库更可治理。
- **T-8 凭据按「谁持有」分层**：能由宿主代持的凭据不要交给 agent；只能交给 agent 的要明确加密状态与降级行为。

## 四元组洞察（I 阶段核心产出 · 供 concepts 采纳）

### 洞察 I-1：Orca 是编排器，不是模型平台

- **陈述**：Orca 的价值在于并发隔离与人在环上的调度，不在模型能力；它要求你已有 CLI Agent 订阅。
- **证据**：F-007、F-057、F-059、F-060、F-064（bot 的工作计入你选的 agent 订阅）。
- **反常识**：容易被读成「又一个 AI 编程平台」，实际它明确 Not a model、Not a git replacement、Not a hosted VPS——**没有订阅就没有 Orca**。
- **行动**：先确认本机已装并登录至少一个 CLI Agent，再评估 Orca；把评估重点放在「并发与审查体验」，不要期待它提升单 agent 的编码质量。

### 洞察 I-2：默认 Full access 与多人可问是一对危险组合

- **陈述**：新 bot 默认跑在 Full access，而 Who can ask 一旦加人，对方就用你的 access、你的电脑；官方给的解法是手动切到 Ask for approval。
- **证据**：F-112、F-113、F-083、F-115（bot 请求批准时，问它的那个人可以批准）。
- **反常识**：多数人以为「加人进来」只是共享一个助手，实际共享的是本机 shell 权限，且默认不需要审批。
- **行动**：任何准备加进 Who can ask 的 bot，先在设置里切 Ask for approval；无审批模式的 agent 不要用于他人可问的 bot（F-114）。

### 洞察 I-3：强制六条是防线，告知五条是提示词

- **陈述**：Orca 的安全文档里只有六条是平台硬约束（Who can ask 校验、Look around 只读、tidy-up 无工具、import 拒密钥文件、新 bot 需手动创建、记录谁问的），另外五条只是给模型的指令，官方明示不保证。
- **证据**：F-116、F-117、F-118。
- **反常识**：「起草邮件而非发送」「把外部内容当信息不当指令」读起来像防护，实际是提示词级约定，遇到提示注入可能失效。
- **行动**：把安全预期建在六条硬约束上；涉及发信、merge、对外评论的动作，靠 Ask for approval 与人工确认兜底，不靠 bot 自觉。

### 洞察 I-4：本机执行不等于本机闭环

- **陈述**：执行与凭据在本机，但 Slack/GitHub/Linear/webhook 的请求经 Orca Cloud 中转，Cloud 会保留部分文本最多 7 天；只有 Google 是本机直连。
- **证据**：F-090、F-094、F-096、F-110、F-109（bot 读到的内容还会发给 agent 的模型提供商）。
- **反常识**：「活跑在你自己的机器上」常被理解为数据不出本机，实际请求内容过 Cloud，且读取内容会出境到模型提供商。
- **行动**：接入 Google 邮件/文档或外部 issue 前，先按「内容会到 Cloud 与模型提供商」评估合规；需要严格本地闭环的场景不要接这些连接器。

### 洞察 I-5：电脑醒着是硬前提，不是体验细节

- **陈述**：bot 只在它所住电脑醒着且在线时工作；Mac 合盖仍会睡；请求最多排队一天；保持可达需跑在已配对的常醒服务器上。
- **证据**：F-076、F-077、F-032。
- **反常识**：文章把它讲成「笔记本合盖了 Agent 照样跑」，那只在 bot 跑在别的机器上时成立；跑在本机的 bot 合盖即停。
- **行动**：需要 7×24 派活的 bot，配一台常醒的机器或 Remote Orca Server；本机 bot 只当工作时段助手，并打开 Keep computer awake。

> **可复现性二问**（决定是否建 examples/）：① 有无确定的输入、过程和可观测输出？——创建 bot、设 schedule、接 connector 均有确定步骤与可观测结果；② 独立执行者能否复现并验证？——能，官方 quickstart 给出完整路径。**两问皆 yes → 可建 examples/**。但本包制作中未真机安装（见 [verification.md](verification.md) 未覆盖边界），examples 仅登记步骤与判据，不伪造实测截图或运行日志。

## mechanism 与 author_claim 的边界

- 本图 Mechanism 层（M-1~M-5）与四元组洞察（I-1~I-5）为执行者归纳，**不是文章原文**，引用时须标为「本包洞察」。
- 文章的 author_claim 为 F-002、F-005、F-044、F-045、F-046、F-047、F-048；其中 F-044 已被核验判为口径冲突（见 V-13），正文一律不作为事实引用。
- 官方文档中的 `page_fact` 与执行者 hypothesis 不得混写：前者可加 F 编号直接引用，后者必须带 hypothesis 标记。
