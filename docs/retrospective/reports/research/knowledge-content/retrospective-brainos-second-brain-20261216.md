---
type: Report
id: "retro-20261216-brainos-second-brain-wiki"
title: "黄有璨 BrainOS「1 号位第二大脑」开源的知识沉淀复盘：四层基座、协议中枢四机制与归属原话三把锁"
scenario: knowledge
methodology: "seven-concepts R→I→E→V→C"
session: sc-20261216-brainos-second-brain
scope: project
status: archived
topic: brainos-second-brain
date: "2026-12-16"
source: "事件：对微信公众号「黄有璨」2026-12-16 公开开源公告文《我的“1号位第二大脑”系统，正式开源》执行「全面学习+洞察」任务；采集 1 篇微信公告文 + 1 个 GitHub 开源仓库（README/docs/templates/prompts）+ 1 份 GitHub API 元数据快照 + 1 条不可达内链（not-collected），落盘为 OKF v0.2 知识包（57 条编号事实、20 项 P0 核验 9✅10⚠️1❌、5 条四元组洞察、12 条构造物、6 篇概念教程 + 3 篇 reference + 洞察/模式/日志），并萃取原生 Skill local-first-context-vault。任务：以七概念方法论编排执行 R→I→E→V→C、导出本报告。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-brainos-second-brain-20261216.toml"
---

# 黄有璨 BrainOS「1 号位第二大脑」开源的知识沉淀复盘：四层基座、协议中枢四机制与归属原话三把锁

## 执行摘要

任务范围：从用户给出的一篇微信公众号公开开源公告文（`https://mp.weixin.qq.com/s/60UvT8itPIjY69lVUJ2-qg`，标题《我的“1号位第二大脑”系统，正式开源》，2026-12-16 13:54，账号「黄有璨」原创）出发，到 OKF v0.2 知识包 `projects/awesome-okf-xs/doc/bundles/jishu/ai/practice/brainos-second-brain/`（16 个文件）落盘，到萃取原生 Skill `local-first-context-vault` 并完成四处登记与用户级联接，再到导出本报告的完整闭环。

本次产出 **57 条编号事实**（页面事实 12 / 源文主张 45）、**20 项 P0 核验（9 ✅ / 10 ⚠️ / 1 ❌）**、**5 条四元组洞察（I1–I5）**、**12 条构造物（T-001–T-012）**、**4 条脱平台迁移实践（M1–M4）**、**1 个可复用模式「上下文资产基座」**、**1 个原生 Skill（v1.0.0，质量门 100/100）**。

> **核心结论**：这篇公告最容易被复述的是「黄有璨把第二大脑开源了」，最值得拿走的却是三件被源文轻描淡写的事——① **基座不是存知识，是「AI 调用前的契约」**：四层架构里 1.0 只开源下三层（原始素材层 + 核心底座 + 协议中枢），上层应用工作流按需外挂（F-030、F-031）；七个一级空间中 `01-核心中枢`、`02-战略库` 默认只读，`03-知识卡片库` 受控写入，`AGENTS.md` 规定每次任务与各场景的固定读取顺序（`S2`，T-002、T-010）；② **防胡编靠字段与门禁，不靠提示词自觉**：归属四分法（自己/引自他人/推自他人/他人）+ 逐字原话锁 `🔒` + 三级隐私（public/internal/private）+ G1–G8 确定性门禁 + 2 分钟人审拍板（F-038、F-039；`S2`，T-004–T-007）；③ **1.0 是纯 Markdown 基座，不是开箱自动化**：仓库 README 明写当前公开的是纯 Markdown 通用基座，Go 单二进制内核 + Web 控制台 + MCP「正在独立研发打磨中」，而文章里最诱人的「每天自动整理群聊/私聊/AI 工作记录」「每月自动做两门课」属于路线图与上层工作流（F-022、F-028、F-053、F-054，核验项 11 ⚠️）。反过来，全文唯一无法核验的 ❌ 项是「知识卡规则省至少一半维护时间、放大 3–5 倍价值」（F-037，无对照组）；「8 页 PDF 手册」文章说加企微领取，仓库 `docs/BrainOS-本地上手操作手册.pdf` 已可直接下载（核验项 14 ⚠️）——所以本束 `status: flagged`。

> **为什么必须区分「仓库文档印证」与「作者自述/路线图」？** 四层架构、七空间读写边界、归属四分法、隐私三级、G1–G8、六类卡片与三阶喂料能在 `S2` 仓库文件逐条回查；「省一半维护时间」「5 分钟搭看板」「每天自动整理」只有作者口径或路线图设计（且 `S2`/`S3` 与 `S1` 同作者，不构成独立第三方证据）。混为一谈就会把设计稿当成已交付能力、把自述数字当成行业基准。

