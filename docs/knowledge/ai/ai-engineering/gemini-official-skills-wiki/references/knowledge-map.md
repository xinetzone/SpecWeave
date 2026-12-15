---
id: "gemini-official-skills-wiki-knowledge-map"
type: Reference
title: "知识地图：事实层／机制层／迁移三层 + 4 条四元组洞察 + 模式映射"
category: "ai"
tags: ["Gemini Skills", "knowledge-map", "洞察", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
stale_after: "2027-03-15"
status: "draft"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
source: "https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ | https://github.com/google-gemini/demolab | https://github.com/google-gemini/gemini-skills | https://github.com/GoogleChrome/modern-web-guidance"
summary: "4 条四元组洞察（拦默认反射 / 常驻最小与权威外链解耦 / 收益有成本故需拒绝域与对照 / 二手转述的层级滑移）与 1 个 L1 模式「克制式 Skill 写法」的映射。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/references/knowledge-map.toml"
---

# 知识地图

> 三层分开写：**事实层**只指 F 编号；**机制层**是从事实推出的解释，按证据强度标注 `[官方相证]` 或 `[单源假设]`；**迁移层**是脱离本文也能用的做法。每条洞察都必须含四元组：陈述 / 证据 / 反常识 / 行动。

## 1. 三层结构

| 层 | 内容 | 载体 |
|---|---|---|
| 事实层 | 60 条编号事实：29 页面事实 + 7 作者主张 + 24 官方核验 | [facts.md](facts.md) |
| 机制层 | 4 条四元组洞察（I-1～I-4），每条标注证据强度 | 本文件 §2 |
| 迁移层 | 1 个 L1 模式「克制式 Skill 写法」+ 4 个跨域迁移场景 | [06](../concepts/06-skill-authoring-restraint.md) · 本文件 §4 |

## 2. 四条四元组洞察

### I-1 Skill 的增量来自「拦住默认反射」，不是「告诉模型更多」

| 项 | 内容 |
|---|---|
| 陈述 | 四个官方 Skill 的正文主体是禁令与顺序约束（反模板、禁用旧模型、先检索再写、先查文档再写代码），而不是知识百科；它们的评测也以「偏好率/通过率」而非「知识量」计量 |
| 证据 | F-044、F-045、F-047、F-056（禁令/顺序）；F-039、F-040、F-046（行为改变类评测）`[官方相证]` |
| 反常识 | 默认假设「Skill = 给模型补知识」。但模型缺的往往不是知识条目，而是采样时的默认偏好（旧写法、模板化审美、自己拼历史消息）。知识会随训练更新，默认反射却会被 SKILL.md 的硬约束掰回来 |
| 行动 | 写 Skill 前先列目标模型在本任务的 3–5 个默认失败模式；每条失败模式配一条禁令或顺序约束；正面做法只写判据，不写教程 |

### I-2 常驻 Token 与知识新鲜度只能靠「按需检索 + 权威外链」解耦

| 项 | 内容 |
|---|---|
| 陈述 | 三个官方 Skill 都把「会随版本漂移的事实」放到模型外：modern-web-guidance 常驻标称约 205 tokens 却覆盖 284 特性/212 用例；gemini-api-dev 正文里放 67 个在线文档 URL 并要求写代码前抓取；deep-research 只有 21 行、不带任何资料 |
| 证据 | F-051、F-052、F-056（检索式）；F-041、F-042（极简 + 并行外查）；F-047（67 URL + 写前抓取）`[官方相证]`；F-053（一次发布内评测数字即变） |
| 反常识 | 默认假设「把文档塞进 SKILL.md 更保险」。但一次 README 更新就会改数字（v1.0.4→v1.0.5），把事实写死在 Skill 里等于给自己埋下过期点；把知识放到有版本的权威源、Skill 只保留路由，才同时省 token 又保鲜 |
| 行动 | 常驻描述只写「何时用 / 何时不用 / 去哪查 / 怎么算对」；事实外链到官方文档；把模型与 SDK 版本、弃用清单一节集中管理，模型升级只改这一节 |

### I-3 收益以时间与 Token 为代价，所以「拒绝域 + 有无对照」是 Skill 的一部分

| 项 | 内容 |
|---|---|
| 陈述 | 官方把负向触发写进 description（deep-research 写 "Do not use for simple factual lookups"；modern-web-guidance 列出 backend/infra/tooling 拒绝域），并在 README 先给评测再给安装；作者实测显示 Skill 开启后耗时与 Token 明显上升 |
| 证据 | F-042、F-056（拒绝域）；F-039、F-040、F-046、F-053（评测先行）；F-032、F-035（成本，`[单源假设]`：作者自述，无复现） |
| 反常识 | 默认假设「装上就赚 / 能开就全开」。实际 Skill 触发会追加检索、生图、截图、抓文档；没有拒绝域就会被简单问题误触，把成本藏起来 |
| 行动 | 每个 Skill 写两行：**正向触发** + **不适用**；上线前对同一任务做「有/无对照」，至少记录正确率或偏好、耗时、Token 三项，再把「不适用」写回 description |

### I-4 二手转述存在稳定的「层级滑移」：宿主运行时行为被写成 Skill 规范

| 项 | 内容 |
|---|---|
| 陈述 | 文章把 Antigravity 内置生图工具的说明写成「gemini-frontend-design 会自动调用 Nano Banana 2 生图」，把「工具可用时做」写成「强制」，把 Skill Pack 标称的 205 tokens 写成「常驻 SKILL.md 只有 205 Token」，把 87%/96% 只引 96% |
| 证据 | F-057（英文引文与调用规则在三个仓库均不存在）、F-045（原文 "When browser or screenshot tools are available"，无「强制」）、F-052（205 tokens 是 Pack 标称值，SKILL.md 本体 8,956 字节）、F-046（README 同时写 87% 与 96%）`[官方相证]` |
| 反常识 | 默认假设「官方点名 + 实测截图 = 可照抄的规格」。实际上「官方 README / SKILL.md 原文 / 宿主运行时行为 / 作者实测」是四个不同证据层，越往后越不可直接当规范 |
| 行动 | 引用时分四层标注：规范级结论只认 SKILL.md 原文；README 数字带日期与 commit/tag；宿主行为与个人实测一律标「未核验」；任何引文回原文核对，找不到就降级为「单源」 |

## 3. 事实 → 洞察 → 模式映射

| 洞察 | 主引事实 | 支撑事实 | 落地页 |
|---|---|---|---|
| I-1 | F-044、F-045、F-047、F-056 | F-039、F-040、F-046 | [02 前端设计](../concepts/02-frontend-design.md)、[05 API 写法](../concepts/05-gemini-api-dev.md)、[06 模式](../concepts/06-skill-authoring-restraint.md) |
| I-2 | F-041、F-047、F-052 | F-051、F-053、F-056 | [04 modern-web-guidance](../concepts/04-modern-web-guidance.md)、[06 模式](../concepts/06-skill-authoring-restraint.md) |
| I-3 | F-042、F-056 | F-032、F-035、F-039、F-040、F-046、F-053 | [03 deep-research](../concepts/03-deep-research.md)、[04 modern-web-guidance](../concepts/04-modern-web-guidance.md)、[07 边界](../concepts/07-boundaries-and-verification.md) |
| I-4 | F-045、F-046、F-052、F-057 | F-051、F-058 | [07 边界与核验](../concepts/07-boundaries-and-verification.md)、[verification.md](verification.md) |

## 4. 迁移层：模式「克制式 Skill 写法」（L1）

| 要素 | 摘要 |
|---|---|
| 六步 | ① 写触发与拒绝域 → ② 常驻最小化 → ③ 按需检索／外链 → ④ 版本与失效护栏 → ⑤ 反反射清单＋交付前自检 → ⑥ 有无对照验收并锁版本 |
| 反模式 | 7 条：百科全书式 SKILL.md／只写正面不写禁令／没有拒绝域／示例写死旧模型旧 SDK／只测「有」不测「无」／不锁版本不复检／把宿主行为写成规范 |
| 检验 | 四问：description 能否独立正确触发？去掉正文还能用吗？事实过期时改一处就够吗？有无对照可复跑吗？ |
| 迁移 | Agent 接入快速演进的第三方系统；团队内部规范 Skill；UI/前端视觉规范；合规审查清单（详见 [06](../concepts/06-skill-authoring-restraint.md)） |
| 成熟度 | **L1**（单篇二手文章 + 3 个官方仓库的写法观察；无独立复现）。升级 L2 条件：≥2 个不同 Skill 在真实任务上完成有/无对照并复现收益 |

完整步骤、反模式与迁移表见 [06 模式与反模式](../concepts/06-skill-authoring-restraint.md)；同名原生 Skill 为 `skill-restraint-authoring`。
