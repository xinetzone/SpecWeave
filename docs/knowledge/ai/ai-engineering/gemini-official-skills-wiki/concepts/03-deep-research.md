---
id: "gemini-official-skills-wiki-03-deep-research"
type: Concept
title: "03 deep-research：21 行 5 条规则，价值在「预算」与「止损」"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/03-deep-research.toml"
status: "draft"
stale_after: "2027-03-15"
generated: "2026-12-15"
source: "https://github.com/google-gemini/demolab | https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ"
sources:
    - id: github-demolab
    - id: wechat-article
category: "ai"
tags: ["Gemini Skills", "deep-research", "调研", "Sub-agent", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
summary: "deep-research 的 5 条规则逐条解读（定范围／并行／一手来源／止损／综合格式），与作者实测声称的对照，以及成本与不适用场景。"
---

# 03 deep-research

> **一句话**：21 行、5 条规则、不含任何资料——它是一份**调度协议**：把宽问题拆成 3–5 个不重叠子问题、每个子代理最多 8–12 次工具步骤、大部分交卷就砍掉卡住的那个、最后按固定格式交付。**它不是知识，是预算与止损规则**。

- 归属：`google-gemini/demolab`（Apache-2.0）｜`skills/deep-research/SKILL.md`（21 行、2,200 字节，F-041）
- 官方评测口径：Gemini 4 上「hundreds of blind evaluations」，评审偏好装 Skill 的产出「more than 90% of the time」（F-039，厂商自评）
- 触发边界：description 明写 **"Do not use for simple factual lookups"**（F-042）

## 1. 五条规则逐条读懂

| # | 规则 | 关键参数 | 为什么放在这里 |
|---|---|---|---|
| 1 | **定方向**（Orient first） | 只有真歧义才追问；不熟领域先做 1 次快速检索；窄问题/单事实直接答或 ≤2 个子代理；宽问题拆 **3–5 个不重叠子问题**；慢模型或高思考模型封顶 **2–3 个** | 防止「一上来开 10 个子代理」的 token 爆炸；也给简单问题留退路 |
| 2 | **并行取证**（Gather in parallel） | 并发 `research` 子代理；需要整页读/实时/登录页时用 `browser`；没有子代理工具就自己跑；每个给不同角度、时间范围、信源范围；**预算 8–12 次搜索或工具步骤** | 并行是提速，但每个子代理有硬预算，避免无限深挖 |
| 3 | **证据优先**（Keep evidence primary） | 要求子代理对照**一手来源**而非搜索摘要；关键数字保留**精确引文或原始输出**；预算打满时返回「已验证部分 + 剩余缺口」，不要循环重试 | 这是「报告可追溯」的来源；也防止子代理编数 |
| 4 | **补缺与止损**（Resolve gaps, avoid straggler stalls） | 结果**先到先读**；多数完成而某个卡住 → **取消它**继续；只有重要缺口才补一轮定向检索；只有高风险/重数据报告才新起验证子代理 | 文章最喜欢的「止损」规则；防止一个慢网页拖垮整个任务 |
| 5 | **综合交付**（Synthesize） | 写到会话指定的 Artifact 目录（没有就直接回复）；**Simplified Technical English**；行内可点引用；**两句顶层摘要**；信源冲突或数据缺失时单列 **Unresolved** 节；写文件时聊天区只留短指针 | 交付格式固定，读者能分辨「已证」与「未证」 |

## 2. 文章实测声称 vs 官方规则

| 文章说法 | 官方规则原文 | 判定 |
|---|---|---|
| 装了 Skill 同时起 3 个 `research` 子代理（F-013） | 「broad → 3 to 5 non-overlapping sub-questions；cap at 2 to 3 on slow or high-thinking models」 | 作者观察值落在规则区间内；**不是固定值** |
| 「61 条官方一手链接 vs 46 条」、发现 512K vs 1M 文档矛盾（F-014） | 规则要求一手来源、精确引文、Unresolved 节 | **作者自述**，无日志不可复核；但方向与规则一致 |
| 8 分多钟 / 20 万 Token vs 14 分钟 / 28 万 Token（F-032） | — | **作者自述**（单源）；可作「成本不低」的定性提示，不能当官方数据 |
| 实测停掉一个卡住的子代理（F-033） | 「cancel the stalled worker and move on」 | 方向一致，**单源** |

## 3. 适合与不适合（官方写的边界）

- **适合**：宽泛综述、多角度调查、穷尽式对比、技术选型前的资料收集（F-042 description）。
- **不适合**：简单事实查询（官方明写）；需要实时登录页深度交互（此时用 `browser` 子代理，但仍有预算）；单来源就能回答的问题。
- **别混淆**：API 侧还有 `deep-research-preview-04-2026` 与 `deep-research-max-preview-04-2026` 两个托管 Agent（F-059）——那是云端服务；本 Skill 在你本地的宿主里跑，**要求宿主支持并发 Sub-agent**（Antigravity、Claude Code、Codex；不支持的宿主退回单线程，F-016）。

## 4. 可以拿走的三件事

1. **给每个子任务设硬预算**（8–12 步），打满就返回「已证 + 缺口」，而不是继续重试。
2. **止损规则前置**：多数完成即取消拖后腿的 worker，只补一轮定向检索。
3. **交付格式固定**：两句摘要 + 行内引用 + Unresolved 节；让「不确定」有地方可写。

这三条已写进 [06 模式](06-skill-authoring-restraint.md)；原文措辞以 S02 为准。反模式：不开预算、不收尾、不写未解决项、拿它查单事实。
