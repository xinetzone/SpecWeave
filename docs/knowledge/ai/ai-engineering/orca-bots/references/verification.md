---
id: "orca-bots-verification"
type: Reference
title: "Orca Bots P0 核验（Verification）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/references/verification.toml"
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

# Orca Bots P0 核验（Verification）

> 采集协议：wechat-public-okf 的 P0 核验。对日期、数量、官方声明、权限默认值等「可被证伪」的声明逐一核验，给出独立权威依据；无法独立核验者标 `single-source` 或 `single-source/flagged`。绝不把作者观点升级为事实。
>
> **核验项**：23 项（V-01~V-23）。V-21~V-23 为 V 阶段对抗审查后追加的时点冲突核验。

## 核验方法

- **主信源**：公众号文章《Orca 再次封神！》（`wechat-article`，采集日 2026-12-10）。
- **交叉信源**：GitHub REST API（`github-api`，仓库元数据）、GitHub README（`github-repo`）、官方文档站四个页面（`orca-docs` / `orca-docs-bots` / `orca-docs-connectors` / `orca-docs-security`）、官方 Changelog（`orca-changelog`）。
- **声明类型**：`page_fact`（可核验页面事实）/ `author_claim`（作者或发布者观点）。
- **判定符号**：✅ 通过 / ⚠️ 部分通过或需降权 / ❌ 证伪。

## 一、硬性 P0 核验表

