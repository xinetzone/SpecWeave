---
id: "hundred-x-prompt-source-manifest"
type: Reference
title: "100 倍提示词 信源清单（Source Manifest）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/hundred-x-prompt/references/source-manifest.toml"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: google-gemini4neon
    - id: google-antigravity-swarm
    - id: google-antigravity-docs
    - id: openai-codex-ultra
    - id: anthropic-fable52
    - id: poteto-prompt-digest
    - id: poteto-identity
    - id: max-woolf-100x
category: "ai"
tags: ["100倍提示词", "提示词工程", "模型路由", "独立验证", "OKF", "参考"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "信源登记：可访问来源、所有权信号、转述层级与采集边界"
---

# 100 倍提示词 信源清单（Source Manifest）

> 采集协议：wechat-public-okf（公开文章 → OKF）的 R 阶段。本页登记可访问来源、所有权信号、转述层级与采集边界。

## 采集信息

| 项 | 值 |
|----|----|
| 采集会话 | `sc-20261215-hundred-x-prompt` |
| 触发来源 | 用户指定 `mp.weixin.qq.com` 文章 URL |
| 采集方式 | `defuddle parse --md`（正文）+ 页面内嵌 `create_time` 时间戳还原（发布时间）+ 关键词检索取证（外部核验） |
| 采集时间 | 2026-12-15（Asia/Shanghai） |
| 内容敏感度 | 公开（Public）→ 根 `docs/knowledge/` |
| 方法论编排 | seven-concepts-cmd 场景 4（知识沉淀）：R → I → E → V → C |

## 转述层级（本包最关键的采集事实）

| 层 | 载体 | 时间 | 性质 |
|----|------|------|------|
| L1 一手 | `@poteto` 在 X 的原始推文（被中文圈称「土豆姐」） | 原文推文未直读 | 一手（原始主张） |
| L2 二手 | 第三方整理的 `@poteto` 提示词清单（含英文原句） | 2026-11-29 后持续增补 | 二手转述，保留英文原句 |
| L3 三手 | 微信公众号「数字生命卡兹克」《分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍。》 | 2026-12-08 07:56（北京） | 三手评论（中文再组织 + 作者自身实践） |
| L4 教程 | 本知识包 | 2026-12-15 | 回到 L2 英文原句 + 厂商官方文档逐条核验后重写 |

**采集纪律**：不按 L3 复述。L3 的每一处断言先登记为事实，再按「能核验就核验、不能核验就标单源」处理；L3 独有的组织框架（「大优化时代」「三模型分工」）一律标为 L3 作者观点，不升级为行业事实。

## 来源登记表

| source_id | URL | 标题/身份 | 账号/归属 | 所有权信号 | 可达性 | status |
|-----------|-----|-----------|-----------|-----------|--------|--------|
| `wechat-article` | https://mp.weixin.qq.com/s/1Ba9eTDe6_FeLZMoarSNqQ | 《分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍。》 | 微信公众号「数字生命卡兹克」，2026-12-08 07:56（北京） | 页面元数据 `og:article:author`、内嵌 `create_time=1796687760`、文末署名「卡兹克、tashi」 | 公开读取，无登录/验证码/邀请码/code 参数 | collected |
| `google-gemini4neon` | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ | 《Introducing Gemini 4 Neon》官方发布文（last updated 2026-11-23） | Google 官方博客 | 官博域名与署名架构师；含具体榜单与定价口径 | 公开读取 | collected |
| `google-antigravity-swarm` | https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/ · https://antigravity.google/docs/changelog/ | Antigravity `/swarm` 官方发布文与 changelog（preview） | Google Antigravity 官方 | 官博域名 + changelog 明确标注 preview 与调用形态 | 公开读取 | collected |
| `google-antigravity-docs` | https://antigravity.google/docs/ide/overview/ | Antigravity IDE overview：agent 与并行 subagents | Google Antigravity 官方文档 | 官方 docs 域名 | 公开读取 | collected |
| `openai-codex-ultra` | https://apidog.com/blog/gpt-5-6-codex/ · https://codex.danielvaughan.com/2026/07/24/codex-cli-ultra-mode-trade-off-reasoning-budgets-subagent-cost-task-routing/ | Codex Ultra 模式的第三方说明与实测汇总 | 第三方技术站 | 引述官方 Terminal-Bench 数字，但非 OpenAI 官方页直读 | 公开读取 | partial |
| `anthropic-fable52` | https://platform.claude.com/docs/en/models/fable-5-2/overview · https://www.anthropic.com/claude/fable | Claude Fable 5.2 官方模型文档与产品页 | Anthropic 官方 | 官方 docs 与产品页；含上下文/输出/思考模式口径 | 公开读取 | collected |
| `poteto-prompt-digest` | https://sangmu.me/notes/poteto-prompts/ | `@poteto` 提示词与用法整理（保留英文原句） | 第三方个人笔记 | 逐条引用英文原文并标注增补日期 | 公开读取 | partial |
| `poteto-identity` | https://www.woshipm.com/ai/6507272.html · https://taeho.io/en/reading/cursor-s-lauren-tan-on-trusting-and-verifying-ai-agents_26300 | 土豆姐身份的两份互斥报道 | 人人都是产品经理 / 第三方视频笔记 | 两份来源对同一 `@poteto` 给出不同任职 | 公开读取 | **conflict** |
| `max-woolf-100x` | https://hub.baai.ac.cn/view/42767 | Max Woolf 的 100 倍代码性能提示词实验转述 | 智源社区（转述自个人博客） | 转述文，原始博客未直读 | 公开读取 | single-source/flagged |

## 交叉确认方式

- **`/swarm` 的存在与形态**：`google-antigravity-swarm`（官博 + changelog）与 `google-antigravity-docs`（IDE overview 的「并行 subagents」）两份官方来源一致 ⇒ 判定功能存在，可引。
- **`/swarm` 的设计动因**：官方表述为「任务超出单会话」，而 L3 表述为「弥补 Gemini 粗心」 ⇒ **判定 L3 为作者观点**（F-027 / V-04），不升级为官方动因。
- **Codex Ultra**：三份第三方来源对「并行子 agent / 4 agent / 从 Plus 起 / Terminal-Bench 2.1 88.8%→91.9%」口径一致，但均非 OpenAI 官方页直读 ⇒ 标 `partial`，且 token 倍数只给区间不给定值。
- **Claude Fable 5.2**：官方 docs 与产品页一致（Mythos 级、100 万上下文、自适应思考）⇒ 判定成立。
- **`@poteto` 原句**：唯一来源为第三方整理，且保留英文原文 ⇒ 只引英文原句、不引中文再译；整条标 `partial`。
- **身份冲突**：两份来源互斥（Meta React Compiler 核心作者 → SpaceX/Grok Bot；vs. Cursor 工程师 Lauren Tan）⇒ **登记为 `conflict`，不裁决**，全包不据此下任何结论（V-05）。

## 采集边界与停步规则

1. **L3 正文只做事实登记与原创改写，不做全文镜像**；L3 的修辞化段落（如「一锤子」「屎山」「化生同意仙人」）不入本包正文，仅在解释作者语气时作短引。
2. 不绕过登录、验证码、邀请码或访问控制；本包全部来源均为无门槛公开页。
3. **L1 原始推文未直读**：X 平台需登录态，本包不尝试绕过 ⇒ `@poteto` 原句一律标注来自第三方整理（F-057 / V-08）。
4. 文章**未提供发布日期字段**，本包改用页面内嵌 `create_time` 时间戳换算（1796687760 → 2026-12-08 07:56 北京），并在 facts 中标明取数方式。
5. **未执行任何实机复现**：本包不含对原文 100 倍/1500 倍/2 至 3 倍等数字的独立测量，全部按「自述、无基线」处理。
6. 原文 12 张截图中的具体数字不复刻；仅登记截图的**存在与所述量级**。

## 关联文档

- [facts.md](facts.md) — 连续编号事实台账（F-001~F-062）
- [verification.md](verification.md) — P0 核验与冲突/单源清单
- [knowledge-map.md](knowledge-map.md) — 三层知识地图、机制假设与四元组洞察
