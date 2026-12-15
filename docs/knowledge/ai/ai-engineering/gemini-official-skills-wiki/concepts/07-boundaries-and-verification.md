---
id: "gemini-official-skills-wiki-07-boundaries-and-verification"
type: Concept
title: "07 边界与核验：四层口径、版本漂移与「哪些话不能照抄」"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/07-boundaries-and-verification.toml"
status: "draft"
stale_after: "2027-03-15"
generated: "2026-12-15"
source: "https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ | https://github.com/google-gemini/demolab | https://github.com/google-gemini/gemini-skills | https://github.com/GoogleChrome/modern-web-guidance"
sources:
    - id: wechat-article
    - id: github-demolab
    - id: github-gemini-skills
    - id: github-modern-web-guidance
category: "ai"
tags: ["Gemini Skills", "核验", "边界", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
summary: "把「官方 README／SKILL.md 原文／宿主运行时行为／作者实测」四层口径分开；汇总 17 项声明核验（通过 10／有条件 4／单源 3）、版本漂移、适用边界、许可与未核验项。"
---

# 07 边界与核验

> **一句话**：这篇文章最该学的是四个 Skill，最该防的是**层级滑移**——把宿主工具说明、作者实测、"官方点名"当成可照抄的 Skill 规范。读任何二手教程，先把下面四层口径分开。

## 1. 四层口径（引用前先问：这是哪一层？）

| 层 | 例子 | 能否当规范 | 证据强度 |
|---|---|---|---|
| ① 官方 README | 67%/75%、>90%、87%/96%、229 任务评测表、280/210 特性数 | 可引用，**必须带日期与版本**（数字会随发布变） | A · 厂商自评 |
| ② SKILL.md 原文 | 5 节前端规范、5 条调研规则、`store=False` 副作用、禁用模型清单 | **规范级结论只认这一层** | A · 一手文本 |
| ③ 宿主运行时行为 | Antigravity 内置生图工具 "Nano Banana 2…"、宿主是否并发跑 Sub-agent | 需在对应宿主实测 | 未核验 |
| ④ 作者实测 | 8 vs 14 分钟、20 万 vs 28 万 Token、61 vs 46 条链接、8 张配图、38 项规则 | 只作体验参考，不作数据 | B · 单源 |

**典型滑移**：
- 「自动调用 Nano Banana 2 生图」——在第 ③ 层（宿主工具说明），不在第 ② 层；三个仓库检索不到该句（F-057）。
- 「常驻 SKILL.md 只有 205 Token」——README 标称的是 Skill Pack 描述层（第 ① 层）；同名 SKILL.md 本体 8,956 字节（F-052）。
- 「强制整页视觉验收」——原文是 "When browser or screenshot tools are available"（第 ② 层的条件句，F-045）。
- 「准确率 96%」——README 同时写 87%（Gemini 3 Flash），文章只取最高值（F-046）。

## 2. 17 项声明核验摘要

| 结论 | 数量 | 条目 |
|---|---|---|
| **通过** | 10 | 仓库归属、Star 时点读数、67%/75%、>90%、21 行 5 规则、229 任务三组、Node/遥测/旧市场版本、过期声明与禁用清单、`store=False`、Antigravity 内置 |
| **有条件通过** | 4 | 96%（漏 87%）、280/210（现 284/212）、205 tokens（指描述层）、「强制视觉验收」（原文是条件句） |
| **单源** | 3 | Nano Banana 2 引文与调用、作者四组实测数字、停掉卡住 Sub-agent |

逐条证据见 [P0 核验报告](../references/verification.md)。

## 3. 版本漂移（引用必须带日期）

| 面 | 文章时点（2026-12-08） | 采集时点（2026-12-15） |
|---|---|---|
| modern-web-guidance 特性 / 用例 | 280 / 210（v1.0.4） | 284 / 212（v1.0.5） |
| 评测表 | Dec 6：55%→98%、54%→93%；Nov 20：49%→85% | 新增 Dec 9：57%→97%、55%→92% |
| demolab 收录 Skill | 文章讲 2 个 | 3 个（新增 `nano-banana-parallax`） |
| 三仓 Star | 5113 / 29593 / 5148（文章自述） | 7796 / 30697 / 5338 |

## 4. 边界声明

1. **评测只覆盖官方列出的组合**：Gemini 4 系列 + `antigravity_cli` / `claude_code (opus-5-5)` / `codex_cli (gpt-6.1-sol)`。文章说「也可用于 Qoder / Pi Agent」——可安装，但效果、并发 Sub-agent 支持均**未核验**。
2. **不是受支持产品**：demolab 与 gemini-skills 的 README 均写 "not an officially supported Google product"；「官方点名」是媒体措辞，仓库定位是团队开源（Apache-2.0）。
3. **不含计费**：四份材料都没给 Skill 本身的计价；成本只能在宿主账单与模型侧核算。
4. **不含实测复现**：本包未安装、未运行四个 Skill；所有"效果"均来自官方评测或作者自述。

## 5. 未核验与重跑触发

- 未核验：Antigravity 生图工具说明原文；512K vs 1M 上下文文档矛盾；跨宿主效果；12-08 当日精确 Star；官方博客正文。
- 重跑触发：① 任一仓发布新版本或 README 数字变化；② 模型大版本升级（模型/SDK 清单变）；③ 超过 `stale_after`（2027-03-15）；④ 官方博客补全评测口径。
