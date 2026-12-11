---
id: "ai-compute-and-inference-examples-index"
type: Reference
title: "AI 算力栈与推理工程教程 可复现示例"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/examples/index.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
---

# AI 算力栈与推理工程教程 可复现示例

两篇示例均通过 `wechat-public-okf` 的**可复现性二问**：

1. 有定义的输入、过程与可观测输出？
2. 独立执行者能重复并验证结果？

| 文档 | 说明 | 输出形态 |
|---|---|---|
| [01-cost-latency-review.md](01-cost-latency-review.md) | 长文档问答系统的成本与延迟体检：0~9 共十步，含失败信号归因表 | 三个关键数：缓存命中率、超 272K 请求占比、TTFT P95 |
| [02-agent-guardrails.md](02-agent-guardrails.md) | 给 Agent 装三道闸、HITL 卡点、记忆四字段与上下文治理 | 10 项可勾选验收清单 |

## 边界声明

- 两篇都是**流程与判据**，不含本包产生的实测数据；所有指标须由执行者用自己的账单与日志计算。
- 未提供代码实现，因为实现取决于你的工具调用框架；示例只规定「检查点必须可指认」这一验收标准。

```{toctree}
:hidden:
:maxdepth: 2

01-cost-latency-review
02-agent-guardrails
```
