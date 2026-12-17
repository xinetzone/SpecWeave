---
type: Report
id: "retro-20261216-vendor-case-claim-audit"
title: "从「120 人月到 8 人月」到 flagged：厂商案例成效分层核验的固定链路复盘"
scenario: knowledge
methodology: "固定链路 R→I→K→P→M"
session: sc-20261216-vendor-case-claim-audit
scope: project
status: archived
topic: vendor-case-claim-audit
source: "事件：对微信公众号「秒悟Meoo」2026-12-08 公开客户案例文执行知识沉淀，产出 OKF 知识包、Skills 与模式；随后承接并行会话在途产物完成核验、补登与分类型原子提交并推送。任务：以固定链路 R→I→K→P→M 全面复盘该实践，产出事实台账、洞察四元组、可复用 Skill、本报告与模式。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-vendor-case-claim-audit-20261216.toml"
---

# 从「120 人月到 8 人月」到 flagged：厂商案例成效分层核验的固定链路复盘

## 执行摘要

本报告用固定链路 **R→I→K→P→M** 复盘 2026-12-16 的完整实践：从一篇厂商客户案例文出发，产出 OKF v0.2 知识包（`status: flagged`）、原生 Skill 与模式，并在共享工作树中核验并行会话在途产物、补登漏项、分类型提交并推送双远端。

关键计数：**24 条事实**（F-001–F-024）、**4 条四元组洞察**（I-1–I-4）、**1 个可复用 Skill**（`vendor-case-claim-audit`，v1.0.0，L1）、**1 篇模式**（`vendor-case-claim-tiering`，L1-draft）、本报告 1 篇。

> **核心结论**：厂商案例里最抢眼的成效数字往往是最弱的一环。可迁移的不是标题数字，而是**分层后可复核的机制**：页面事实与作者主张分开、平台能力与案例成效分开、成效数字经「口径—来源—对齐」三查后分级引用，缺独立出处即标 `flagged` 且不接盘。

## 1. R 阶段：事实台账（24 条）