方法论链路：场景 4 知识沉淀（「全面学习+洞察」+「生成 OKF Wiki 教程」+「萃取可复用 Skill」+「导出报告」），链路 `R → I → E → V → C`，`depth=standard`。

> 本报告所有数字均为 **2026-12-16 现跑快照**。源文事实冻结在采集时点（`stale_after` 2027-06-15）；GitHub 元数据（stars/forks）仅代表当日快照。

---

## 1. 客观事实清单（R 阶段）

> 全部为可复核的客观陈述。完整台账见知识包 [references/source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/practice/brainos-second-brain/references/source-ledger.md)。

| 类型 | 条数 | 编号区间 | 含义 |
|---|---|---|---|
| `page_fact` | 12 | F-001–F-012 | 标题、账号「黄有璨」原创、时间 2026-12-16 13:54（`ct=1797400448`）、URL、体量（7,822 字符含图标记 / 5,714 剔除图标记 / 137 段 / 12 图 = 10 PNG + 1 GIF + 1 JPEG 二维码）、六节+10 个标题行+署名结构、唯一外链为 GitHub 仓库、1 条内链上一篇微信文章、文末引导加企微领 8 页 PDF 手册与社群、无代码块无量化实测、内链返回「名誉保护投诉指引」页不可达（F-011） |
| `author_claim` | 45 | F-013–F-057 | 01 关于开源 7 条（F-013–F-019）+ 02 五条体感 10 条（F-020–F-029）+ 03 BrainOS 1.0 四层架构与协议中枢四机制 16 条（F-030–F-045）+ 04 上手五步与看板 3 条（F-046–F-048）+ 05 新思考两个分水岭 4 条（F-049–F-052）+ 06 版本形态与社群开源 5 条（F-053–F-057） |
| **合计** | **57** | F-001–F-057 | 源文为主源；架构/门禁/上手链经 `S2` GitHub 仓库文档交叉印证；仓库公开性与 Apache-2.0 经 `S3` API 核验 |

**信源清单**：`S1` 源文（微信公众号「黄有璨」公告，原创）；`S2` GitHub 仓库 youcan-huang/brainos（README.md、docs/QUICKSTART.md、docs/architecture.md、docs/web-console-spec.md、docs/mcp-rest-contract.md、templates/card-schema-spec.md、templates/empty-vault/AGENTS.md、prompts/01、05 含 JSON、06、LICENSE/NOTICE 等）；`S3` GitHub API 元数据快照（Apache-2.0、created 2026-12-15T11:32:19Z、pushed 2026-12-15T23:56:52Z、stars 10、forks 8、open issues 1、main）；`S4` 上一篇微信文章内链 `_2kC-fXw7UjneZSrsC9CVQ`（返回投诉指引页，`ct=1606465434`，`not-collected`）。注意：`S1`、`S2`、`S3` 同属作者/同一仓库口径，**不构成独立第三方**；**不设 `examples/`**（仓库无可独立运行的代码，输出依赖本地 AI 宿主执行提示词，见 [references/knowledge-map.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/practice/brainos-second-brain/references/knowledge-map.md) §5）。

**P0 核验**（完整表见 [references/verification.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/practice/brainos-second-brain/references/verification.md)）：**9 ✅ / 10 ⚠️ / 1 ❌ = 20 项**
- ✅（1–9）：仓库存在/公开、Apache-2.0、创建早于文章约 26h、定位一致、四层与开源下三层、归属四分法+原话🔒、隐私三级、G1–G8 齐全、六类卡+十类路由+字数底线；
- ⚠️（10–15、17–20）：每周体检条目数口径差（3 vs 4）、自动采集属路线图、100% 本地未来形态、数据本地性为设计声明、PDF 可直接下载与「加企微领取」并存、5 分钟看板未实测、Hermes/卡帕西 LLM WIKI 单源、上一篇不可达、作者履历单源、「GPT-6.3 发布」未核验；
- ❌（16）：「省一半维护时间、放大 3–5 倍价值」无对照组/无口径。

