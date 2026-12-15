---
type: Reference
id: "gemini-official-skills-wiki-readme"
title: "Gemini 官方 4 个 Skills 教程（知识包目录说明）"
category: "ai"
date: "2026-12-15"
summary: "本目录是一个 OKF v0.2 知识包，入口在 index.md；concepts/ 为 8 篇原子教程，references/ 为信源、事实、核验、知识地图与对抗审查。"
---

# Gemini 官方 4 个 Skills 教程

> 本目录为 OKF v0.2 知识包。正式入口是 [index.md](index.md)；本 README 只做目录说明。

## 结构与读法

| 子目录 / 文件 | 内容 | 建议读法 |
|---|---|---|
| [index.md](index.md) | 包首页：结论、导航、事实与洞察摘要、质量门、局限声明、CMD-LOG | 先读这一页 |
| [concepts/](concepts/README.md) | 8 篇原子教程：总览 → 安装矩阵 → 四篇 Skill 解剖（前端设计／deep-research／modern-web-guidance／gemini-api-dev）→ 模式 → 边界核验 | 按需跳读 |
| [references/](references/README.md) | 信源台账、事实台账、核验记录、知识地图、V 对抗审查 | 需要引用或质疑时读 |
| [log.md](log.md) | 编排记录、已知缺口、复跑方法、门禁基线 | 要更新本包时读 |

## 三条使用须知

1. **口径分四层**：官方 README 的数字 / SKILL.md 原文 / 宿主运行时行为 / 作者实测；规范级结论只认 SKILL.md 原文（见 [07](concepts/07-boundaries-and-verification.md)）。
2. **数字带日期**：特性数、评测行、Star 数都会漂；本包快照为 2026-12-15。
3. **未安装实测**：本包不安装、不运行四个 Skill；所有效果来自官方 README 与 SKILL.md 原文，作者实测属单源。

## 相关

- 原生 Skill：`skill-restraint-authoring`（`.agents/skills/skill-restraint-authoring/SKILL.md`）
- 同域知识包：[100 倍提示词](../hundred-x-prompt/index.md) · [AI 工程与 Agent 生态](../../index.md)
