---
id: "hundred-x-prompt-concepts-index"
type: Reference
title: "100 倍提示词 概念解析"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/hundred-x-prompt/concepts/index.toml"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
category: "ai"
tags: ["100倍提示词", "提示词工程", "模型路由", "独立验证", "OKF", "索引"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "概念文档索引（7 篇）"
---

# 概念解析

## 文档列表

| 文档 | 主题 |
|------|------|
| [00-what-is-it.md](00-what-is-it.md) | 现象与定义、四种用法、必须先立住的两个限定、三件套（目标 / 分工 / 并行） |
| [01-target-level.md](01-target-level.md) | 「目标量级改变思考层级」的三步推理、排行榜案例、三个收益层次、非对称赌注 |
| [02-prompt-anatomy.md](02-prompt-anatomy.md) | 模板四句逐句拆解、目标替换表、三种写坏方式、与原始推文的对应 |
| [03-model-portfolio.md](03-model-portfolio.md) | 探索/验证/实现三角分工、三模型官方口径对照、`/swarm` 的官方动因与作者动因差异、成本数字 |
| [04-verification-protocol.md](04-verification-protocol.md) | 为什么幻觉可处理而「提不出方向」无解、三条硬规则、六项验证清单、自我纠错实例 |
| [05-boundaries-and-antipatterns.md](05-boundaries-and-antipatterns.md) | 适用与不适用边界、八条反模式、三个必须保留的怀疑、与相邻方法的分界 |
| [06-beyond-code.md](06-beyond-code.md) | 迁移可行性矩阵、「先许愿后估值」两段式、四类抬层提问、三类不能迁移的场景 |

## 建议阅读顺序

1. **只有十分钟**：读 00 的「三件套」+ 02 的「逐句拆解表」——这两张表就够用。
2. **要真用这条模板**：02 → 04，先把不变量和验证清单定下来，再发提示。
3. **要给团队定流程**：03 → 05，先定角色分工与并行条件，再划不适用场景。
4. **想搬到代码之外**：06 的可行性矩阵先看，确认验证成本是否真的低于错误执行的代价。

```{toctree}
:hidden:
:maxdepth: 2

00-what-is-it
01-target-level
02-prompt-anatomy
03-model-portfolio
04-verification-protocol
05-boundaries-and-antipatterns
06-beyond-code
```