**二次复核（2026-12-16 · 完整本地克隆）**：在 GitHub `origin/main` 完整克隆（快照 `883f5064`，83 个文件）上补核首轮未展开的内容——`prompts/02–04` 的 P0–P16 提示词全集、`docs/mcp-rest-contract.md` 的 14 个标准 MCP/REST 接口、`docs/web-console-spec.md` 双皮肤六大视图、`demo-vault` 6 张示范卡与坏卡夹具；并用 pypdf 实测 PDF 手册为 **8 页（封面 + 七章）**。核验计数与评级**未变**（9 ✅ / 10 ⚠️ / 1 ❌），`status: flagged` 不变；补充事实记入知识包 `source-ledger` §5，F/T 编号未动。

---

## 2. 洞察（I 阶段）：5 条四元组（I1–I5）

> 理论根因在知识包 [insights.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/practice/brainos-second-brain/insights.md)，这里给压缩版（现象 → 机制 → 影响 → 建议）。

| # | 现象 | 机制根因（假设） | 影响 | 建议 |
|:--:|---|---|---|---|
| I1 | 知识库存了没人用、换 AI 就失忆 | 缺「AI 调用前的契约」：何时必读哪几份、按什么顺序、缺依据能否答 | 知识无法稳定进入输出 | 先定调用契约（启动顺序 + 3 行全局路由 + 01/02 只读 + L0–L3 效力分级） |
| I2 | AI 把他人的话写成「我认为」、摘要加引号冒充原话 | 归属/可信度未字段化，靠模型自觉必漂移 | 单次串台事故足以毁掉信任 | 归属四分法 + 原话🔒 + 隐私三级 + G6 硬拦 |
| I3 | 全自动入库会污染核心区，纯手工又荒废 | 清洗可自动、价值判断（认不认/是不是我的/能不能发）不可外包给模型 | 缺人审→污染，缺自动化→耗不起 | 候选区 + 2 分钟拍板 + 积压不自动作废；对外答疑 A/B/C 三档，C 档转人工 |
| I4 | 模型/宿主几个月一换，每换重讲一遍背景 | 上下文锁在某个 AI 产品，应用层绑定带来迁移成本 | 换工具即失忆，越依赖越被动 | 本地纯 Markdown 单真源 + 标准 `AGENTS.md`/`SKILL.md` 接口，宿主当可替换件 |
| I5 | 口喷两句能出 80 分，但稳定 90 分反复返工 | 80 分靠模型，90 分靠提前架通的标准/语料/规则/流程 | 纯人肉抽卡消耗自己算力注意力 | 先下三层基座、再外挂应用层；三阶喂料 + A/B 六维，绿灯后再全量迁 |

---

## 3. 萃取（E 阶段）

### 3.1 知识包构造物（T-001–T-012）

| 编号 | 构造物 | 落点 |
|---|---|---|
| T-001 | 四层架构与开源边界表（下三层覆盖 / 应用层外挂） | 00-overview、01-architecture-and-spaces |
| T-002 | 七个一级空间与读写边界表 | 01-architecture-and-spaces |
| T-003 | 三类资产（自我与判断 / 编译知识层 / 可复用 Skill 层）与目录落点 | 02-four-mechanisms |
| T-004 | 归属四分法 × 可信度三档 × 隐私三级矩阵 | 02-four-mechanisms、03-governance-and-provenance |
| T-005 | 十类切片路由 + 六类同构卡片 Schema/字数底线 | 03-governance-and-provenance |
| T-006 | G1–G8 确定性门禁清单 | 03-governance-and-provenance |
| T-007 | 唯一知识链路七步与 2 分钟人审拍板 | 02-four-mechanisms |
| T-008 | 双面去 AI 味三级词表（白名单 / 黑名单 / 名从主人） | 03-governance-and-provenance |
| T-009 | 三阶喂料路线 + A/B 六维验收表 | 04-adoption-and-validation |
| T-010 | 跨宿主统一调用协议（启动顺序 + 3 行全局路由 + 引用回执） | 02-four-mechanisms |
| T-011 | 每周 3 分钟体检清单（积压 / 认知留白 / 未核原话 / 检索缺口） | 04-adoption-and-validation |
| T-012 | 上手五步路线与本地看板可选路径 | 04-adoption-and-validation |

### 3.2 模式：「上下文资产基座」（L1-draft）

成熟度 L1-draft（单案例待验证）：`validation_count: 1`；架构、门禁、上手链可由 `S2` 逐条对照（核验 ✅ 9 项），成效无对照数据（核验项 16 ❌）、自动化在路线图（核验项 11 ⚠️）。

七步做法：① 定真源与形态（本地纯 Markdown 单真源、下三层先行）→ ② 分七空间并写死读写边界 → ③ 三类资产与六类同构卡片（字数底线）→ ④ 归属四分法/原话🔒/隐私三级三把锁 → ⑤ G1–G8 门禁 + 2 分钟人审闸 → ⑥ 跨宿主调用契约（启动顺序 + 3 行全局路由 + 引用回执）→ ⑦ 三阶喂料 + A/B 六维验收（②④⑤ 一票否决）+ 每周体检。

