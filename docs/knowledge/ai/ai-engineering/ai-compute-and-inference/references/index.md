---
id: "ai-compute-and-inference-references-index"
type: Reference
title: "AI 算力栈与推理工程教程 信源与核验"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/references/index.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
---

# AI 算力栈与推理工程教程 信源与核验

| 文档 | 说明 |
|---|---|
| [source-manifest.md](source-manifest.md) | 采集入口、账号与所有权信号、24 条可读来源登记、3 条失败清单、7 个独立核验源、停步规则 |
| [facts.md](facts.md) | F-001~F-139 事实清单（`page_fact` 72 + `author_claim` 67；公众号 119 + 独立源 20），含计数对账表 |
| [verification.md](verification.md) | 24 项 P0 核验（✅12 / ⚠️6 / ❌2 / ◻️4）、核验结论、7 项官方补充事实、不可核验边界 |
| [knowledge-map.md](knowledge-map.md) | 三层知识地图、M-1~M-5 机制假设、T-1~T-10 可迁移实践、I-1~I-5 四元组洞察、跨领域迁移示例 |

## 使用约定

- **`registered` 状态的事实不可当结论引用**：它只是「文章这么说了」。
- **`single-source/flagged` 引用时必须带限定语**：本包有 4 条（F-034、F-046、F-126、F-127）。
- **❌ 判定的两条（V-12、V-13）在正文中一律按核验后口径表述**：第八代 TPU 为四款、状态「即将推出」。

```{toctree}
:hidden:
:maxdepth: 2

source-manifest
facts
verification
knowledge-map
```
