---
type: Reference
id: "action-first-wiki-references-readme"
title: "references 目录：信源、事实、核验、地图与审查"
category: "business"
date: "2026-12-15"
summary: "5 份支撑材料的分工：谁证明「文章写了什么」、谁证明「引语与数字站不站得住」、谁负责「为什么」、谁负责「攻击与修正」。"
---

# references · 支撑材料

> 返回[包首页](../index.md)

## 五份材料的分工（不可混用）

| 文档 | 回答什么 | 关键约束 |
|---|---|---|
| [source-manifest.md](source-manifest.md) | 信源从哪来、可不可信、哪些拿不到 | 11 个信源；零 P0；`single-source` 不许升级成 P0 |
| [facts.md](facts.md) | 信源**写了什么** | `page_fact` / `author_claim` / `external_fact` 三组分账（20 / 14 / 12），零因果词 |
| [verification.md](verification.md) | 写得**对不对** | 4 段引语逐项裁定（零段可逐字命中一手）、6 组数字标 `single-source/unverified`、6 个冲突项并列保留 |
| [knowledge-map.md](knowledge-map.md) | **为什么**（机制层） | 每条洞察都标「假设」与 L1 强度，并写升级 L2 的条件 |
| [adversarial-review.md](adversarial-review.md) | 结论被**攻击**后还剩什么 | 11 条攻击、采纳 8、部分 2、驳回 1、逐条回归 |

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

**引用规则**：正文说「文章称/主张」时引 `F-` 编号；说「我们的解释是」时引洞察编号（I-1～I-4）并保留「假设」；说「这条结论撑得住」时引 adversarial-review 的裁定编号（A-01～A-11）。