- 五条反模式：把收藏当知识（只进不出）/ 归属混写 / 免审全自动入库 / 绑定单一 AI 工具 / 一次性全量倒入旧库；
- 六条陷阱：把 1.0 基座当全套自动化、拿作者自述当基准、把文档声明当行为审计、未授权资料入库、把企微当唯一入口、体检条目口径差。

完整模式见知识包 [patterns.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/practice/brainos-second-brain/patterns.md)。

### 3.3 原生 Skill：`local-first-context-vault`（v1.0.0，质量门 100/100）

- 落点：[SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/local-first-context-vault/SKILL.md)（206 行）；七步流程 + 决策树 + 7 条检验标准 + 5 反模式 + 10 Gotchas + 8 类错误处理 + 15 项安全检查；
- 四处登记：`.agents/skills/README.md` 完整Skill 111→112、`.agents/contract/capability-registry/02-skills.md` 完整Skill 111→112、`.agents/skills/CHANGELOG.md` v1.140、`.meta/toml/.agents/skills/local-first-context-vault/SKILL.toml`；
- 验收：`check-skill-quality.py --verbose` → **100/100、PASS 32 项**；`check-skill-registration.py` → count_drift=0 / unregistered_native=0 / toml_missing_native=0 / changelog_missing=0；用户级联接 `~/.qoder/skills/local-first-context-vault` 已建并回读验证。

---

## 4. 对抗审查（V 阶段）

| # | 视角 | 攻击（质疑） | 裁决与落盘动作 |
|:--:|---|---|---|
| 1 | 魔鬼代言人 | 「仓库是作者自己的，README 印证不算独立证据」 | **采纳**：`S1`/`S2`/`S3` 同属作者/同仓库口径；`verification.md` 只把「仓库文件里确实这样写」记为 ✅，把成效、履历、自述数字一律 ⚠️/❌，并在信源说明写明「不构成独立第三方」 |
| 2 | 新人 | 「照着做就能每天自动整理？自动采集到底在不在 1.0？」 | **采纳**：核验项 11 ⚠️ 明确「自动采集/每日整理」对应路线图与设计规则，1.0 自述非程序化（F-053）；Skill S1/S7 与 Gotchas #1 写死「不把路线图当开箱功能」 |
| 3 | 老板 | 「『省一半时间、放大 3–5 倍价值』能写进汇报吗？」 | **采纳**：核验项 16 ❌ 标「不可核验、不得当基准」；报告与模式检验标准要求用自己的 A/B 六维做基线 |
| 4 | 未来 | 「半年后仓库发了程序化内核/改了 PDF 口径，这份束会不会误导？」 | **采纳**：写 `stale_after: 2027-06-15` + 复核触发条件（内核/MCP/Web 控制台公测、PDF 更新、上一篇恢复）；log.md 约定 F/T 续号不重排 |
| 5 | 未来 | 「3–5 倍价值的『卡片规则磨 1 年』若被当作方法论效果证据呢？」 | **部分采纳**：保留为作者自述并标 F-037；模式成熟度钉在 L1-draft（单案例待验证），不作效果承诺 |
| 6 | 魔鬼代言人 | 「隐私三级、G1–G8 这么细，是不是过度设计？」 | **采纳入边界**：文档如实呈现「仓库按此规范设计」，但标注为设计态、当前无运行代码可审计（核验项 13 ⚠️），由读者按自己场景取用 |

**采纳 5 条（1/2/3/4/6 全量或部分）+ 保持 1 条（5 保留但降级标注）**；修订落在 `verification.md`、`concepts/05`、`patterns.md`、Skill 硬约束与 Gotchas。

---

## 5. 质量门

