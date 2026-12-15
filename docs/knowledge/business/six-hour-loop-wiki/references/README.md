---
type: Reference
id: "six-hour-loop-wiki-references-readme"
title: "references 目录：信源、事实、核验、地图与审查"
category: "business"
date: "2026-12-15"
summary: "5 份支撑材料的分工：谁证明「页面写了什么」、谁证明「引语站不站得住」、谁负责「为什么」、谁负责「攻击与修正」。"
---

# references · 支撑材料

> 返回[包首页](../index.md)

## 五份材料的分工（不可混用）

| 文档 | 回答什么 | 关键约束 |
|---|---|---|
| [source-manifest.md](source-manifest.md) | 信源从哪来、可不可信、哪些拿不到 | 5 个信源；零 P0；`single-source` 不许升级成统计 |
| [facts.md](facts.md) | 信源**写了什么** | `page_fact` / `author_claim` / `external_fact` 三组分账，零因果词 |
| [verification.md](verification.md) | 写得**对不对** | 9 项核验、4 处口径冲突；引语分三档 |
| [knowledge-map.md](knowledge-map.md) | **为什么**（机制层） | 5 条洞察全部标 `[单源假设]`；含可复现性两问判定 |
| [adversarial-review.md](adversarial-review.md) | 结论被**攻击**后还剩什么 | 11 条攻击：采纳 7、部分 3、驳回 1，逐条回归 |

## 一条主线

```text
source-manifest（能拿到什么）
        ↓
     facts（信源说了什么）
        ↓
  verification（哪些能信、哪些冲突）
        ↓
  knowledge-map（机制解释，全部标假设）
        ↓
adversarial-review（被打过之后的版本）
```

**引用规则**：正文说「页面称/主张」时引 `F-` 编号；说「我们的解释是」时引洞察编号（I-1～I-5）并保留「假设」；说「这条结论撑得住」时引 adversarial-review 的裁定编号（A-01～A-11）。
