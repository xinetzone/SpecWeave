---
name: skill-restraint-authoring
version: 1.0.0
description: "用「常驻最小 + 事实外置 + 有/无对照」写或审一个 Agent Skill：先把触发与拒绝域写进 description，再把会随版本漂移的事实外链到官方文档，把默认失败模式写成禁令与交付前自检，最后用同任务有/无对照验收。当用户提到「Skill 怎么写」「写个 Skill」「审这个 Skill」「Skill 太长」「常驻 token 太大」「Skill 总是触发不对」「怎么让 Agent 用最新 API」「Skill 评测」「有/无对照」「skill authoring」「agent skill」「SKILL.md 怎么设计」时，必须使用此技能。适用于从零起草、存量体检、压缩常驻层与效果验收；不负责安装 Skill 到任何宿主，也不承诺未经核验的收益。"
argument-hint: "[模式：写|审|压|测] [目标 Skill 或任务]"
user-invocable: true
disable-model-invocation: false
paths:
  - ".agents/skills/skill-restraint-authoring/**"
  - ".agents/skills/*/SKILL.md"
title: "克制式 Skill 写法：常驻最小、事实外置、有无对照"
x-toml-ref: "../../../.meta/toml/.agents/skills/skill-restraint-authoring/SKILL.toml"
writes-state: false
source: "萃取自知识包 docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki（session sc-20261215-gemini-official-skills-wiki）；样本为 Google Gemini 官方 demolab / gemini-skills 与 GoogleChrome modern-web-guidance 的 SKILL.md 写法"
---

# 克制式 Skill 写法（Restraint Skill Authoring）

> **适用前提**：用户要写一个新 Agent Skill，或审一个已有 Skill（太长、误触发、内容过期、效果不明）。本技能把四个官方 Skill 的共同做法提炼为六步流程与七条反模式；**不安装 Skill、不改宿主配置、不承诺收益**。

## 1. Skill ID

`skill-restraint-authoring`（克制式 Skill 写法；L1，单案例模式待验证）

## 2. 功能描述

把「Skill 是给模型补知识」的直觉，改成「Skill 是路由 + 约束 + 验收」：常驻层只留触发、拒绝域与流程，会过期的事实在官方文档里，默认失败模式写成禁令与自检，最后用有/无对照量收益与成本。

| 模式 | 输入 | 产出 | 核心动作 |
|---|---|---|---|
| 写 | 目标任务 + 目标模型/宿主 | 一版 SKILL.md 草案 | 六步：触发与拒绝域 → 常驻最小 → 按需取用 → 版本护栏 → 反反射清单 → 对照方案 |
| 审 | 已有 SKILL.md | 体检表（7 反模式 + 四问） | 查拒绝域、查常驻层、查过期事实、查有无禁用清单、查是否有对照记录 |
| 压 | 太长/常驻太大的 Skill | 拆分方案（描述层 / 正文层 / references / 外链） | 先量：描述层多少、正文多少、哪些事实会过期 |
| 测 | 一个 Skill + 一个代表任务 | 有/无对照记录表 | 同任务跑有/无，记录通过率/偏好、耗时、Token、失败样例 |

## 3. 何时使用本技能

- 「帮我写个 Skill」「Skill 怎么写」「SKILL.md 怎么设计」
- 「这个 Skill 太长了」「常驻 token 太大」「能不能压一下」
- 「Skill 总是误触发」「简单问题也调用它」
- 「怎么让 Agent 用最新 API / 最新写法」
- 「帮我审一下这个 Skill」「这个 Skill 有没有用」
- 英文："agent skill authoring"、"write a skill"、"skill too long"、"skill eval"

> 不适用：安装/卸载 Skill 到宿主（用宿主/官方安装说明）；做产品发布、做促销或承诺收益；替用户修改本机配置。

## 4. 方案选择决策树

```text
用户现在要做什么？
├─ 从零写一个 Skill → 模式「写」：六步全走，第 1 步先写拒绝域
├─ 已有 Skill 效果不好/误触发 → 模式「审」：先跑七反模式体检
├─ Skill 太长、常驻太大 → 模式「压」：先量描述层/正文层/过期事实三类
├─ 说不清有没有用 → 模式「测」：同任务有/无对照（≥1 组）
└─ 用户要「保证提升 X%」/「帮我直接装上」→ 停：见 §8 安全检查清单第 1、7 条
```

> **为什么第 1 步一定是拒绝域？** 没有「何时不用」，简单任务也会触发，成本翻倍且无法证明收益；官方 Skill 把 "Do not use for simple factual lookups" 与 backend/infra/tooling 拒绝域直接写进 description。

## 5. 核心步骤（模式「写」六步）

### 步骤 1：触发与拒绝域（description）

```yaml
description: "<做什么，一句话>。当用户提到「<触发词 1>」「<触发词 2>」… 或 <动作意图> 时使用。适用于 <场景>；不适用于 <拒绝域 1>、<拒绝域 2>。"
```

**判据**：只看 description 能正确判断该不该触发；拒绝域至少写 1 条具体域（如「纯后端 / 单事实查询 / 安装操作」）。

### 步骤 2：常驻最小化

| 层 | 放什么 | 预算 |
|---|---|---|
| 常驻描述（description） | 触发、拒绝域、一句话职责 | ~200 tokens 量级 |
| 正文（SKILL.md） | 判据、流程、决策树、禁令、自检清单 | 尽量 ≤ 500 行；超出拆 references |
| references / 外链 | 示例、长表、会变的文档 | 按需读取，不常驻 |

**判据**：删掉正文细节后，只靠 description + 检索仍能判断「什么时候用、去哪查」。

