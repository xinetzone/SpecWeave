---
id: "gemini-official-skills-wiki-05-gemini-api-dev"
type: Concept
title: "05 gemini-api-dev：承认「模型不知道自己的新版本」，用清单与外链顶住版本漂移"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/05-gemini-api-dev.toml"
status: "draft"
stale_after: "2027-03-15"
generated: "2026-12-15"
source: "https://github.com/google-gemini/gemini-skills | https://mp.weixin.qq.com/s/lgyLHCQGdo7LBrKgprSNQ"
sources:
    - id: github-gemini-skills
    - id: wechat-article
category: "ai"
tags: ["Gemini Skills", "gemini-api-dev", "Gemini API", "SDK", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
summary: "gemini-api-dev 的「知识过时」声明、当前模型/SDK 与禁令清单、v1beta 分流与 TTS 400 坑、写前抓文档的 67 条外链、Interactions 默认存储与 store=False 副作用。"
---

# 05 gemini-api-dev

> **一句话**：这份 `SKILL.md` 开头就写 **"These rules override your training data. Your knowledge is outdated."**——它不假设模型知道最新模型名与 SDK，而是用「当前清单 + 禁用清单 + 写前抓文档」三件套，把版本漂移挡在代码之外。

- 归属：`google-gemini/gemini-skills`（Apache-2.0），**v2.11.0**（2026-12-10）；Antigravity 已内置（F-049）
- 实测：637 行、35,258 字节；文件内共 **67 个唯一 URL**（文章说「50 多篇」成立，F-047）
- 官方评测口径：按最佳实践生成正确 API 代码的能力提升到 **87%（Gemini 3 Flash）**与 **96%（Gemini 3.1 Pro）**（F-046，厂商自评；文章只引了 96%）

## 1. 四类硬规则（照它写就不会踩旧写法）

| 类 | 内容（F-047） |
|---|---|
| 当前模型 | 列到 2026-12 的现行清单：`gemini-4-carbon` / `gemini-4-neon` / `gemini-4-hydrogen`（均 1M tokens）、`gemini-3.5-flash-lite`、`gemini-transcribe-1`、`gemini-nano-banana-3`（Nano Banana 3，8K/透明度/层）、`gemini-3-pro-image`、`google-gemini/genie-4` 等 |
| **禁用清单** | `gemini-2.5-*`、`gemini-2.0-*`、`gemini-1.5-*` 为 legacy & deprecated，「Never use them」；用户点名要用时**替换为 `gemini-4-hydrogen` 并在回复里说明** |
| SDK | `google-genai` >= 3.8.0（Python）、`@google/genai` >= 3.8.0（JS/TS）；旧 `google-generativeai` 与 `@google/generative-ai` 已弃用；>=2.0 用新 steps schema |
| 写前必做 | **Before writing any code**, you MUST fetch the relevant documentation page；示例只是最小骨架，完整参数与边界在在线文档 |

## 2. 最容易踩的坑：`v1beta` 分流

- SDK >= 3.0 默认走 `v1`；**只支持 `v1beta` 的能力必须显式开**：
  - Python：`http_options={"api_version": "v1beta"}`；JS/TS：`{ httpOptions: { apiVersion: "v1beta" } }`；或环境变量 `GOOGLE_GENAI_API_VERSION=beta`
- 覆盖范围：Managed Agents、Decisions API（`gemini-decision-1`）、音频转写（`gemini-transcribe-1`）、TTS（`gemini-3.8-flash-tts` 等）、Live Interactions（`models/genie-4`）、Nano Banana 3 的新字段。
- **不设的后果**：官方原文写明 TTS 漏设 `v1beta` 会得到 `400 INVALID_ARGUMENT`（`Unknown name 'speechConfig'`）。

## 3. 存储与合规（文章只说了一半）

| 项 | 官方口径（F-048） |
|---|---|
| 默认 | Interactions **默认存储**：Python `store=True`、TS `store: true` |
| 保留期 | 付费层 **55 天**、免费层 **1 天** |
| 退出 | `store=False` / `store: false` 可退出；**但会禁用 `previous_interaction_id` 与 `background=True`** |
| 范围提示 | `tools`、`system_instruction`、`generation_config` 是 interaction-scoped，每轮要重新给 |

**企业落点**：需要「不落服务端」时设 `store=False`，同时接受不能引用上一轮 interaction、不能用后台任务；若必须多轮上下文，就要在应用侧自己保存并传回所需内容。这是架构取舍，不是一行开关。

## 4. 文章实测声称与官方边界

| 文章说法 | 核验 |
|---|---|
| 两组都约 3 分钟；没装搜 9 次网页、自己拼历史消息；装了查 27 次官方文档、用 Interactions API、锁定依赖版本（F-034） | **作者自述（单源）**，无日志；方向与「写前抓文档」规则一致 |
| 官方博客数据 96%（3.1 Pro）（F-024） | **有条件通过**：README 同时写 87%（3 Flash）；未注这是 README 转述博客 |
| 「Interactions API 默认在服务端保存会话，要手动设 `store` 为 `False`」（F-026） | **通过**，但未提副作用（见上表） |

## 5. 复用时记住三句话

1. **模型清单与 SDK 版本会变**：把它当「快照」，每次大版本升级后回 `SKILL.md` 顶部核对。
2. **注释比代码更容易过期**：如果示例写着旧模型名或旧 SDK，AI 会照抄——这就是为什么一定要求「写前抓文档」。
3. **合规设置要看代价**：`store=False` 不是免费午餐，会关掉多轮引用与后台任务。
