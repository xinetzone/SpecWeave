---
id: "gemini-official-skills-wiki-verification"
type: Reference
title: "P0 核验报告：文章 17 项声明逐条对照官方仓库与接口"
category: "ai"
tags: ["Gemini Skills", "verification", "fact-check", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
stale_after: "2027-03-15"
status: "verified"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
source: "https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ | https://github.com/google-gemini/demolab | https://github.com/google-gemini/gemini-skills | https://github.com/GoogleChrome/modern-web-guidance"
summary: "把公众号文章的 17 项可核验声明逐条对照官方 README、SKILL.md 与 GitHub API：通过 10、有条件通过 4、单源 3；另记录 4 组版本漂移与 3 项计数复核。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/references/verification.toml"
---

# P0 核验报告

> 四档结论：**通过**（官方仓库/API 有直接一致证据）、**有条件通过**（方向成立，但文章省略了限定词、范围或时点）、**单源**（只有作者自述，未能独立复现）、**未核验**（超出公开材料）。核验时点 2026-12-15。

## 1. 文章 17 项声明核验

| # | 文章声明 | 结论 | 证据 |
|---|---|---|---|
| V-01 | 4 个 Skill 的仓库归属：前端设计/deep-research 在 demolab，modern-web-guidance 在 GoogleChrome，gemini-api-dev 在 gemini-skills | **通过** | F-037、F-046、F-050、F-049 |
| V-02 | Star 数 5113 / 29593 / 5148 | **通过**（时点读数） | F-058：采集时点为 7,796 / 30,697 / 5,338，三仓均上升；GitHub API 无按日回溯 |
| V-03 | gemini-frontend-design 盲测偏好率 67% / 75% | **通过** | F-040 原文两个百分比与口径一致 |
| V-04 | deep-research 盲测「超过 90% 评审更喜欢」 | **通过** | F-039 原文 "more than 90% of the time" |
| V-05 | deep-research 的 `SKILL.md` 21 行、正文 5 条规则 | **通过** | F-041 实测 21 行、5 条编号规则 |
| V-06 | gemini-api-dev 准确率 96%（Gemini 3.1 Pro） | **有条件通过** | F-046：README 同时写 87%（Gemini 3 Flash）与 96%（Gemini 3.1 Pro）；文章只引后者，未注来源是 README 转述官方博客 |
| V-07 | modern-web-guidance 收录 280 项特性、210 份指南 | **有条件通过**（时点正确，现已漂移） | F-051：2026-12-07 v1.0.4 的 README 为 280/210；2026-12-15 为 284/212 |
| V-08 | 常驻上下文只有约 205 Token | **有条件通过** | F-052：205 tokens 是 README「Available Skill Packs」给该 Skill Pack 的标称值（对应常驻描述层）；同名 `SKILL.md` 本体 83 行 / 8,956 字节。把 205 说成「整个 SKILL.md」会误导 |
| V-09 | 229 个任务上 55%→98% / 54%→93% / 49%→85% | **通过**（对应旧快照） | F-053：与 v1.0.4 评测表三行一致；当前 README 已增 Dec 9 行（57%→97%、55%→92%） |
| V-10 | Node.js 22+、首次联网拉包、默认匿名遥测、`--telemetry=false`、`claude-plugins-official` 停在 v0.0.194 | **通过** | F-054、F-055 |
| V-11 | gemini-api-dev 的「知识过时」声明、禁用 1.5/2.0/2.5、SDK 版本、50+ 在线文档链接 | **通过** | F-047：实测 67 个唯一 URL（「50 多篇」成立）；禁用清单与 SDK 版本逐条对上 |
| V-12 | Interactions 默认服务端保存、合规时设 `store=False` | **通过**（文章未提副作用） | F-048：`store=False` 会禁用 `previous_interaction_id` 与 `background=True`，付费层保留 55 天、免费层 1 天 |
| V-13 | Antigravity 默认内置 gemini-skills | **通过** | F-049：README 写明随 Antigravity 捆绑，并列菜单路径 |
| V-14 | 装 Skill 后「最后一步是强制做整页视觉验收」，截首屏/滚动/390×844 | **有条件通过** | F-045：SKILL.md 第 5 节写 "When browser or screenshot tools are available... capture both desktop ... and `390x844` mobile views"，无「强制」字样 |
| V-15 | 「gemini-frontend-design 会自动调用 Nano Banana（2）生图」并引用 "Nano Banana 2: Used by the generative image tool..." | **单源／未核验** | F-057：三个官方仓库均检索不到该英文句与「调用 Nano Banana」规范；F-044 只写「存在生图工具（如 `generate_image`）时生成，没有则用内联 SVG/CSS/Canvas」 |
| V-16 | 作者四组实测数字（3 个 Sub-agent、61 vs 46 链接、8 vs 14 分钟、20 万 vs 28 万 Token、9 vs 27 次检索、3 分半→8 分钟、8.5 万→18 万 Token、38 项规则、7 次指南、8 张配图） | **单源** | F-030～F-036 均为作者自述观察，无复现脚本、无日志、无第三方复测 |
| V-17 | 「实测中它停掉了一个卡住的 Sub-agent」 | **单源**（方向与规则一致） | F-042 规则 4 写 "cancel the stalled worker and move on"；F-033 为作者观察 |

## 2. 计数自证

| 断言 | 值 | 复核方式 | 结果 |
|---|---|---|---|
| 编号事实 | 60 | `references/facts.md` 中 `^\| F-\d{3} \|` 行数（29 + 7 + 24） | 一致 |
| A 组页面事实 | 29 | F-001～F-029 | 一致 |
| B 组作者主张 | 7 | F-030～F-036 | 一致 |
| C 组外部核验事实 | 24 | F-037～F-060 | 一致 |
| 信源 | 7 | `references/source-manifest.md` 中 `^\| S\d{2} \|` 行数 | 一致 |
| 核验条目 | 17 | 本节表格行数（通过 10 / 有条件 4 / 单源 3） | 一致 |
| 4 个 Skill | 4 | 文章点名 4 个；demolab README 实收 3 个（多出 `nano-banana-parallax`） | 一致（另有新增） |

## 3. 文章没有说、但官方材料里有的关键限定

| 项 | 官方原文口径 | 影响 |
|---|---|---|
| demolab 还有一个 Skill | `nano-banana-parallax`（2026-12-08 新增，面向 Nano Banana 3 的原生透明度与 2.5D 视差站） | 文章 12-08 发稿时「4 个」是选讲，不是 demolab 全部 |
| deep-research 的触发边界 | description 写 "Do not use for simple factual lookups" | 文章建议「简单事实查询不要用」与官方一致，但文章归因于耗时，官方写在触发层 |
| deep-research 预算与上限 | 3–5 个子问题、慢模型 2–3 个、每子代理 8–12 次步骤 | 文章只提「3 个 Sub-agent」，那是实测观察不是固定值 |
| gemini-api-dev 的 `v1beta` 分流 | Managed Agents、Decisions、TTS、Genie 4 等需 `http_options={"api_version": "v1beta"}`；漏设 TTS 会 400 | 文章未提，但这是实际接入最常见的坑 |
| modern-web-guidance 的 legacy-scan 覆盖 | README 注明 legacy-scan 仅覆盖约 20% 指南语料 | 文章「扫出 1 处」不等于「其余 99% 无旧写法」 |
| 两仓免责声明 | demolab 与 gemini-skills 均写 "not an officially supported Google product" | 「官方点名」是媒体措辞；仓库是团队开源，不是受支持产品 |

## 4. 版本漂移记录（引用前必须带日期）

| 面 | 文章时点（2026-12-08） | 采集时点（2026-12-15） | 来源 |
|---|---|---|---|
| modern-web-guidance 特性/用例 | 280 / 210（v1.0.4） | 284 / 212（v1.0.5） | F-051 |
| modern-web-guidance 评测表 | Dec 6 行：55%→98%、54%→93%；Nov 20：49%→85% | 新增 Dec 9 行：57%→97%、55%→92% | F-053 |
| demolab 收录 Skill 数 | 文章讲 2 个（实际 README 收 3 个） | 3 个（含 `nano-banana-parallax`） | F-037 |
| gemini-skills 版本 | 文章未写版本 | v2.11.0（2026-12-10） | F-049 |
| 三仓 Star | 5113 / 29593 / 5148 | 7796 / 30697 / 5338 | F-058 |

## 5. 结论

- 文章作为「线索与体验记」可靠：它点名的 4 个 Skill、归属仓库、主要评测数字与安装命令基本都能在官方仓库对上。
- 文章的**弱项在归因与限定**：把宿主运行时的生图工具说明写成 Skill 规范（V-15）、把「可用时做」写成「强制」（V-14）、引用评测只取最好的一个模型（V-06）、把 Skill Pack 标称 205 tokens 写成「常驻 SKILL.md 只有 205 Token」（V-08）。
- **数字必须带日期**：官方 README 在一次版本发布（v1.0.4→v1.0.5）内就会改特性数与评测行。