> **为什么常驻层要压到 ~200 tokens 量级？** 常驻层每轮对话都要付费；而模型升级或文档更新会让写死的事实立刻过期——常驻越小，过期面越小，也越不容易在简单任务上误触发。

### 步骤 3：按需取用

- **检索式**：`search → retrieve → verify`（一次查一个能力，结果空就改写一次，仍空即放弃）。
- **外链式**：在正文写「写代码前必须抓取对应文档」+ 官方文档链接清单，不复制全文。

### 步骤 4：版本与失效护栏（集中一处）

在正文顶部单列「版本锚」小节：当前模型/SDK 版本、弃用清单与替换规则、最后核对日期。写法示例：「`X-1.*` 已弃用，见到即替换为 `X-current` 并说明」。

**判据**：上游升级时只需要改这一节。

> **为什么版本锚要集中一处、且写替换规则？** 模型遇到被禁用的旧模型时，如果只看到「不要用」而没有「改用哪个」，往往会自行猜测或继续沿用旧写法；一条替换规则比十处提醒更有效。

### 步骤 5：反反射清单 + 交付前自检

- 列出目标模型在本任务的 3–5 个默认失败模式，每条配一条禁令或顺序约束（正面做法只写判据）。
- 交付前清单逐项打勾；工具可用时做渲染/运行/截图验证。

### 步骤 6：有/无对照 + 版本锚

| 项 | 有 Skill | 无 Skill |
|---|---|---|
| 同一任务（≥1 组，最好 3 组） | 记录正确率或盲评偏好 | 同任务裸跑 |
| 成本 | 耗时、Token/调用数 | 同 |
| 版本 | commit/tag + 模型名 + 日期 | 同 |

**判据**：说得出「提升多少、贵多少、在什么宿主/模型上」；说不清就标注「未对照」。

## 6. 输入参数

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| mode | enum | 否 | auto | `写` / `审` / `压` / `测`；省略时按决策树自动判定 |
| target | string | 是（审/压/测） | — | SKILL.md 路径或 Skill 名 |
| host | string | 否 | 未指定 | 目标宿主与模型；影响版本锚与并发能力判断 |
| output_format | enum | 否 | markdown | 只在对话中输出，不自动写盘、不自动安装 |

## 7. Gotchas（陷阱与反直觉行为）

1. **短不是目标**：流程型 Skill（没有事实可背）可以只有 21 行；事实型 Skill（模型/SDK 清单）可能需要数百行。判据是「常驻最小、事实外置」。
2. **205 tokens 是描述层标称值，不是 SKILL.md 全文**：别拿 Skill Pack 的标称大小当整份文件大小（同名 SKILL.md 可以是 8,956 字节）。
3. **宿主运行时行为 ≠ Skill 规范**：模型在某个宿主里会调内置生图工具，不代表 Skill 文本规定了调用；规范级结论只认 SKILL.md 原文。
4. **"when available" 不要写成「强制」**：原文的条件句被转述成强制步骤后，无截图工具的宿主会误判为违规。
5. **评测多是厂商自评**：引用盲评偏好率/准确率时写「官方公开评测 + 日期」，不要说成独立验证。
6. **拒绝域不是可选项**：不写「何时不用」的 Skill 会在简单任务上误触发，成本翻倍。
7. **版本锚只留一处**：把会变的数字写散在正文里，升级时必然漏改。

## 8. 安全检查清单（逐项确认）

- [ ] 未承诺未经核验的收益数字（如「提升 96%」「快 10 倍」）；引用评测已标来源与日期。
- [ ] 未把宿主运行时行为写成 Skill 规范。
- [ ] description 同时含正向触发与至少 1 条具体拒绝域。
- [ ] 会随版本漂移的事实未写死在正文（模型/SDK 清单集中在版本锚节并标日期）。
- [ ] 示例不含过期模型、SDK、端点或已废弃写法。
- [ ] 已给出有/无对照的记录方式，或明确标注「未对照」。
- [ ] 只输出建议与命令，不自动安装、不改用户本机配置、不替用户发布。

## 9. 错误处理

| 现象 | 处理 |
|---|---|
| 用户给不出「何时不用」 | 先用一句话列 2 个不该触发的场景（如单事实查询、纯后端），再进入步骤 1 |
| 用户要求「写到 SKILL.md 里最保险」 | 说明事实会随上游发布漂移；改为外链 + 版本锚，正文只留判据 |
| Skill 已有 200+ 行但大多是事实表 | 进入模式「压」：事实移到 references/外链，正文留判据与流程 |
| 用户要求保证效果 | 给对照方法而非承诺；无对照记录时明确标注「未对照」 |
| 用户要求直接安装到宿主 | 只给官方安装命令与来源，不代为安装 |

## 10. 关键参考

| 参考 | 路径 | 何时查阅 |
|---|---|---|
| 知识包（60 条事实 + 4 洞察 + 模式卡） | `docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/index.md` | 需要核对官方原文口径或版本时 |
| 模式卡：六步、七反模式、四问检验、迁移表 | `docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/06-skill-authoring-restraint.md` | 做「审/压/测」需要完整判据时 |
| 四层口径与版本漂移 | `docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/07-boundaries-and-verification.md` | 判断某条说法是哪一层证据时 |
| 方法论编排 | 同级 `seven-concepts-cmd/SKILL.md` | 任务涉及完整 R→I→E→V→C 编排时 |

## 11. 变更记录

| 版本 | 日期 | 变更 |
|---|---|---|
| 1.0.0 | 2026-12-15 | 初始版本：从知识包 `gemini-official-skills-wiki` 萃取六步写法、四模式决策树、7 条 Gotchas、7 项安全清单；成熟度 L1（单案例模式待验证） |
