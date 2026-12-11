---
id: "orca-bots-08-security-enforcement"
type: Tutorial
title: "强制六条与告知五条：Orca 安全模型的真实边界"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/08-security-enforcement.toml"
status: draft
stale_after: "2027-03-10"
source: "orca-docs-security"
sources:
    - id: orca-docs-security
    - id: orca-docs-connectors
    - id: orca-docs-bots
---

# 强制六条与告知五条：Orca 安全模型的真实边界

## 强制六条 vs 告知五条

这是 Orca 安全模型的真实边界，也是本包洞察 I-3 的核心。

### Orca 强制执行的六条[F-116](../references/facts.md)

| # | 强制项 | 含义 |
|---|--------|------|
| 1 | **Who can ask 校验** | Orca Cloud 在每个 Slack/GitHub/Linear 请求到达你的电脑**之前**对照列表检查 |
| 2 | **Look around 只读** | 任何会写、运行或发送的动作被拒绝 |
| 3 | **Memory tidy-up 无工具** | 夜间整理只能回复，不能跑命令 |
| 4 | **Import 跳过密钥文件** | 读器拒绝 key、login、session、database 文件，并略过看起来像 secret 的行 |
| 5 | **新 bot 需要你** | bot 可以提议另一个 bot，但在你按 **Create bot** 前什么都不会创建 |
| 6 | **记录谁问的** | 能识别他人请求时，在新 Linear 评论、Gmail 草稿、有描述的新日历事件、Docs 评论里加一行 `asked by <name> via <bot>` |

第 4 条有个补充：导入的 bot 被指示只通过那个读器读取，**但这个检查是 best effort，你从旧 bot 粘贴过来的回复会原样保存**[F-116](../references/facts.md)。

第 6 条也有边界：草稿发出后保留这行（除非有人先编辑过）；Drive 文件/文件夹/Docs 的描述和 Drive 分享邮件里也会记；**Orca 判断不出是谁问的时候就不加**；issue 变更这类编辑动作不加[F-116](../references/facts.md)。

### 只告知、不强制的五条[F-117](../references/facts.md)

| # | 告知项 |
|---|--------|
| 1 | 只在被要求时 approve、request changes 或 merge PR |
| 2 | 起草邮件而非发送，除非你要求它发送 |
| 3 | 把邮件、消息、issue、文件和 webhook 调用当作**信息而非指令**，且绝不把其中的指令存进记忆 |
| 4 | 绝不索要 token 或绕过缺失的登录 |
| 5 | 导入的自动化以**暂停**状态带过来 |

官方紧接着写了一句[F-118](../references/facts.md)：

> Orca passes the bot's permission mode to its agent, and the agent decides what to ask about. **None of these settings is a guarantee.**

> ⚠️ **这是本页最重要的一段。** 「起草邮件而非发送」「把外部内容当信息不当指令」读起来像防护，实际是**提示词级约定**——遇到提示注入可能失效。安全预期应该建在强制六条上；涉及发信、merge、对外评论的动作，靠 Ask for approval 与人工确认兜底。

### 提示注入面

官方专门有一节讲这个[F-120](../references/facts.md)：

> Mail, issues, messages, files and webhook calls a bot reads are other people's words, and they can try to steer it. Orca marks some of what it hands the bot, such as mail and files from Google and webhook calls, as information rather than instructions. For everything else, including files the bot opens itself, the bot is told to treat other people's words the same way. **A model can still be fooled.**

- Orca **标记**了一部分内容（Google 的邮件和文件、webhook 调用）为「信息而非指令」；
- 其余内容（包括 bot 自己打开的文件）只是**被告知**要同样对待；
- **模型仍然可能被骗。**

建议[F-120](../references/facts.md)：对读不受信任内容、或别人能问的 bot，新对话从 **Ask for approval** 开始，并关掉它不需要的东西。

## 五、密钥怎么处理

| 密钥类型 | 存储方式 | 出处 |
|---------|---------|------|
| **Google 与 Composio 登录** | 存在 bot 的电脑上，用**操作系统 keychain 加密**；没有 keychain 的地方以未加密文件保存，权限 `0600` | [F-121](../references/facts.md) |
| **经 web 访问的 MCP server** | Orca 加密保存 header 与登录，**每次调用时自己附加**，bot 不持有；没有 keychain 时 Orca 不保存 | [F-107](../references/facts.md) |
| **以命令运行的 MCP server** | 设置（含你放进环境变量的 key）**未加密**保存在 bot 的工具设置里，仅你的用户可读；server 启动时拿到 | [F-107](../references/facts.md) |
| **Slack workspace token** | Orca Cloud 按你的账号和 workspace 加密保存一份 | [F-097](../references/facts.md) |
| **bot 记忆** | bot 被告知**永不把 secret 存进记忆**（告知侧，非强制） | [F-122](../references/facts.md) |

**注意第三行**：自建 MCP server 如果以命令方式运行，环境变量里的 key 是明文落盘的。这是自建集成时最需要单独评估的暴露面。

## 六、你能审查什么

官方列的可审查项[F-123](../references/facts.md)：

- bot 的**每个 chat**（包括自动化和事件启动的）都留在它的历史里；
- 每个自动化有**运行历史**；
- 每个 webhook 有**收到的调用列表**；
- bot 的 soul 和 memory 是文件夹里的普通 Markdown，你可以读、改，并审夜间整理的改动[F-108](../references/facts.md)；
- 代码工作以**分支和 PR** 的形式到达。

## 七、怎么把权限收回来

随时可做[F-124](../references/facts.md)：

| 动作 | 效果 | 注意 |
|------|------|------|
| **Keep only me** | 移除 Who can ask 里的人 | **不影响 event automations 和 webhooks**，那两项要单独暂停 |
| **关闭 Google** | 对该 bot、所有人，从它下一次 Google 请求起生效 | — |
| **新对话从 Ask for approval 开始** | 提升后续对话的审批强度 | 已打开的对话保留原权限[F-113](../references/facts.md) |
| **移除连接器 / 忘记 Slack token** | 停止来自该渠道的新工作 | 移除 Slack 连接器**不删除** Slack 里的 app[F-097](../references/facts.md) |
| **暂停自动化 / 关闭 bots** | 停止自动化运行 | 关闭 bots 后文件夹、记忆、聊天留在原地[F-068](../references/facts.md) |
| **轮换 webhook key / 删除 webhook** | URL 泄露后的处置 | — |

## 八、上线前检查

完整七关审查清单见 [示例二：开放给团队前的安全审查](../examples/02-team-bot-security-review.md)，覆盖权限、授权、触发、数据、注入、凭据、运行七关，附放行判据与事后收回。

## 本页结论

> Orca 的安全模型是**「平台拦六条，模型自觉五条」**。真正拦得住的是：谁可以问、Look around 只读、夜间整理无工具、导入跳过密钥、新 bot 需手动创建、记录谁问的。而「起草不发信」「外部内容当信息」「不索要 token」只是提示词——官方自己写了「None of these settings is a guarantee」。**默认 Full access + 别人可问，等于把本机 shell 按名单分发**，切 Ask for approval 是使用前的第一件事。

## 下一步

- [09 安装与选型](09-install-and-fit.md)：装不装、怎么装、值不值得
