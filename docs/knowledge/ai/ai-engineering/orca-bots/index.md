---
okf_version: "0.2"
id: "orca-bots-bundle"
type: bundle
title: "Orca Bots——跑你自己 Agent 的编排器教程"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/index.toml"
description: 开源 Orca（Stably AI）Bots 教程（公众号「AI开源无界」推文核验转化）——Bot 与 worker 分工、五连接器身份与路径、Look around 与 Memory upkeep、默认 Full access 与三套授权面、强制六条与告知五条分界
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

# Orca Bots——跑你自己 Agent 的编排器教程

> **类型**：开源工具教程（公众号推荐博文，经官方文档站与 GitHub API 交叉核验转化）
> **信源**：微信公众号「AI开源无界」推文《Orca 再次封神！》+ 官方文档站 orca.dev + GitHub 仓库 `stablyai/orca`（核验日 2026-12-10）
> **采集协议**：wechat-public-okf（公开文章 → OKF），事实清单见 [facts.md](references/facts.md)
> **方法论编排**：seven-concepts-cmd 场景 4（知识沉淀）R → I → E → V → C
> **P0 核验**：23 项声明 ✅ 15 / ⚠️ 7 / ❌ 1（❌ 为「整个链路都留在你自己手里」与官方 Orca Cloud 中转架构冲突，见 [verification.md](references/verification.md)）

## 本文概要

Orca 是 Stably AI 开源的**桌面 IDE**，把你本机已装好的 CLI 编程 Agent（Claude Code、Codex、Grok、Gemini CLI 等）并排跑在互相隔离的 git worktree 里 [F-006](references/facts.md) [F-059](references/facts.md)。它自己不做模型、不做 git 替代、不是托管 VPS 产品 [F-060](references/facts.md)。核验时点 169,583 star、10,893 fork、MIT 许可、TypeScript、2026-03-17 创建 [F-050](references/facts.md)~[F-054](references/facts.md)。

这半年最大的变化是 **Bots**：有名字、职责、记忆（`SOUL.md` / `MEMORY.md`）和自动化规则的 bot，住在你某台电脑的一个文件夹里，从 Slack、Linear、GitHub、定时或事件接活，把代码活拆给 worker（独立 git worktree 里的 Claude Code/Codex 会话），PR 交回来等你审 [F-012](references/facts.md)~[F-020](references/facts.md) [F-069](references/facts.md)。

> ⚠️ **三处必读限定（先读）**
>
> 1. **「整个链路都留在你自己手里」不成立**——Slack、GitHub、Linear、webhooks 全部经 **Orca Cloud** 中转，Cloud 保留部分文本最多 7 天；只有 Google 是本机直连 [F-090](references/facts.md) [F-110](references/facts.md)。见 V-13。
> 2. **默认权限是 Full access**——新 bot 从 Full access 起步，agent 跑命令改文件前不会停下来问；别人能问的 bot 需手动切 Ask for approval [F-112](references/facts.md) [F-113](references/facts.md)。
> 3. **电脑必须醒着**——bot 只在所住电脑醒着且在线时工作，Mac 合盖仍会睡，请求最多排队一天 [F-076](references/facts.md) [F-077](references/facts.md)。

## 文档结构

### concepts/ — 概念解析

| 文档 | 主题 |
|------|------|
| [00-orca-overview.md](concepts/00-orca-overview.md) | 产品定位、「不是什么」三条、仓库体量、支持的 Agent、两层能力 |
| [01-bots-and-workers.md](concepts/01-bots-and-workers.md) | Bot 形态、worker 与 worktree 隔离、Needs you、Reassign、Bot group、Step in、导入 |
| [02-connectors.md](concepts/02-connectors.md) | 连接器做三件事、五连接器身份与路径表、登录前置、请求如何到达本机 |
| [03-connector-setup.md](concepts/03-connector-setup.md) | Slack / GitHub / Linear / Google / Webhook / Composio / MCP 的配置与凭据边界 |
| [04-triggers-and-schedules.md](concepts/04-triggers-and-schedules.md) | 调度语法、事件触发、三套独立触发面 |
| [05-autonomy-and-memory.md](concepts/05-autonomy-and-memory.md) | Look around、Memory upkeep、SOUL.md 与 MEMORY.md、自主行为权限对照 |
| [06-run-anywhere-and-mobile.md](concepts/06-run-anywhere-and-mobile.md) | 四种跑法、电脑必须醒着、手机端能力与限制、Activity 收件箱、fork/rewind |
| [07-security-permissions.md](concepts/07-security-permissions.md) | 默认 Full access、Who can ask、三套授权入口、数据去向 |
| [08-security-enforcement.md](concepts/08-security-enforcement.md) | 强制六条与告知五条、提示注入、密钥、收回权限、上线前检查清单 |
| [09-install-and-fit.md](concepts/09-install-and-fit.md) | 安装命令、三问速判、四类不建议用、成本口径、8 条可迁移实践、未来视角 |

