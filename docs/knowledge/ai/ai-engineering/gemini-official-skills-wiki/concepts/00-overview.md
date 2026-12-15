---
id: "gemini-official-skills-wiki-00-overview"
type: Concept
title: "00 总览：四个 Gemini 官方 Skill 是什么、文章说对了多少、该怎么读"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/00-overview.toml"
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
tags: ["Gemini Skills", "Agent Skills", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
summary: "一页看懂四个官方 Skill 的归属、作用与写法特征；口径分三层（页面事实／作者实测／官方核验）；附术语表与阅读路径。"
---

# 00 总览

> **一句话**：这篇公众号文章点名的 4 个 Gemini 官方 Skill 是真实存在的开源仓库，主要评测数字也对得上；但「自动调用 Nano Banana 2」「强制视觉验收」「常驻 SKILL.md 只有 205 Token」三处是作者转述时的层级滑移——**规范看仓库原文，体验看作者实测，两者不要混**。

- 采集时点：2026-12-15（Asia/Shanghai）；文章发布 2026-12-08 15:12
- 口径图例：`页面事实`＝文章原文（F-001～F-029）｜`作者实测`＝作者自述（F-030～F-036，单源）｜`官方核验`＝仓库 README / SKILL.md / API 读数（F-037～F-060）
- 核验总览：17 项文章声明中 **通过 10 / 有条件通过 4 / 单源 3**，详见 [P0 核验报告](../references/verification.md)

## 0. 先对齐六个词

| 词 | 一句话解释 |
|---|---|
| Skill | 一个带 `SKILL.md` 的目录，Agent 在合适任务上按需加载的说明书 |
| `SKILL.md` | Skill 的正文文件；开头是 frontmatter（`name` / `description` 等），描述字段用于决定「何时触发」 |
| description | 常驻在 Agent 上下文里的短描述：写清何时用、何时不用；正文更长、按需读取 |
| Sub-agent | 被主 Agent 委派的子代理，可有独立上下文；deep-research 并行起多个做调研 |
| 宿主（host） | 运行 Skill 的客户端，如 Antigravity、Claude Code、Codex、Cursor |
| `legacy-scan` | modern-web-guidance 自带的旧写法扫描命令，官方注明只覆盖约 20% 指南语料 |

## 1. 四个 Skill 一张表

| Skill | 出处仓库（核验） | 解决什么 | 写法特征（官方核验） | 文章有没有说过头 |
|---|---|---|---|---|
| **gemini-frontend-design** | `google-gemini/demolab` | 前端页面审美与版式，反「AI 模板感」 | 5 节规范：视觉方向 / 首屏格式 / 图像与动效 / UI 与文案反模式 / 交付前清单 + 截图自检（F-043～F-045） | 「强制视觉验收」是作者概括；原文是「工具可用时做」；「自动调用 Nano Banana 2」在仓库里查无此句（F-057） |
| **deep-research** | `google-gemini/demolab` | 并行子代理调研，产出带出处的报告 | 21 行、5 条规则：定范围 → 并行分头查 → 一手来源 → 卡住即取消 → 综合（F-041、F-042） | 基本准确；「同时 3 个」是作者观察，规则写的是 3–5 个（慢模型 2–3 个） |
| **modern-web-guidance** | `GoogleChrome/modern-web-guidance` | 写现代浏览器原生特性，避开过时写法 | 先 `search` 再 `retrieve` 再核对；常驻描述标称 ~205 tokens，实际语料 284 特性 / 212 用例（F-051、F-052、F-056） | 「280/210」是 12-07 版本数，12-14 已变 284/212；205 是描述层标称值，不是 SKILL.md 全文大小（8,956 字节） |
| **gemini-api-dev** | `google-gemini/gemini-skills` | 写 Gemini API 代码时用对模型、SDK 与接口 | 开头「你的知识已过时」；列当前模型/SDK、禁用 1.5/2.0/2.5；写前先抓 67 个在线文档 URL（F-047、F-048） | 96% 只引了 Gemini 3.1 Pro，README 同时写 Gemini 3 Flash 87%；`store=False` 有副作用文章未提 |

## 2. 三条结论

1. **这四个 Skill 的增量不是「教模型更多知识」，而是「拦住默认反射」**——反模板、禁用旧模型、先查文档再写、交付前截图。证据见 [知识地图 I-1](../references/knowledge-map.md)。
2. **常驻 Token 与知识新鲜度靠「按需检索 + 权威外链」解耦**：deep-research 21 行、modern-web-guidance 描述 ~205 tokens、gemini-api-dev 67 条外链，都是同一个做法。见 [I-2](../references/knowledge-map.md)。
3. **收益有成本**：官方在 description 里写拒绝域，作者实测耗时与 Token 上升；不写「何时不用」、不做有无对照，成本就被藏起来。见 [I-3](../references/knowledge-map.md)。

## 3. 阅读路径

| 你想…… | 去读 |
|---|---|
| 直接装、按宿主选命令 | [01 安装与宿主矩阵](01-install-and-host-matrix.md) |
| 做前端 / 写页面，想知道怎么用 gemini-frontend-design | [02 前端设计 Skill](02-frontend-design.md) |
| 做调研，想知道 deep-research 的 5 条规则怎么落地 | [03 deep-research](03-deep-research.md) |
| 写浏览器原生交互、想知道它怎么检索与评测 | [04 modern-web-guidance](04-modern-web-guidance.md) |
| 接 Gemini API，想知道模型/SDK/存储的坑 | [05 gemini-api-dev](05-gemini-api-dev.md) |
| 想拿走一个可复用的写法 | [06 克制式 Skill 写法（模式）](06-skill-authoring-restraint.md) |
| 想知道文章哪些说法不能信、哪些会过期 | [07 边界与核验](07-boundaries-and-verification.md) |
