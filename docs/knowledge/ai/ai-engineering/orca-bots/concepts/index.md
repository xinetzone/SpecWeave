---
id: "orca-bots-concepts-index"
type: Reference
title: "Orca Bots 教程概念解析"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/index.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
---

# Orca Bots 教程概念解析

## 文档列表

| 文档 | 主题 |
|------|------|
| [00-orca-overview.md](00-orca-overview.md) | 产品定位、「不是什么」三条、仓库体量、支持的 Agent、两层能力 |
| [01-bots-and-workers.md](01-bots-and-workers.md) | Bot 形态、worker 与 worktree 隔离、Needs you、Reassign、Bot group、Step in、导入 |
| [02-connectors.md](02-connectors.md) | 连接器做三件事、五连接器身份与路径表、登录前置、请求如何到达本机 |
| [03-connector-setup.md](03-connector-setup.md) | Slack / GitHub / Linear / Google / Webhook / Composio / MCP 的配置要点与凭据边界 |
| [04-triggers-and-schedules.md](04-triggers-and-schedules.md) | 调度语法（hourly/daily/weekdays/weekly/cron/RRULE）、事件触发、三套独立触发面 |
| [05-autonomy-and-memory.md](05-autonomy-and-memory.md) | Look around、Memory upkeep、SOUL.md 与 MEMORY.md、自主行为权限对照 |
| [06-run-anywhere-and-mobile.md](06-run-anywhere-and-mobile.md) | 四种跑法、电脑必须醒着、手机端能力与限制、Activity 收件箱、fork/rewind |
| [07-security-permissions.md](07-security-permissions.md) | 默认 Full access、Who can ask、三套授权入口、数据去向 |
| [08-security-enforcement.md](08-security-enforcement.md) | 强制六条 vs 告知五条、提示注入、密钥、收回权限、上线前检查清单 |
| [09-install-and-fit.md](09-install-and-fit.md) | 安装命令、三问速判、四类不建议用、成本口径、8 条可迁移实践、未来视角 |

```{toctree}
:hidden:
:maxdepth: 2

00-orca-overview
01-bots-and-workers
02-connectors
03-connector-setup
04-triggers-and-schedules
05-autonomy-and-memory
06-run-anywhere-and-mobile
07-security-permissions
08-security-enforcement
09-install-and-fit
```