| 编号 | 事实 |
|---|---|
| F-001 | 源文 URL `https://mp.weixin.qq.com/s/HMdxffs8Eg58cw74inxcrw`，标题《从 120 人月到 8 人月 ，Meoo 赋能软件交付新效率!》，账号「秒悟Meoo」，2026-12-08 18:36（`ct=1796726183`） |
| F-002 | 2026-12-16 以浏览器 UA 直取，HTTP 200，正文 1,747 字符 / 29 段 / 10 图；无登录墙、验证码或付费墙 |
| F-003 | 知识包落盘于 `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-software-delivery-case/`，共 15 个文件（index / log / insights / patterns + concepts 6 篇 + concepts/index + references 3 篇 + references/index） |
| F-004 | 登记 12 个信源 S1–S12；F-001–F-010 为页面事实（10 条），F-011–F-046 为源文主张（36 条），合计 46 条编号事实 |
| F-005 | 18 项 P0 核验结果为 10 ✅ / 7 ⚠️ / 1 ❌；唯一 ❌ 为核心成效数字无独立出处 |
| F-006 | 知识包 `status: flagged`，`stale_after: 2027-06-08` |
| F-007 | 5 条四元组洞察 I1–I5、12 条构造物 T-001–T-012、4 条脱平台迁移实践 M1–M4 |
| F-008 | 子模块提交 `fbd82b72`（24 文件，+1402/−22）：新增案例束并同步五级索引与 `okf-userdict.txt` |
| F-009 | 主仓提交 `5b6ea16ec`（9 文件，+351/−4）：新建 Skill `ai-delivery-team-slimming`（SKILL.md 170 行 + TOML + 三面登记）并导出复盘报告与伴生 TOML，同步子模块指针 |
| F-010 | 模式 `one-owner-project-delivery-unit` 入库：模式文档 203 行、伴生 TOML 24 行、三处索引与上游双文件回写；提交 `e3cbb83ef`（8 文件，+235/−3），子模块回写 `c6c56a82`（2 文件，+17/−2） |
| F-011 | 该模式质量门初始 79 分，经补「实施检查清单」「正例」等节后为 99/100（27 项通过）；`frontmatter.id` 告警修正为 `pattern-one-owner-project-delivery-unit`，TOML id 与总表 id 同步 |
| F-012 | 推送记录：子模块 origin `fbd82b72..c6c56a82`；主仓 origin 与 upstream `e3cbb83ef` |
| F-013 | 2026-12-16 09:22–09:27 并行会话在写非 GitHub 分发包产物；核验观察到文件 mtime 持续变化（SKILL.md 09:22:49，模式 md 09:24:23→09:27:26，模式 TOML 09:26:53） |
| F-014 | 并行会话的模式文档质量分由 64/100 变为 100/100；id 由 `bp-host-tiered-whitelist-dist-packaging` 改为 `pattern-host-tiered-whitelist-dist-packaging` 并与 TOML 对齐 |
| F-015 | 核验发现该模式漏登方法论模式库总表 `methodology-patterns/index.md`；经用户确认后由核验方补登一行 |
| F-016 | 技能质量门对 `non-github-dist-packaging` 得 100/100；`check-links.py` 在三个变更目录报告本地引用 338 条全部存在，`tools-automation` 另有 23 条既有 frontmatter 断链未改动 |
| F-017 | 提交拆为 3 笔：`330a4155a`（Skill 5 文件，+164/−2）、`bbc28ec74`（模式 5 文件，+128）、`463ed4ed0`（报告 3 文件，+114） |
| F-018 | 提交期间出现一次 `.git/index.lock` 冲突；等待 10 秒后复查 `git log` 与 `status`，重试提交成功 |
| F-019 | 推送至 origin（GitCode）与 upstream（GitHub）：`e3cbb83ef..463ed4ed0`；pre-push tree 规范序预检通过（46 对象 / 30 tree）；`ls-remote` 两端 `refs/heads/main` 均为 `463ed4ed0` |
| F-020 | 工作区在推送后 `git status --short` 输出为空 |
| F-021 | 本轮链路起点 HEAD 为 `463ed4ed0`，并确认内容敏感度为公开 |
| F-022 | 新 Skill `vendor-case-claim-audit` 质量门 `check-skill-quality.py --path .agents/skills/vendor-case-claim-audit --score --threshold 100` 为 100/100、32 项通过 |
| F-023 | 新 Skill 四处登记：`.agents/skills/README.md` 完整 Skill 99→100、`.agents/contract/capability-registry/02-skills.md` 99→100、`.agents/skills/CHANGELOG.md` 新增 v1.128、伴生 `.meta/toml/.agents/skills/vendor-case-claim-audit/SKILL.toml` |
| F-024 | 新模式 `vendor-case-claim-tiering` 质量门 `check-pattern-quality.py` 得 100/100、28 项通过；三处索引为 `research-knowledge/index.md` toctree、`research-knowledge/README.md` 表行、`methodology-patterns/index.md` 总表 |

## 2. I 阶段：洞察四元组（4 条）

### I-1 厂商案例最抢眼的成效数字可信度最低

- **陈述**：厂商客户案例中，可传播的成效数字与可迁移的机制不在同一处；前者最抢眼，却最常只有厂商/客户自述。
- **证据**：F-004、F-005、F-006（46 条事实中 36 条为源文主张；18 项 P0 核验唯一 ❌ 指向核心成效数字；整体 `status: flagged`）。
- **反常识**：标题数字越具体、倍数越惊人，越可能自标「粗估」且无独立出处；越像「成果」的数字越需要先被降级。
- **行动**：引用厂商案例前先做独立出处三查；缺出处则标 `flagged`，只把剥离平台前提后的机制当迁移候选。

### I-2 证据分层要落成可机械校验的结构才拦得住粗估数字

- **陈述**：把「谨慎引用」落成可枚举的编号事实、核验计数与状态字段后，结论强度才可复核。
- **证据**：F-004、F-005、F-006、F-007（46 条编号事实 + 18 项 P0 核验 + `status: flagged` + 12 条构造物）。
- **反常识**：口头提醒「注意口径」在不同执行者之间会漂移；结论上限取决于最弱的那条核验项，而不是最强的那条证据。
- **行动**：每篇外部案例建立编号台账与核验计数，引用结论先看「❌ 项有几条」，有一条即不下绝对结论。

### I-3 同源资产三形态不可合并，跨会话交付需按类型拆提交并同步共享索引

