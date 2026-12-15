---
id: "gemini-official-skills-wiki-06-skill-authoring-restraint"
type: Concept
title: "06 模式：克制式 Skill 写法（常驻最小 + 事实外置 + 有/无对照）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/06-skill-authoring-restraint.toml"
status: "draft"
stale_after: "2027-03-15"
generated: "2026-12-15"
source: "https://github.com/google-gemini/demolab | https://github.com/google-gemini/gemini-skills | https://github.com/GoogleChrome/modern-web-guidance"
sources:
    - id: github-demolab
    - id: github-gemini-skills
    - id: github-modern-web-guidance
category: "ai"
tags: ["Agent Skills", "Skill 写法", "模式", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
summary: "从四个官方 Skill 提炼的 L1 模式：六步写法（触发与拒绝域／常驻最小／按需检索和外链／失效护栏／反反射清单与自检／有无对照与版本锚）、两类 Skill 的差异、7 条反模式、四问检验与 4 个迁移场景。"
---

# 06 模式：克制式 Skill 写法

> **定义**：写 Agent Skill 时，把**常驻上下文压到最小**（只留触发、拒绝域与流程），把**会过期的事实外置**到官方文档或可检索语料，把**默认失败模式**写成禁令与自检，最后用**有/无对照**验收。成熟度 **L1**（单篇文章 + 3 个官方仓库的写法观察，未独立复现）。

## 1. 先分两类：别拿「短」当唯一标准

| 类型 | 例子 | 特征 | 体量 |
|---|---|---|---|
| **流程型** | deep-research | 没有事实要背，只有调度与预算规则 | 21 行、5 条（F-041） |
| **事实型** | gemini-api-dev | 必须带当前模型/SDK 清单与禁令，事实部分外链 | 637 行，含 67 个文档 URL（F-047） |
| **混合型** | modern-web-guidance / gemini-frontend-design | 常驻只留路由（~205 tokens）或规范骨架，细目按需取/列清单 | 83 行 / 245 行（F-043、F-052） |

**判据不是行数，是「常驻是否最小、事实是否外置」**（V 审查 A-02）。

## 2. 六步写法

| 步 | 做什么 | 官方样本 |
|---|---|---|
| ① 触发与拒绝域 | description 写正向触发清单 + **DO NOT trigger**；明写 "Do not use for simple factual lookups" | modern-web-guidance 的 description（F-056）、deep-research（F-042） |
| ② 常驻最小化 | 常驻只放路由与判据；描述层控制在 ~200 tokens 量级；正文细节按需读 | modern-web-guidance (~205 tokens，F-052) |
| ③ 按需检索／外链 | `search → retrieve → verify`，或「写前先抓对应在线文档」；正文列外链而非复制全文 | F-056、F-047（67 URL） |
| ④ 版本与失效护栏 | 顶部写「你的知识已过时」；列当前模型/SDK 版本、弃用清单与替换规则；把版本锚集中一处 | F-047（禁 1.5/2.0/2.5 + 替换为 `gemini-4-hydrogen`） |
| ⑤ 反反射清单 + 交付自检 | 用禁令压住默认模板；交付前逐项打勾；工具可用时渲染/截图检查 | 前端 5 节中的禁令与第 5 节清单（F-044、F-045） |
| ⑥ 有无对照 + 版本锚 | 同任务跑有/无 Skill，记录正确率或偏好、耗时、Token；锁 commit/tag；模型大版本升级后复检 | 四份评测均先给对照数字（F-039、F-040、F-046、F-053） |

## 3. 七条反模式（均来自本包核验教训）

| # | 反模式 | 后果 | 对应事实 |
|---|---|---|---|
| 1 | 百科全书式 SKILL.md：把全部参数/数据写进正文 | 一次上游发布就过期（280→284、55%→57% 一夜变） | F-051、F-053 |
| 2 | 只写正面做法，不写禁令 | 模型默认反射还在，模板感/旧写法照旧 | F-044、F-047 |
| 3 | 没有拒绝域 | 简单任务也触发，成本翻倍 | F-042、F-056、F-035 |
| 4 | 示例里写死旧模型/旧 SDK | 模型照抄过期示例 | F-047 |
| 5 | 只测「有」不测「无」 | 无法证明收益，也不懂成本 | F-039～F-046 |
| 6 | 不锁版本、模型升级不复检 | 数字与模型名悄悄过期 | F-058、F-053 |
| 7 | 把宿主运行时行为写成 Skill 规范 | 读者按规范找不到、按 205 tokens 估错 10 倍 | F-057、F-052 |

## 4. 四问检验（做完怎么知道对了）

1. 只看 description，AI 能否正确判断「该不该触发」？
2. 去掉正文只留外链/检索，任务还能跑对吗？（能 → 常驻层达标；不能 → 检查是否把事实塞错了层）
3. 上游文档或模型升级时，是否只需改一处版本锚？
4. 同一任务的有/无对照能复跑吗？记录了正确率/偏好、耗时、Token 三项吗？

## 5. 迁移（4 个非当前领域场景）

| 场景 | 常驻层 | 外置事实 | 反反射清单 |
|---|---|---|---|
| Agent 接入快速演进的第三方系统 | 何时查/如何查/怎么验 | 官方 API 文档 URL | 禁用已废弃端点、必带版本参数 |
| 团队内部规范 Skill | 适用范围与例外 | 规范原文/在线 Wiki | 常见违规写法清单 |
| UI/前端视觉规范 | 触发场景与风格方向 | 组件库文档 | 模板化版式禁令（胶囊标签、50/50 分栏等） |
| 合规审查清单 | 何时查、谁签字 | 法规/条款原文 | 不能自动通过的场景与人工升级路径 |

## 6. 保鲜机制与成熟度

- **保鲜**：Skill 不会因模型内化而消失，而是从「补知识」退到「锁流程 + 做评测」；官方仍把脚本与评测当长期资产（A-10 部分采纳）。
- **L1 → L2 升级条件**：≥2 个不同 Skill（非 Gemini 生态优先）在真实任务上完成有/无对照并复现收益（正确率/偏好、耗时、Token 三项齐备）。
- **同名可复用流程**：原生 Skill `skill-restraint-authoring`（`.agents/skills/skill-restraint-authoring/SKILL.md`）。
