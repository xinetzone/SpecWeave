---
id: "agent-ambition-bottleneck-references-index"
type: Reference
title: "Agent 野心瓶颈 信源与核验（索引）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/agent-ambition-bottleneck/references/index.toml"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
category: "ai"
tags: ["野心瓶颈", "信源", "核验", "OKF", "索引"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "参考文档索引（5 篇）：信源登记、128 条编号事实、25 项 P0 核验与三处勘误、三层知识地图与 5 条洞察、四视角对抗审查。"
---

# 信源与核验

## 文档列表

| 文档 | 说明 |
|---|---|
| [source-manifest.md](source-manifest.md) | 21 个信源登记（S01～S21）、公开性声明、访问方式、`not-collected` 失败清单 |
| [facts.md](facts.md) | F-001～F-128 事实清单：页面事实 / 作者主张 / 译文缺陷三类标注 |
| [verification.md](verification.md) | 25 项 P0 核验（✅16 / ⚠️8 / ❌1）+ 三处必改的勘误 + 两处结构性缺口 |
| [knowledge-map.md](knowledge-map.md) | 三层知识地图（事实/机制/迁移）+ 8 条机制假设 + 5 条四元组洞察 + 可复现性两问判定 |
| [adversarial-review.md](adversarial-review.md) | 四视角 12 条攻击（采纳 6 / 降级 4 / 驳回 2）与逐条落点 |

## 读法建议

先读 [verification.md](verification.md) 的「核验结论」：**史实骨架全部成立，需要降级使用的只有三处**（作者对垃圾成本的估计、Kohavi 数字的二手性、译文提示词缺第 2 条）。再读 [facts.md](facts.md) 补齐逐条依据；需要引用具体判据时看 [knowledge-map.md](knowledge-map.md) 的机制层可信级别标注。

```{toctree}
:hidden:
:maxdepth: 2

source-manifest
facts
verification
knowledge-map
adversarial-review
```