### references/ — 信源登记与核验

| 文档 | 说明 |
|------|------|
| [source-manifest.md](references/source-manifest.md) | 采集协议、8 个来源登记、所有权与公信信号、采集边界与停步规则 |
| [facts.md](references/facts.md) | F-001~F-137 事实清单（文章断言 49 + 官方核验补充 50 + 安全模型 32 + changelog 时点补充 6） |
| [verification.md](references/verification.md) | 23 项 P0 核验、15 项文章未覆盖的官方事实、核验结论、未覆盖边界 |
| [knowledge-map.md](references/knowledge-map.md) | 三层知识地图 + 5 条四元组洞察 + 8 条可迁移实践 |

### examples/ — 可复现示例

| 文档 | 说明 |
|------|------|
| [01-first-readonly-bot.md](examples/01-first-readonly-bot.md) | 从零建一个只读巡检 Bot：前置条件、7 步流程、验收清单、常见失败信号 |
| [02-team-bot-security-review.md](examples/02-team-bot-security-review.md) | 开放给团队前的七关安全审查，附放行判据与事后收回 |

## 五条核心洞察

来自 [knowledge-map.md](references/knowledge-map.md) 的 I 阶段产出：

1. **Orca 是编排器，不是模型平台**——价值在并发隔离与人在环上的调度，没有订阅就没有 Orca。
2. **默认 Full access 与多人可问是危险组合**——官方解法是手动切 Ask for approval，不会自动帮你切。
3. **强制六条是防线，告知五条是提示词**——官方自己写了「None of these settings is a guarantee」。
4. **本机执行不等于本机闭环**——四个连接器经 Cloud 中转，读取内容还会到模型提供商。
5. **电脑醒着是硬前提**——跑在本机的 bot 合盖即停，7×24 需放常醒的配对服务器。

## 主题关联

- [dsh-context 教程](../dsh-context/index.md)：同为公众号「AI开源无界」推文转化，观测类插件教程；与本包同属 Agent 工具链知识。
- [Loop Engineering 知识库](../concepts/loop-engineering-knowledge-base.md)：Harness 外层执行机制——Orca 的 worktree 隔离与 Needs you 是 Loop 工程在桌面侧的落地形态。

## 已知边界

- **未真机实测**：本包为信源层核验，安装命令与界面描述经官方文档逐字比对，但未实际安装运行 Orca；examples 仅登记步骤与判据，不含实测截图。
- **版本强时效**：核验时点最新版 v1.4.300（2026-12-09），发布节奏接近每日；`stale_after`（2027-03-10）前须复核。
- **5 项需加限定或降权**：Composio 覆盖范围（Notion 成立，Sentry/Vercel/Datadog 未在核验页面出现）、手机群组只读、合盖即停、Activity 为实验性且默认关闭、中文界面与冷启动性能未核。
- **1 项口径冲突**：F-044「整个链路都留在你自己手里」判否，正文一律按官方口径表述。
- **文章最大缺口是安全模型**：默认权限、Who can ask 语义、event automations 独立性、模型提供商数据流向、密钥加密边界、强制与告知的分界，文章一项未提，已单列 [07-security-permissions.md](concepts/07-security-permissions.md) 与 [08-security-enforcement.md](concepts/08-security-enforcement.md)。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
references/index
examples/index
log
```
