---
id: "gemini-official-skills-wiki-adversarial-review"
type: Reference
title: "V 对抗审查记录：四视角 12 条攻击与采纳／部分／驳回裁定"
category: "ai"
tags: ["Gemini Skills", "adversarial-review", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
stale_after: "2027-03-15"
status: "verified"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
source: "本包自审记录（session sc-20261215-gemini-official-skills-wiki）"
summary: "四视角（魔鬼代言人／新人／老板／未来）共 12 条攻击：采纳 10、部分采纳 1、驳回 1；逐条记录攻击点、裁定与落点修改。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/references/adversarial-review.toml"
---

# V 对抗审查记录

> 审查对象：本包写作完成后的全部产出（index、7 篇 concepts、5 篇 references、原生 Skill 草案）。V 门要求：四视角全覆盖、具体攻击 ≥5 条、至少采纳 2 条并修正。本次 12 条：**采纳 10 / 部分采纳 1 / 驳回 1**，无表演式客套。

## 1. 四视角攻击清单

| 编号 | 视角 | 攻击点 | 裁定 | 落到哪里 |
|---|---|---|---|---|
| A-01 | 🔴 魔鬼代言人 | 四个数字（67%/75%、>90%、87%/96%、55%→98%）全是厂商自评（vendor-run）的盲测/评测，不是独立第三方复现；直接说「有效」会把官方自评当定论 | **采纳** | 全文统一写「官方公开评测」；verification 第 1 节注明「厂商自评、无第三方复现」；06 的成熟度仍标 L1 |
| A-02 | 🔴 魔鬼代言人 | 把 deep-research 的 21 行、modern-web-guidance 的 205 tokens 当「克制」范本可能是选择性偏差：gemini-api-dev 637 行、gemini-frontend-design 245 行都不短 | **采纳** | 06 明确「短不是目标」：流程型 Skill（deep-research）极短，事实型 Skill（gemini-api-dev）必须带版本清单与外链；模式定义改为「常驻最小 + 事实外置」 |
| A-03 | 🔴 魔鬼代言人 | 作者实测的耗时翻倍（3 分半→8 分钟、8.5 万→18 万 Token）只是其个人环境与任务，不能推出普适成本 | **采纳** | B 组统一标 `author_claim` / 单源；I-3 的机制层标 `[单源假设]`；教程不把这组数字写成官方口径 |
| A-04 | 🟢 新人 | 没解释 Skill、SKILL.md、frontmatter、description、Sub-agent、宿主这些词，新读者第一步就卡住 | **采纳** | 00-overview 增加术语表（6 个词，每个一句）、并写「先读哪篇」的路径 |
| A-05 | 🟢 新人 | 安装命令散在各篇，`npx skills add`、`/plugin install`、`agy plugin install` 混在一起，不知道该用哪条 | **采纳** | 新增 01 安装与宿主矩阵页：按宿主分列命令、来源仓库与验证方式；05/04 只留各自专属补充 |
| A-06 | 🟢 新人 | 读者分不清哪些是文章说的、哪些是核验过的 | **采纳** | index 加「口径分层」图例（页面事实 / 作者实测 / 官方核验），每篇页首给一句话结论并标 F 编号 |
| A-07 | 🟠 老板 | 企业最关心合规：Interactions 默认存储会留数据 55 天，文章只说设 `store=False`，没说副作用 | **采纳** | 05 增「企业落点」：付费 55 天/免费 1 天、`store=False` 禁用 `previous_interaction_id` 与 `background=True`；04 增遥测收集字段与三种关闭方法 |
| A-08 | 🟠 老板 | 这些评测只覆盖 Gemini 4/Antigravity 等官方列出的组合；文章说「也能用于 Qoder/Pi Agent」，跨宿主效果没有数据 | **采纳** | 07 边界页增「适用边界」：评测组合清单、跨宿主未核验；01 在宿主矩阵里对非官方组合标「未核验」 |
| A-09 | 🟠 老板 | README 写 "not an officially supported Google product"，文章说「官方点名」，采购会误以为是受支持产品 | **采纳** | 07 增「官方措辞边界」：团队开源 + Apache-2.0 + 免责声明；verification 第 3 节已列 |
| A-10 | 🔵 未来 | 模型升级会内化这些规范，Skill 会不会消失？若消失，本包结论三年后是否变成笑话 | **部分采纳** | 采纳：06 增「保鲜机制」一节（Skill 从补知识退到锁流程/做评测）；不采纳「会消失」的断言——官方 README 仍把「脚本与评测」列为长期资产，只写为待观察 |
| A-11 | 🔵 未来 | 数字与版本类结论三个月大概率失效，stale_after 设太远会误导 | **采纳** | `stale_after: 2027-03-15`（三个月）写进全部 frontmatter；log 列四条重跑触发 |
| A-12 | 🔴 魔鬼代言人 | 应把 4 个 Skill 直接装进本机跑一遍、贴截图作为教程主体，才叫「全面学习」 | **驳回** | 本包定位为知识沉淀与写法解剖，不做未验证工具的安装演示；安装命令取自公开 README，实测属于复跑任务（log 已留入口）。此裁定也避免为演示改动本机环境与用户级目录 |

## 2. 采纳后的具体修正（逐条可复核）

1. **口径统一**（A-01/A-03/A-06）：index 增口径分层图例；所有评测数字带「官方公开评测」与日期；作者实测全部归 B 组。
2. **模式定义修正**（A-02）：06 增「两类 Skill」对比表（流程型 vs 事实型），并说明为什么一个 21 行、一个 637 行；模式名保留「克制式 Skill 写法」，但判据改为「常驻最小 + 事实外置」。
3. **宿主矩阵独立成页**（A-05）：新增 `01-install-and-host-matrix.md`，按 Antigravity / Claude Code / Cursor / Codex / 通用 skills CLI 列出命令。
4. **合规与成本补全**（A-07）：05 增「企业落点」小节；04 增「遥测与隐私」小节。
5. **边界补全**（A-08/A-09）：07 增「评测组合」「官方措辞」「许可」三张表。
6. **保鲜**（A-10/A-11）：06 增「保鲜机制」；每份 frontmatter 设 `stale_after`；log 列重跑触发。
7. **术语**（A-04）：00 增术语表。
8. **驳回记录**（A-12）：写入本页，避免后续会话误以为「没做实测是遗漏」。