- **陈述**：一次实践沉淀出的 Skill（触发面）、模式（迁移面）、报告（溯源面）各有门禁与读者；跨会话交付时按类型拆提交、显式文件清单并补齐共享索引，引用与回滚粒度才成立。
- **证据**：F-008–F-010、F-015、F-017（三笔按类型拆分的提交；核验时发现总表漏登并补登）。
- **反常识**：把 Skill、模式、报告塞进同一笔提交看似省事，实则让每类产物的独立审阅与回滚失效；共享总表漏登不会被目录内检查发现，只会让读者出现盲区。
- **行动**：按产物类型拆原子提交、逐文件显式列出；共享索引登记缺失时先向用户确认再补，不代改作者正文。

### I-4 共享工作树承接他人产物必须「等写盘稳定→复跑门禁→重扫 log」

- **陈述**：并行会话仍在写盘时，首次快照与质量分不可信；提交前需要观察 mtime 稳定期、以最终文件复跑门禁，并在冲突重试前复查 `git log`/`status`。
- **证据**：F-013、F-014、F-016、F-018、F-019（文件在 09:22–09:27 持续变化；质量分 64→100；`index.lock` 冲突后延后重试成功）。
- **反常识**：门禁通过不等于对方写完；同一文件几分钟内可以同时改变 id、章节与质量分，抢在前面的提交会把半成品固化。
- **行动**：发现并行写入时延后提交并观察稳定期；重试前先查 `git log` 确认未被抢跑；提交后重扫描 `git status`。

## 3. K 阶段：可复用 Skill

- 新增原生 Skill `vendor-case-claim-audit`（v1.0.0，L1）：[SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/vendor-case-claim-audit/SKILL.md)
- 五步流程：锁页面事实 → 作者主张逐条编号分层 → 平台能力与成效分开印证 → 成效数字「口径—来源—对齐」三查（缺独立出处则 `flagged`、不接盘）→ 剥离平台前提提取可迁移做法。
- 质量门：100/100（32 项通过）；四处登记完成（F-022、F-023）。
- 关联既有 Skill：[ai-delivery-team-slimming](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/ai-delivery-team-slimming/SKILL.md)（交付分工瘦身，复用本 Skill 的证据分级结论作为前提）。

## 4. P 阶段：本报告

- 落点：`docs/retrospective/reports/research/knowledge-content/retrospective-vendor-case-claim-audit-20261216.md`（公开）。
- 伴生 TOML：`.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-vendor-case-claim-audit-20261216.toml`。
- 同族口径：正文、本目录 `README.md` 表行与 `index.md` toctree 统一为「24事实/4洞察/1模式（L1-draft）/1技能」。

## 5. M 阶段：模式

- 新增模式 `vendor-case-claim-tiering`（案例成效分层核验，L1-draft）：[vendor-case-claim-tiering.md](../../../patterns/methodology-patterns/research-knowledge/vendor-case-claim-tiering.md)
- 伴生 TOML 与三处索引（`research-knowledge/index.md`、`research-knowledge/README.md`、`methodology-patterns/index.md`）同步。
- 质量门 100/100（28 项通过）；入库 V 门 4 视角 6 条意见全部关闭（见模式文档「沉淀与校验记录」）。

## 6. 质量门与验证

| 门 | 判据 | 结果 |
|---|---|---|
| G1 | 事实 ≥20 条、无因果词、可追溯、计数一致 | ✅ 24 条，编号连续 F-001–F-024 |
| G2 | 洞察 ≥3 条、四元组齐全、维度独立 | ✅ 4 条（I-1–I-4），各含证据/反常识/行动 |
| G3（K） | Skill 五要素、≤500 行、双门满分、四处登记 | ✅ 100/100、32 项通过、177 行；四处登记完成 |
| P 门 | 计数逐词一致、落点符合公开敏感度 | ✅ 见 §4 |
| G3（M） | 模式名称/触发/步骤/反模式/检验/迁移齐全 | ✅ 100/100、28 项通过、9 项检查清单、5 个近邻关系 |

## 7. 未验证项与后续行动

1. 本 Skill 与模式均为 **L1 单案例**（来源为平台方官方公众号客户案例，利益相关且数字粗估）；需第二个非同源厂商案例（白皮书或行业报告）复核后升级。
2. 知识包内 3 个 ⚠️ 需实机/实测核验的平台细节未在本链路重复验证，沿用知识包结论。
3. 新增产物尚未提交与推送，提交动作待用户另行授权。
