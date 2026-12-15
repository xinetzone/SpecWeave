---
type: spec
title: 天地不仁：帛书《老子》第五章全面学习、洞察与配音解说视频
spec_mode: Specify
method: seven-concepts-cmd（场景4 知识沉淀，叠加 F 第一性原理与 V 对抗审查，链路 R→F→I→E→V→C，depth=standard）
session: sc-20261215-daodejing-chapter5
content_sensitivity: Public（公版古籍 + 公开网页）
created: 2026-12-15
status: "implemented"
---

# 天地不仁：帛书《老子》第五章全面学习、洞察与配音解说视频 — 需求规格

## 1. 问题陈述

用户以 `/七概念` 触发，要求：

> 全面学习+洞察帛书版道德经中的《天地不仁以万物为刍狗》，然后以视频的形式阐述并要有配音。

现有 `boshu-laozi-wiki` 草稿包覆盖帛书《老子》整体，但没有对第五章做逐字对勘，也没有视频产出；网络上对该句的通行解释大量混淆“不仁=残忍”“刍狗=低贱”，并把“圣人不仁”浪漫化或直接当作暴政许可。需要一个**可溯源、敢保留文本冷感、并带配音字幕的解说视频**。

## 2. 目标

1. 完成第五章的版本对勘（王弼本、帛书甲本、乙本、郭店楚简），产出 26 条编号事实。
2. 围绕“不仁 / 刍狗 / 圣人不仁 / 橐籥 / 多闻与多言 / 守中”形成 4 条四元组洞察与 1 个可迁移阅读模式。
3. 通过四视角对抗审查，至少采纳 2 条实质修正。
4. 产出 16:9、1920×1080、带中文配音与字幕的成片（约 5–6 分钟），并完成规格/响度/抽帧验收。
5. 所有公开产出落 `docs/knowledge/humanities/daodejing-chapter5/`，索引接入；临时制作物落 `.temp/experiments/20261215-daodejing-chapter5/`。

## 3. 非目标

- 不做竖版 60 秒切片、不做多语种配音、不做 BGM、不做 AI 生成影像。
- 不声称“帛书=最正确”；不把“郭店缺载”直接推成“晚出”。
- 不提供宗教劝导或政治制度方案；只做文本与思想史解读，并标明现代引申。

## 4. 验收标准

| AC | 标准 | 验证 |
|---|---|---|
| AC-1 | 四本文字对照可溯源，含“多闻/多言”“守于中/守中”等关键异文 | [事实台账 F-001～F-014](../../../../docs/knowledge/humanities/daodejing-chapter5/references/facts.md) |
| AC-2 | “不仁”“刍狗”“圣人不仁”“橐籥”“守中”逐项解释，且保留危险读法 | 5 篇 concepts + 视频 01–05 段 |
| AC-3 | 4 条四元组洞察 + 1 个模式，G2/G3 通过 | [05 · 当代洞察](../../../../docs/knowledge/humanities/daodejing-chapter5/concepts/05-contemporary-insights.md) |
| AC-4 | V 对抗审查四视角 ≥5 条、至少采纳 2 条 | [对抗审查](../../../../docs/knowledge/humanities/daodejing-chapter5/references/adversarial-review.md)（15 条，10 采纳） |
| AC-5 | 成片 1920×1080 / 24fps / 16:9，H.264 + AAC，带配音与字幕，时长 5–6 分钟 | `ffprobe` + 抽帧 |
| AC-6 | 音频 -16±1 LUFS，真峰值 ≤ -1 dBFS，48 kHz | `ebur128` 实测 |
| AC-7 | 抽帧无截断/遮挡/错字，字幕与配音一致 | 每段出点前 0.3s 抽帧 + 目检 |
| AC-8 | 文档链接有效，索引接入 | `check-links.py` + docgen/generate-readme |

## 5. 风险与边界

- 网络整理本可能有字形差异 → 在信源清单中标注“纸本未复核”。
- TTS 多音字误读 → “数穷”用同音字替换，“橐籥”在白话解说中改为“风箱”，屏幕保留原文。
- 视频渲染耗时长 → 先跑 10 秒预览，再全片后台渲染。
- 本任务不涉及 git 提交；交付以文件与索引为准（C 阶段不执行 git commit）。
