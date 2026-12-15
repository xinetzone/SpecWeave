---
id: "gemini-official-skills-wiki-01-install-and-host-matrix"
type: Concept
title: "01 安装与宿主矩阵：四个仓库、五类宿主、六条命令怎么选"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/01-install-and-host-matrix.toml"
status: "draft"
stale_after: "2027-03-15"
generated: "2026-12-15"
source: "https://github.com/google-gemini/demolab | https://github.com/google-gemini/gemini-skills | https://github.com/GoogleChrome/modern-web-guidance"
sources:
    - id: github-demolab
    - id: github-gemini-skills
    - id: github-modern-web-guidance
category: "ai"
tags: ["Gemini Skills", "安装", "宿主", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
summary: "按宿主（Antigravity／Claude Code／Cursor／Codex／通用 skills CLI／Context7）列出三个仓库的安装命令、版本要求与验证方式，并给选型决策树与跨宿主未核验声明。"
---

# 01 安装与宿主矩阵

> **一句话**：命令全部来自三个官方 README（官方核验）；能照抄，但**安装后是否生效、效果如何，官方评测只覆盖它自己列出的宿主与模型组合**——跨宿主（Qoder、Pi Agent 等）属未核验。

## 1. 三个仓库

| 仓库 | 包含 | 版本锚（采集时点 2026-12-15） | 许可 |
|---|---|---|---|
| `google-gemini/demolab` | deep-research、gemini-frontend-design、nano-banana-parallax | main 最后推送 2026-12-08 | Apache-2.0 |
| `google-gemini/gemini-skills` | gemini-api-dev、gemini-api-cli、gemini-live-api-dev 等 | **v2.11.0**（2026-12-10） | Apache-2.0 |
| `GoogleChrome/modern-web-guidance` | modern-web-guidance、chrome-extensions | **v1.0.5**（2026-12-14） | Apache-2.0 |

> 两仓 README 都写了 "not an officially supported Google product"：它们是团队开源项目，不是受支持产品（F-060）。版本号用于锁 doc，不要把它当服务等级承诺。

## 2. 宿主矩阵（按「想装什么」查）

| 宿主 | demolab | gemini-skills | modern-web-guidance |
|---|---|---|---|
| **通用 skills CLI** | `npx skills add google-gemini/demolab --skill deep-research`（或 `--skill gemini-frontend-design`） | `npx skills add google-gemini/gemini-skills --skill gemini-api-dev` | `npx skills add GoogleChrome/modern-web-guidance` |
| **Antigravity（AGY CLI）** | `agy plugin install https://github.com/google-gemini/demolab` | 默认内置；菜单 ⚙️ → Customizations → Build with Google Plugins；或 `agy plugin install https://github.com/google-gemini/gemini-skills` | `agy plugin install https://github.com/GoogleChrome/modern-web-guidance` |
| **Claude Code** | `/plugin marketplace add google-gemini/demolab` → `/plugin install demolab@demolab` | `/plugin marketplace add google-gemini/gemini-skills` → `/plugin install gemini-skills@gemini-skills` | 走 `googlechrome` marketplace；**不要**用内置 `claude-plugins-official`（已停在 v0.0.194） |
| **Cursor** | `/add-plugin google-gemini/demolab` | `/add-plugin google-gemini/gemini-skills` | 官方交互式安装或 skills CLI |
| **Codex** | `codex plugin marketplace add https://github.com/google-gemini/demolab` → `codex plugin add demolab@demolab` | `codex plugin marketplace add https://github.com/google-gemini/gemini-skills` → `codex plugin add gemini-skills@gemini-skills` | 同上 |
| **modern-web-guidance 自带向导** | — | — | `npx modern-web-guidance@latest install --telemetry=false`（要求 Node.js 22+） |

补充：`npx ctx7 skills install /google-gemini/demolab`、`/google-gemini/gemini-skills` 也可装（Context7 CLI）；包级安装用 `npx skills add <repo> --list` 先浏览。

## 3. 选型决策树

```text
你要做什么？
├─ 写官网/落地页/管理后台/任何前端界面 → gemini-frontend-design
│   └─ 要交互、弹窗、表单、滚动动效等浏览器原生写法 → 再加 modern-web-guidance
├─ 做多角度调研/对比/技术选型 → deep-research（简单事实查询不要用）
├─ 接 Gemini API / 迁移旧代码 → gemini-api-dev
├─ 只要后端脚本、CI、纯数据处理 → modern-web-guidance 不触发（其 description 明确拒绝 backend/infra/tooling）
└─ 用 Qoder / Pi Agent 等非官方列表宿主 → 可装，但效果与并发支持未核验（F-004、F-016）
```

## 4. 验证与排序建议

1. **先锁版本**：安装前记下仓库最新 tag/commit（如 `v1.0.5`、`v2.11.0`）；引用评测数字时带上日期与版本（见 [07 边界](07-boundaries-and-verification.md)）。
2. **查文件**：装完确认对应目录中存在 `SKILL.md`，并读它的 `description`（决定了何时触发）。
3. **扫旧写法**：`npx modern-web-guidance@latest legacy-scan .` 可先扫描旧项目；官方注明它只覆盖**约 20%** 指南语料。
4. **测一条**：按 [06 模式](06-skill-authoring-restraint.md) 的「有无对照」跑一次同任务，再决定是否长期开启。

## 5. 常见坑（均来自官方 README）

| 坑 | 说明 |
|---|---|
| Claude Code 装了旧版本 | `claude-plugins-official` 自 10 月 12 日起停更第三方插件，停在 v0.0.194；改用 `googlechrome` marketplace（F-055） |
| Node.js 版本不够 | modern-web-guidance 要求 Node.js 22 或更高（F-054） |
| 默认开着匿名遥测 | 用 `--telemetry=false`，或写 `.mwgrc` 的 `"telemetry": false`，或设 `DISABLE_TELEMETRY=1`（F-054） |
| 把 `deep-research` Skill 当 API 托管 Agent | 同名不同物：云端托管是 `deep-research-preview-04-2026`；Skill 在本地宿主跑，需要并发 Sub-agent 支持，不支持会退回单线程（F-016、F-059） |
