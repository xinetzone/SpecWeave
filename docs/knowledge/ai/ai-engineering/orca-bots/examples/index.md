---
id: "orca-bots-examples-index"
type: Reference
title: "Orca Bots 示例"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/examples/index.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
---

# Orca Bots 示例

> 可复现性二问：① 有确定的输入、过程与可观测输出；② 独立执行者能复现并验证。两问皆 yes，故建本目录。
> **但本包未真机安装运行 Orca**（见 [verification.md](../references/verification.md) 未覆盖边界），示例仅登记步骤与判据，不含实测截图或运行日志。

## 文档列表

| 文档 | 说明 |
|------|------|
| [01-first-readonly-bot.md](01-first-readonly-bot.md) | 从零建一个只读巡检 Bot：前置条件、7 步流程、验收清单、不要在这一步做的事、常见失败信号 |
| [02-team-bot-security-review.md](02-team-bot-security-review.md) | 开放给团队前的七关安全审查：权限、授权、触发、数据、注入、凭据、运行，附放行判据与事后收回 |

```{toctree}
:hidden:
:maxdepth: 2

01-first-readonly-bot
02-team-bot-security-review
```