| 门 | 命令 / 检查 | 结果 |
|---|---|---|
| G1 事实无因果词 | 源文编号连续 F-001–F-057（12 页面事实 + 45 作者主张）、T-001–T-012 | ✅ 通过 |
| G2 洞察四元组完整 | I1–I5 每条含现象/根因/影响/建议 | ✅ 通过 |
| G3 模式可迁移 | 七步 + 检验标准 + 5 反模式 + 6 陷阱 + 迁移验证 | ✅ 通过 |
| G4 行动项原子化 | 知识包 / Skill / 报告按层落盘，独立可验证 | ✅ 通过 |
| 束索引对账 | `check-bundles-index.py` | ✅ 9 域 / 65 组 / **789 束**，五面一致 |
| toctree 可达 | `check-toctrees.py` | ✅ 已补 `jishu/ai/practice/index.md` 导航与 toctree（首轮报「未收录/不可达」→ 修复后通过） |
| 规模基线 | `check-asset-baseline.py` | ✅ 残差 +0、HEAD 口径一致 |
| Skill 质量门 | `check-skill-quality.py --path .agents/skills/local-first-context-vault --verbose` | ✅ **100/100，PASS 32 项** |
| Skill 登记面 | `check-skill-registration.py` | ✅ count_drift=0 / unregistered_native=0 / toml_missing_native=0 / changelog_missing=0 |
| 链接门 | `check-links.py --paths ... --check-frontmatter-paths` | ✅ 0 断链 0 警告 |

---

## 6. 未闭合项与边界

1. **自动化能力属路线图**（核验项 11 ⚠️）：自动采集/每日整理依赖未开源的 Go 内核与采集调度；1.0 为非程序化纯 Markdown 基座，读者需自建调度或用本地 AI 手动触发。
2. **成效数字不可核验**（核验项 16 ❌）：「省一半维护时间、放大 3–5 倍价值」无对照组，不写入承诺；A/B 六维阈值为作者建议值（核验项 15、16）。
3. **数据本地性为设计声明**（核验项 13 ⚠️）：仓库无运行代码可做行为审计；「不上传第三方」属 README 声明。
4. **获取路径口径差**（核验项 14 ⚠️）：文章说加企微领 PDF 手册，仓库 `docs/BrainOS-本地上手操作手册.pdf`（5,396,218 字节）已公开可直接下载；2026-12-16 完整克隆复核用 pypdf 实测为 8 页（封面 + 七章），「8 页图文」属实。
5. **上一篇不可达**（核验项 18 ⚠️）：内链返回「名誉保护投诉指引」页，`S4` 记 `not-collected`，不据标题臆测内容。
6. **单源未独立核验**（核验项 17、19、20 ⚠️）：Hermes、卡帕西 LLM WIKI、作者履历、「GPT-6.3 发布」均未引入第三方来源。
7. **模式为 L1-draft**：尚无第二个独立落地案例验证；`stale_after: 2027-06-15`。
8. **并行会话在途改动未纳入本次提交**：工作树中其他会话的未提交改动保持原样，不在本报告提交范围内。

---

## 7. 产出清单

| 类型 | 路径 | 说明 |
|---|---|---|
| OKF 知识包 | [brainos-second-brain/index.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/practice/brainos-second-brain/index.md) | 16 文件：index、insights、patterns、log、concepts×7（含 index）、references×4（含 index）；`status: flagged` |
| 束索引更新 | `projects/awesome-okf-xs/doc/bundles/index.md` + `jishu/index.md` + `jishu/ai/index.md` + `jishu/ai/practice/index.md` + `README.md` + `doc/index.md` + `doc/_search/okf-userdict.txt` | 788→789 束，jishu 586→587，ai 337→338，practice 37→38 束 / 35→36 目录；词典新增 BrainOS/第二大脑等词 |
| 原生 Skill | [SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/local-first-context-vault/SKILL.md) | 四处登记 + TOML 镜像 + 用户级联接 |
| 复盘报告 | 本文件 + TOML 镜像 + `docs/retrospective/reports/research/knowledge-content/` 的 README/index 登记 | — |

---

## 8. 复核触发条件

- 仓库发布程序化内核 / MCP / Web 控制台公测 → 重评核验项 11、12、15；
- PDF 手册与 QUICKSTART 更新 → 重评核验项 10、14；
- 上一篇微信文章链接恢复或重发 → 重采 `S4`；
- 出现对照实验/独立复现 → 重评核验项 16；
- 时间门槛：`stale_after: 2027-06-15`；GitHub 元数据仅当日快照。

---

## 9. 口径声明

- 源文为**公开微信公众号文章**（原创，无广告标注；文末含企微引流）；本报告不复制全文，只做摘要、编号事实与自己的表述；
- `S1`、`S2`、`S3` 同属作者/同仓库口径，不构成独立第三方；「仓库印证」只表示仓库文件确实如此写/如此设计，不等同于行为审计或效果实测；
- 本报告不构成投资/采购/合规建议；引用「省一半时间 / 3–5 倍价值 / 5 分钟看板」等表述时，须同时注明「作者自述、未独立核验」；
- 所有数字与门禁结果为 2026-12-16 现跑快照。
