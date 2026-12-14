---
type: Reference
id: "enterprise-ai-efficiency-references-readme"
title: "references 目录：信源、事实、核验、地图与审查"
category: "business"
date: "2026-12-14"
summary: "5 份支撑材料的分工：谁证明「页面写了什么」、谁证明「写得对不对」、谁负责「为什么」、谁负责「攻击与修正」。"
---

# references · 支撑材料

> 返回[包首页](../index.md)

## 五份材料的分工（不可混用）

| 文档 | 回答什么 | 关键约束 |
|---|---|---|
| [source-manifest.md](source-manifest.md) | 信源从哪来、可不可信、哪些拿不到 | 单信源；`single-source` 不许升级成 P0 |
| [facts.md](facts.md) | 页面**写了什么** | `page_fact` 与 `author_claim` 严格分账，零因果词 |
| [verification.md](verification.md) | 写得**对不对** | 4 处冲突项并列保留，5 项单信源标注，零项 P0 |
| [knowledge-map.md](knowledge-map.md) | **为什么**这样设计（机制层） | 每条洞察都标「假设」，单源推导 |
| [adversarial-review.md](adversarial-review.md) | 结论被**攻击**后还剩什么 | 11 条攻击、采纳 8、部分 2、驳回 1、逐条回归 |

## 一条主线

```text
source-manifest（能拿到什么）
        ↓
     facts（页面说了什么）
        ↓
  verification（哪些能信、哪些冲突）
        ↓
  knowledge-map（机制解释，全部标假设）
        ↓
adversarial-review（被打过之后的版本）
```

**引用规则**：正文里说「页面主张……」时引 `F-` 编号；说「我们的解释是……」时引 knowledge-map 的洞察编号（I-1～I-4）并保留「假设」二字；说「这条结论撑得住」时引 adversarial-review 的裁定编号（A-01～A-11）。