| # | 声明（关联 F） | 声明类型 | 核验结果 | 独立依据 | 判断 |
|---|---------------|---------|---------|---------|------|
| V-01 | Star 已涨到 16 万+（F-003） | page_fact | API 返回 `stargazers_count = 169583` | github-api 仓库元数据 | ✅ 通过（16.9 万，文章「16 万+」成立） |
| V-02 | 安装命令 `brew install --cask stablyai/orca/orca`（F-041） | page_fact | 与 README 逐字一致，含「裸 orca 是无关 Plotly cask」警告 | github-repo README Install | ✅ 通过 |
| V-03 | AUR 包名 `stably-orca-bin`（F-042） | page_fact | 与 README 一致；另有源码包 `stably-orca-git`（F-131） | github-repo README | ✅ 通过 |
| V-04 | 调度语法支持 hourly/daily/weekly/cron/RRULE（F-025） | page_fact | 官方原文 "Schedules can be hourly, daily, weekdays, weekly, cron or RRULE."（F-074） | orca-docs-bots | ✅ 通过（文章漏了 `weekdays` 一档） |
| V-05 | Look around 默认工作日 8:00–20:00 每 4 小时、只读（F-027） | page_fact | 官方原文逐项吻合（8 AM–8 PM、every 4 hours、weekdays、read-only）（F-085） | orca-docs-bots | ✅ 通过 |
| V-06 | Memory upkeep 凌晨 3 点后整理、SOUL.md/MEMORY.md、可 Undo（F-028） | page_fact | 官方原文逐项吻合（after 3 AM、SOUL.md 与 MEMORY.md、Undo）（F-087） | orca-docs-bots / github-repo | ✅ 通过 |
| V-07 | 开源地址与 MIT 许可证（F-049/F-052） | page_fact | 仓库存在，API `license.spdx_id = MIT` | github-api | ✅ 通过 |
| V-08 | 发版几乎天天有（F-039） | page_fact | v1.4.283（11-28）至 v1.4.300（12-09）共 18 个版本 / 12 天 | orca-changelog | ✅ 通过 |
| V-09 | Notion、Sentry、Vercel、Datadog 通过 MCP 或 Composio 挂（F-022） | page_fact | 官方只点名 **Outlook、Notion、HubSpot** 走 Composio；Sentry、Vercel、Datadog **未在任一核验页面出现** | orca-docs-connectors「Other apps and tools」 | ⚠️ 部分通过：Notion 成立；Sentry/Vercel/Datadog 属 `single-source/flagged`，正文须标为文章单方说法 |
| V-10 | 手机上 Bot 的群、worker、PR 全都能翻（F-030） | page_fact | 官方明确限定：含远程成员的群，手机与配对窗口**只能读不能 post**，图片不传给远程成员（F-073） | orca-docs-bots「Work together in a group」 | ⚠️ 需加限定：「能翻」成立，「全都能操作」不成立 |
| V-11 | 笔记本合盖了，Agent 在别的机器上照样跑（F-033） | page_fact | 官方明确：bot 只在它所住电脑醒着且在线时工作；Mac 合盖仍会睡；需跑在已配对且常醒的服务器上（F-076） | orca-docs-bots「The computer has to be on」 | ⚠️ 需加限定：只在「跑在别的机器上」时成立，跑在本机合盖即停 |
| V-12 | Activity 收件箱汇总所有 Bot 的 Needs you，手机电脑同步（F-036） | page_fact | 官方 changelog 标注为 **experimental**，且需在 Settings → Experimental → Activity Center 手动开启（F-126/F-127） | orca-changelog 11-28 与 12-04 条目 | ⚠️ 需加限定：实验性功能、默认关闭 |
| V-13 | 「整个链路都留在你自己手里」（F-044） | author_claim | **与官方架构不符**：Slack、GitHub、Linear、webhooks 全部经 **Orca Cloud** 中转；Orca Cloud 会保留部分文本（最近 thread 消息、未送达请求、webhook body 最多 7 天）（F-090/F-096/F-110） | orca-docs-connectors / orca-docs-security | ❌ 口径冲突：仅「执行与凭据留在本机」成立，「整个链路」不成立 |
| V-14 | fork 与 rewind 支持所有 Agent 对话（F-035） | page_fact | changelog v1.4.294（12-07）原文 "Fork and rewind chats with any agent, and choose to rewind workspace files along with the conversation" | orca-changelog | ✅ 通过 |
| V-15 | 多仓库 source control 视图（F-037） | page_fact | changelog v1.4.294 同版新增（多仓库 project、每仓库一 worktree、共享 Source Control、合并 PR 与 CI 徽标）（F-125） | orca-changelog | ✅ 通过 |
| V-16 | Claude 用量重置按钮（F-037） | page_fact | changelog v1.4.297（12-08）原文 "automatic account switching can continue chats after a reset"（F-129） | orca-changelog | ✅ 通过（表述为「用量触顶后自动切换账号续跑」更准确） |
| V-17 | Gemini CLI 可挂（F-007） | page_fact | 文档站首段明确列出 Gemini CLI（F-059）；但 README agent 清单未列该项 | orca-docs | ✅ 通过（文档站口径） |
| V-18 | 中文界面翻译更全、Windows/Linux 冷启动变快（F-038） | page_fact | 本次核验未逐条比对 changelog 中的本地化与启动性能条目 | 未覆盖 | ⚠️ `single-source`，正文不作为事实引用 |
| V-19 | Electron 应用、安装包与内存占用不小（F-047） | author_claim | 官方未在核验页面给出体积或内存数据 | 无 | ⚠️ `single-source`，标为发布者观察 |
| V-20 | Slack 需一次性 App Configuration Token（F-048） | author_claim | 官方确认：Refresh Token 以 `xoxe-` 开头，Orca Cloud 加密保存，workspace 可能还需 admin 批准（F-082/F-097） | orca-docs-connectors | ✅ 通过 |
| V-21 | 手机上含远程成员的群不能 post（F-073） | page_fact | **文档站与 changelog 时点冲突**：bots quickstart 称手机「cannot post to a group with remote members」；但 changelog v1.4.274（2026-11-24）称手机可「post to groups across computers」（F-132） | orca-docs-bots vs orca-changelog | ⚠️ 双口径：文档站可能滞后于 v1.4.274，正文按「文档站口径 + changelog 已放开」呈现 |
| V-22 | Gemini CLI 可挂（F-007） | page_fact | changelog v1.4.269（2026-11-21）明确 "Run Orca Bots on ... Gemini CLI"（F-133）；文档站首段亦列出（F-059） | orca-changelog / orca-docs | ✅ 通过（双源确认） |
| V-23 | Sentry / Vercel / Datadog 无官方连接器（F-022） | page_fact | connectors 文档未列；但 changelog v1.4.279（2026-11-27）显示**无需 Composio 即可连 ClickUp、Airtable、Todoist、Zapier、Granola、Intercom**（F-134），说明连接器范围大于文档所列 | orca-docs-connectors vs orca-changelog | ⚠️ 修正：不能断言「未在文档出现即不存在」，正文改为「文档未列、连接器范围持续扩张，引用前须查当前 changelog」 |

## 二、文章未覆盖的官方关键事实（本包增量）

以下事实**文章完全未提**，但对判断「能不能用、怎么用」是决定性的，已全部登记入 facts.md：

| # | 官方事实 | 关联 F | 为什么重要 |
|---|---------|--------|-----------|
| G-01 | **默认权限是 Full access**，新 bot 从 Full access 起步 | F-112 | 别人能问的 bot 若不改设置，agent 跑命令改文件前不会停下来问 |
| G-02 | 官方建议对「别人能问」或「读外部内容」的 bot 切到 **Ask for approval** | F-113 | 这是官方给出的最低防护动作 |
| G-03 | **Who can ask** 默认只有本人；加进来的人用的是**你的 access、你的电脑** | F-083 | 授权语义等同「把键盘交给对方」 |
| G-04 | Event automations 与 Who can ask 是**两套**：规则一开，对共同场所内任何人生效 | F-119 | 收窄 Who can ask 并不能收窄事件触发 |
| G-05 | Slack/GitHub/Linear/webhooks 经 Orca Cloud；Google 直连不经 Cloud | F-090 | 决定数据边界，也是 V-13 判否的依据 |
| G-06 | 电脑主动外连 Orca Cloud，**不需要开入站端口** | F-096 | 部署侧利好，但请求会在 Cloud 排队最多一天 |
| G-07 | Orca 强制：Look around 只读、memory tidy-up 无工具、新 bot 必须你点 Create | F-116 | 这三条是平台硬约束，不依赖模型自觉 |
| G-08 | Orca 只告知不强制：起草而非发信、只在被要求时 merge、把外部内容当信息不当指令 | F-117 | 官方明示 "None of these settings is a guarantee"（F-118） |
| G-09 | bot 读到的内容会发给该 agent 的模型提供商 | F-109 | 接 Google 邮件/文档即意味着内容出境到模型侧 |
| G-10 | 密钥：Google/Composio 走系统 keychain 加密；无 keychain 时 `0600` 明文文件 | F-121 | 无 keychain 环境要自行评估 |
| G-11 | 命令方式运行的 MCP server，其设置里的 key **未加密** | F-107 | 自建 MCP server 时的凭据暴露面 |
| G-12 | GitHub 组织启用 IP allow list 需加两个固定 IP | F-098 | 企业网络环境的落地前提 |
| G-13 | 24 个 bot 模板，模板的 schedules 默认关闭 | F-066/F-067 | 上手路径比文章描述的更短 |
| G-14 | 可从其他 bot app 导入（跳过 key/login 文件） | F-088 | 迁移路径 |
| G-15 | Bot group 可跨本机与配对电脑，但至少一个 bot 必须在主持群组的电脑上 | F-072 | 群组拓扑约束 |

## 三、核验结论

- **硬性 P0 全部通过**：star 数、安装命令、AUR 包名、调度语法、Look around 与 Memory upkeep 的时点参数、开源地址与许可证、发版频率，共 8 项 ✅。
- **6 项需加限定或降权**：F-022（连接器覆盖范围，V-23 已修正口径）、F-030（手机群组，V-21 双口径）、F-033（合盖即停）、F-036（Activity 为实验性且默认关闭）、F-038（单源未核）、F-132（文档站与 changelog 冲突）。
- **1 项口径冲突（判否）**：F-044「整个链路都留在你自己手里」与官方 Orca Cloud 中转架构不符。正文一律按官方口径表述，并把「执行在本机、凭据在本机」与「请求经 Cloud 中转」分开写。
- **文档站存在时点滞后**：V-21（手机群组 post）与 V-23（连接器范围）两处，changelog 的新版行为已超出文档站描述。**引用前须同时查文档站与当前 changelog**，不能只看其一。
- **文章最大缺口是安全模型**：默认 Full access、Who can ask 语义、event automations 独立、模型提供商数据流向、密钥加密边界、强制与告知的分界，文章一项未提。本包 concepts/05 单列一篇。
- 作者观点（F-002/F-005/F-044/F-045/F-046/F-047/F-048）一律在正文显式标注为发布者观点，不作为事实引用。

## 四、未覆盖边界

- **未真机安装运行 Orca**：以上为信源层核验，非实测。安装命令与界面描述经官方文档逐字比对，但未验证实际行为。
- 未对 changelog 全部版本逐条比对，仅核验与文章声明相关的条目及 V 阶段发现的三处时点冲突。
- 未抓取 iOS/Android 商店页核验移动端功能清单；手机端能力以 changelog 条目为据（F-132/F-136）。
- 未核验 Sentry、Vercel、Datadog 是否有官方连接器——**本次核验只能确认 connectors 文档未列**，而 V-23 已证明连接器范围大于文档所列，故不构成「不存在」的判据。
- 未评估 Orca Cloud 的合规资质、数据驻留区域与 subprocesser 清单。
- 未核验 v1.4.271 记录的已知问题（重启或用量上限后 bot 可能中途停止）是否已修复。
