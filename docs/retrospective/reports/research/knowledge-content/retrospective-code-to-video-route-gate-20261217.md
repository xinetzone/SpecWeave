---
type: Report
id: "retro-20261217-code-to-video-route-gate"
title: "从「CodeToVideo 官方教程」到路线判定门：TRAE 视频教程知识沉淀任务的固定链路复盘"
scenario: knowledge
methodology: "固定链路 R→I→K→P→M"
session: sc-20261217-code-to-video-route-gate
scope: project
status: archived
topic: code-to-video-route-gate
date: "2026-12-17"
source: "事件：基于已完成的 TRAE《CodeToVideo：如何用 TRAE 生成视频》知识沉淀任务（OKF 知识包 trae-code-to-video、原生 Skill code-to-video-route-gate、复盘报告 retrospective-trae-code-to-video-20261217、spec 4 文件与提交 e4b19f8a/818631297/ba9665b7c），以固定链路 R→I→K→P→M 全面复盘该实践：复用既有 Skill、沉淀模式 code-rendered-video-route。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-code-to-video-route-gate-20261217.toml"
---

# 从「CodeToVideo 官方教程」到路线判定门：TRAE 视频教程知识沉淀任务的固定链路复盘

## 执行摘要

本报告用固定链路 **R→I→K→P→M** 复盘 2026-12-17 已完成的实践：从一篇 TRAE 官方教程文出发，产出 OKF v0.2 知识包（16 个文件，`status: draft`）、原生 Skill（`code-to-video-route-gate`，100/100）与复盘报告，并完成五级索引同步、spec 关闭与两次父仓提交。

关键计数：**26 条事实**（F-001–F-026）、**4 条四元组洞察**（I-1–I-4）、**1 个复用 Skill**（`code-to-video-route-gate`，v1.0.0，质量门 100/100）、**1 篇新增模式**（`code-rendered-video-route`，L1-draft）、本报告 1 篇。

> **核心结论**：这篇官方教程最值得带走的是「先判路线、再写可验收的时间分段提示词契约」；本次固定链路复盘最值得带走的是三件方法——把「概念/生态」「插件能力」「示例成片」分栏核验（25 项 P0 核验 17✅8⚠️0❌，`status` 停在 draft）；把机械门禁前置成写作阶段的编译错误（F-002 元数据、log 计数与多处链接层级都在回读/复跑后调整）；把知识包 / Skill / 报告 / spec 做成单源分形并用计数对账，而不是复制正文。

---

## 1. R 阶段：事实台账（26 条）

| 编号 | 事实 |
|---|---|
| F-001 | 源文 URL `https://mp.weixin.qq.com/s/LUE5TQIuFsCcK47OzEPd8g`；标题《CodeToVideo：如何用 TRAE 生成视频》；公众号「TRAE.ai」（`js_name` 与 JS `nickname` 一致；`user_name=gh_f5ae7e78ca23`，`biz=MzkxMTY4NTAyNQ==`）；发布时间 2026-12-16 20:09（`ct=1797422940`）；`copyright_stat=1`（原创）；正文署名「小菠，TRAE 用户运营」 |
| F-002 | 抓取以浏览器 UA 直取 URL，返回 HTTP 200；正文 7,187 字符 / 130 个非空段落 / 27 张内容区图片 / 3 张表格；含 4 段示例提示词与 1 道鹈鹕骑车测试题；`msg_source_url` 为空；正文示例链接为 `https://37px2w0bnh6pi1ewp5k.traesite.bytedance.net/` |
| F-003 | 采集记录显示示例链接抓取结果为连接超时（WinError 10060）；27 张内容区图片未做 OCR；未取得成片链接或可编辑源工程；训练营报名问卷与公众号菜单未访问 |
| F-004 | 知识包落盘于 `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/`，共 16 个 Markdown（`index.md`、`log.md`、`insights.md`、`patterns.md`、`concepts/` 8 篇含 index、`references/` 4 篇含 index） |
| F-005 | 编号事实 59 条：F-001–F-014 为页面事实（14 条），F-015–F-059 为作者主张（45 条）；信源 16 个（S1–S16） |
| F-006 | 25 项 P0 核验结果为 17 ✅ / 8 ⚠️ / 0 ❌；17 项 ✅ 覆盖页面元数据三要素、3Blue1Brown/Manim、Remotion、HyperFrames、Seedance 2.5、Simon Willison 鹈鹕测试、Remotion Agent Skills、Three.js ShaderMaterial、TRAE 插件市场机制、电子智人、twoclipping、圆明园、冯骥《差一点》、训练营日期星期自洽 |
| F-007 | 8 项 ⚠️ 为：TRAE 插件市场「剪映」「漫剧创作工具」上架（官方文档与更新日志未见条目，仅社区帖 S16 标题级旁证）、剪映插件功能清单、漫剧插件四场景与授权积分、示例页面与示例成片可核验性、圆明园 Blender 细节、抖音点赞等热度数字、训练营报名细节、Three.js Shaders 名称唯一性 |
| F-008 | 知识包 `status: draft`、`stale_after: 2027-03-16`；束内模式「代码渲染视频路线」标 L1-draft、`validation_count: 1` |
| F-009 | 知识包内含 5 条四元组洞察 I1–I5、12 条构造物 T-001–T-012、4 条脱平台迁移实践 M1–M4 |
| F-010 | 记录项变更 4 处：`references/article-source.md` 的 F-002 `nickname` 由 `Trae-Real AI Engineer` 改为 `TRAE.ai`、`biz` 调整为 `biz=MzkxMTY4NTAyNQ==`；`log.md` 文件总数由 15 改为 16；bundle 内多处相对链接层级调整为与目录深度一致 |
| F-011 | 子模块提交 `e4b19f8a`（25 个文件，+1425/−26）：新增 16 个知识包文件，更新 `README.md`、`doc/index.md`、`doc/bundles-knowledge-system.md`、`doc/bundles/index.md`、`doc/bundles/jishu/index.md`、`doc/bundles/jishu/ai/index.md`、`doc/bundles/jishu/ai/ecosystems/index.md`、`doc/bundles/jishu/ai/ecosystems/trae/index.md`、`doc/_search/okf-userdict.txt` |
| F-012 | 子模块索引计数变化：全库束 791→792；jishu 589→590；ai 340→341；ecosystems 132→133；trae 知识包 19→20、内容文档 182→192、Markdown 258→274；`okf-userdict.txt` 新增 12 个词（CodeToVideo、代码生成视频、代码渲染、鹈鹕骑车、剪映插件、漫剧创作工具、片外字幕、时间分段契约、代码渲染视频路线、Remotion Best Practices、HyperFrames、Three.js Shaders） |
| F-013 | 子模块门禁 2026-12-17 复跑结果：`check-bundles-index.py` 通过（9 域 / 65 组 / 792 束，五面一致）；`check-toctrees.py doc/bundles/jishu/ai/ecosystems/trae` 通过（21 束 / 274 个 md）；`check-utf8.py` 通过（274 个文件均为有效 UTF-8）；`check-links.py --check-frontmatter-paths` 在 bundle 内通过（16 个 Markdown / 97 条本地引用 / 16 个 frontmatter 路径字段） |
| F-014 | 原生 Skill 位于 `.agents/skills/code-to-video-route-gate/SKILL.md`，216 行，`version: 1.0.0`，`writes-state: false`，9 节（何时使用 / 决策树 / 六步 S1–S6 / 7 条检验标准 / 5 条反模式 / 8 条 Gotchas / 8 类错误处理 / 15 项安全检查 / 变更记录） |
| F-015 | Skill 四处登记：`.agents/skills/README.md` 完整 Skill 114→115、`.agents/contract/capability-registry/02-skills.md` 完整 Skill 114→115、`.agents/skills/CHANGELOG.md` 新增 v1.143 条目、`.meta/toml/.agents/skills/code-to-video-route-gate/SKILL.toml` 五字段镜像（id / title / category / date / version） |
| F-016 | 2026-12-17 复跑 Skill 门禁：`check-skill-quality.py --path .agents/skills/code-to-video-route-gate --score --threshold 100` 得 100/100（退出码 0）；`check-skill-registration.py --json` 退出码 0，`count_drift`、`cross_surface`、`unregistered`、`drift`、`changelog.native_missing` 均为空列表；`check-links.py --check-frontmatter-paths` 对 Skill 1 个 Markdown、1 条本地引用、1 个 frontmatter 路径字段通过 |
| F-017 | 复盘报告落于 `docs/retrospective/reports/research/knowledge-content/retrospective-trae-code-to-video-20261217.md`（185 行）与伴生 TOML（`facts_count=59`、`insights_count=5`、`patterns_count=1`、`skills_count=1`、`attacks_count=6`、`gates=["G1","G2","G3","G4","V"]`）；同目录 `README.md` 新增 1 行、`index.md` 新增 1 行 toctree |
| F-018 | 该报告 `check-links.py --check-frontmatter-paths` 结果：1 个 Markdown、9 条外部链接、0 条本地引用、1 个 frontmatter 路径字段通过（1 条散文化 `source` 跳过） |
| F-019 | Spec 位于 `.trae/specs/okf-wiki-ecosystem/trae-code-to-video-okf-wiki/`，4 个文件（`spec.md`、`facts.md`、`tasks.md`、`review.md`），T1–T9 均为 `[x]`；提交 `ba9665b7c` 将 4 个文件 `status` 置为 `completed` |
| F-020 | 父仓提交 `818631297`（14 个文件，+593/−3）含 Skill、Skill TOML、报告与 TOML、spec 4 文件、Skill 登记面、报告 README/index 与子模块指针；`ba9665b7c`（4 个文件，+9/−9）为 spec 关闭记录 |
| F-021 | 对抗审查共 6 次攻击，采纳 5 条 + 部分采纳 1 条；修订落在 `references/verification.md`、`references/article-source.md`、`concepts/06-evidence-and-boundaries.md`、`patterns.md`、`SKILL.md` |
| F-022 | 本轮开始时主仓 `git status --short` 输出两行 `M`（`docs/retrospective/reports/engineering/atomization/retrospective-report-readme-subagent-extraction/export-suggestions.md` 与 `docs/retrospective/reports/research/knowledge-content/retrospective-enterprise-ai-efficiency-workshop-20261216.md`）；子模块 `git status --short` 为空 |
| F-023 | 2026-12-17 复跑子模块 `check-asset-baseline.py` 退出码 0：残差 +0、`total_bundles` 792、`.spec/` 泄漏守卫通过；输出同时记录「已排除·未提交修改 md：2 个 / 归一后 +2337 字节」 |
| F-024 | `818631297` 的文件清单不含上述两份并行会话修改文件；`ba9665b7c` 的文件清单仅含 spec 目录 4 个文件 |
| F-025 | 本轮开始时 HEAD：父仓 `ba9665b7c`，子模块 `e4b19f8a`；内容敏感度预检结果为公开（源文为 `mp.weixin.qq.com` 公开页面） |
| F-026 | 模式库查重：在 `docs/retrospective/patterns/` 检索 `代码渲染视频路线`、`code-rendered-video-route`、`CodeToVideo` 均无匹配；现有相关模式为 `pattern-content-binding-prompt-template`、`generative-art-prompt-contract`、`same-axis-timeline-method` 等 |

**时间线**：

| 时间 | 事件 |
|---|---|
| 2026-12-16 20:09 | 源文《CodeToVideo：如何用 TRAE 生成视频》发布于微信公众号「TRAE.ai」（F-001） |
| 2026-12-17 | 采集源文与 16 个信源、25 项 P0 核验、落盘 16 文件知识包并同步五级索引（F-004–F-013） |
| 2026-12-17 | 萃取原生 Skill `code-to-video-route-gate` 并完成四处登记（F-014–F-016） |
| 2026-12-17 | 导出复盘报告与 spec；子模块提交 `e4b19f8a`、父仓提交 `818631297`（F-011、F-017、F-019、F-020） |
| 2026-12-17 | 提交 `ba9665b7c` 关闭 spec；本轮固定链路复核 Skill 双门并沉淀模式 `code-rendered-video-route`（F-016、F-019、F-026） |

**关键事件**：

| 事件 | 观察 |
|---|---|
| 核验分层 | 17 项获第三方/上游旁证，8 项 ⚠️ 集中在插件清单、示例成片、热度与报名细节（F-006、F-007） |
| 落盘调整 | `nickname`、`biz` 引号、`log.md` 文件数与多处链接层级在回读原始产物/复跑脚本后变更（F-010、F-013） |
| 双门通过 | Skill 质量门 100/100、登记检查零漂移；bundle 链接 / 索引 / toctree / UTF-8 均通过（F-013、F-016） |
| 共享树隔离 | 两份并行会话修改未纳入两次提交，工作树保留其状态（F-022、F-023、F-024） |
| 模式沉淀 | 模式库全库查重无同名条目，M 阶段新增模式 `code-rendered-video-route`（F-026） |

---

## 2. I 阶段：洞察四元组（4 条）

### I-1 「官方一手教程」的可验证性集中在概念与生态，缺口集中在插件功能与示例成片

- **陈述**：同一篇官方教程中，技术概念与案例作品有第三方/上游旁证，插件功能清单与示例成片只有源文单源；把两类分开标注后，知识包状态停在 `draft` 而不是 `flagged` 或已验证。
- **证据**：F-005、F-006、F-007、F-008（25 项 P0 核验 17 ✅ / 8 ⚠️ / 0 ❌；8 项 ⚠️ 集中于插件上架、功能清单、示例成片、热度数字、报名细节）。
- **反常识**：教程越「官方一手」，示例效果越可能只有厂商自述；概念可查不等于演示可复现，不能把「Manim/Remotion 确有旁证」外推到「TRAE 剪映插件功能已核实」。
- **行动**：读官方教程时把「概念/生态」「插件能力」「示例成片」分三栏核验；对单源项默认标 ⚠️ 并在引用时注明「源文单源，以客户端为准」。

### I-2 门禁是写作期的纠错工具，而非收尾仪式

- **陈述**：本次被记录在案的变更（元数据误写、引号、文件计数、相对链接层级）都出现在「回读抓取原文」或「复跑检查脚本」之后；「写作时一次写对」的假设在本次任务中未成立。
- **证据**：F-010、F-013、F-018（F-002 元数据 `nickname` 改名、`log.md` 15→16、多处链接层级调整；`check-links` / `toctrees` / `utf8` / `bundles-index` 均在调整后通过）。
- **反常识**：「写完再检查」在长文档上必然漏；门禁应前置成写作时的编译错误——`check-links.py` 报出的层级问题如果靠人眼读，很难在 16 文件 97 条引用中定位。
- **行动**：落盘前后各跑一次机械检查（`check-links`、`check-toctrees`、`check-utf8`、总索引对账），并把「回读抓取产物对比元数据」写进事实核验步骤；门禁报错先修 error 再复跑。

### I-3 同一实践的四类产物必须单源分形，而不是正文复制

- **陈述**：同一主题同时产出了 16 个文件的 OKF 知识包、216 行的 Skill、185 行的报告与 4 份 spec；每类产物只承载自己的读者与职责，彼此靠相对链接与计数对账，而不是复制正文。
- **证据**：F-004、F-014、F-017、F-019、F-020（各产物文件数/行数；父仓两次提交为 14 文件 +593/−3 与 4 文件 +9/−9；报告 9 条外部链接 0 本地引用与 Skill 1 条本地引用的边界）。
- **反常识**：合并成一份「大文档」看似省事，却同时失去触发面（Skill）、迁移面（模式）、溯源面（报告）与执行面（spec）；分开写又会漂移——靠「单一事实源 + 机械对账」而不是「内容复用」来防漂移。
- **行动**：一类产物只设一个权威落点；跨产物引用只用相对链接；计数类字段（59 事实 / 25 核验 / 16 文件 / 792 束）在报告、TOML、README、索引里逐词比对。

### I-4 共享工作树里「只动自己该动的文件」是可验证的约束

- **陈述**：本轮前后检查均观察到与本次任务无关的未提交修改；提交记录与基线输出显示它们未进入两次提交，工作树保留其状态。
- **证据**：F-020、F-022、F-023、F-024（两次提交文件清单不含并行会话修改；`git status --short` 仍显示两处 `M`；资产基线记录排除未提交修改 md 2 个）。
- **反常识**：「提交范围干净」不能靠事后看 diff 自证；共享工作树里，提交前的 `git status` 基线、显式文件清单与提交后的 `status` 复查才是隔离证据。
- **行动**：共享工作树任务开始先记 `git status --short` 基线；提交只用显式路径/单文件；提交后复查 `git status` 与 `git show --stat`，确认未触碰他人 WIP。

---

## 3. K 阶段：可复用 Skill（复用既有 `code-to-video-route-gate`）

- **查重裁定**：`.agents/skills/code-to-video-route-gate` 已存在，按「同名转更新或复用，不新建第二份」规则**复用**该 Skill，不新建第二个 Skill（来源包 [trae-code-to-video/index.md](../../../../../projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/index.md)）。
- **落点**：[SKILL.md](../../../../../.agents/skills/code-to-video-route-gate/SKILL.md)（v1.0.0，216 行 ≤500，`writes-state: false`）。
- **五要素**：触发就绪 description（含 CodeToVideo / 代码生成视频 / Remotion / HyperFrames / 鹈鹕骑车测试 / 剪映插件等信号词）；决策树（卡在哪一步）；渐进式披露（T0/T1/T2 信号分级 + 六步 S1–S6）；Why 解释；15 项安全检查清单。
- **机械双门（2026-12-17 复跑）**：`check-skill-quality.py --score --threshold 100` → **100/100**；`check-links.py --check-frontmatter-paths` → 1 文件 / 1 本地引用 / 1 frontmatter 路径通过；`check-skill-registration.py --json` → 退出码 0、零漂移（F-016）。
- **四处登记**：`.agents/skills/README.md`（114→115）、`.agents/contract/capability-registry/02-skills.md`（114→115）、`.agents/skills/CHANGELOG.md`（v1.143）、`.meta/toml/.agents/skills/code-to-video-route-gate/SKILL.toml`（F-015）。
- **本轮增量**：在 `SKILL.md` 新增 1 行反指模式页链接（[code-rendered-video-route.md](../../../patterns/methodology-patterns/ai-collaboration/code-rendered-video-route.md)），构成 K ↔ M 的引用闭环。

---

## 4. P 阶段：本报告

- **落点**：`docs/retrospective/reports/research/knowledge-content/retrospective-code-to-video-route-gate-20261217.md`（公开）。
- **伴生 TOML**：[retrospective-code-to-video-route-gate-20261217.toml](../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-code-to-video-route-gate-20261217.toml)。
- **同族口径**：正文、本目录 `README.md` 表行与 `index.md` toctree 统一为「26 事实 / 4 洞察 / 1 模式（L1-draft）/ 1 复用技能」；既有七概念报告 [retrospective-trae-code-to-video-20261217.md](retrospective-trae-code-to-video-20261217.md) 的「59 事实 / 25 项 P0 核验 17✅8⚠️0❌」口径保持不变。

---

## 5. M 阶段：模式

- **新增模式** `code-rendered-video-route`（代码渲染视频路线，L1-draft）：[code-rendered-video-route.md](../../../patterns/methodology-patterns/ai-collaboration/code-rendered-video-route.md)；伴生 TOML：[code-rendered-video-route.toml](../../../../../.meta/toml/docs/retrospective/patterns/methodology-patterns/ai-collaboration/code-rendered-video-route.toml)。
- **三处索引同步**：`ai-collaboration/README.md` 表行、`ai-collaboration/index.md` toctree、`methodology-patterns/index.md` 总表行。
- **G3 要素**：名称 8 字（4–8 字）；适用于/不适用于；核心做法 6 步（3–7 步）；5 条反模式；7 条检验标准；12 项实施检查清单；3 个跨领域迁移示例；单案例标「L1-draft / 单案例待验证」。
- **去重与关系**：与 `pattern-content-binding-prompt-template`、`generative-art-prompt-contract`、`same-axis-timeline-method`、`silent-failure-surface-audit`、`vendor-case-claim-tiering` 五篇近邻逐一划界（F-026）。
- **溯源**：`source_report` 指向[既有报告](retrospective-trae-code-to-video-20261217.md)；上游证据为知识包 [trae-code-to-video/index.md](../../../../../projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/index.md) 与 [references/verification.md](../../../../../projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/references/verification.md)。

---

## 6. 质量门与验证

| 门 | 判据 | 结果 |
|---|---|---|
| G1 | 事实 ≥20 条、无因果/评价词、编号连续、可追溯 | ✅ 26 条，F-001–F-026 |
| G2 | 洞察 ≥3 条、四元组齐全、维度独立 | ✅ 4 条（I-1–I-4），各含陈述/证据/反常识/行动 |
| G3（K） | Skill 五要素、≤500 行、双门满分、四处登记无漂移 | ✅ 100/100、216 行、登记检查 exit 0 |
| P 门 | 落点符合公开敏感度、同族关键计数逐词一致 | ✅ 见 §4（写入后回读复跑） |
| G3（M） | 模式名称/触发/步骤/反模式/检验/迁移齐全；模式质量门与链接门 | ✅ `check-pattern-quality.py` 100/100；链接 0 断链（写入后复跑记录） |

---

## 7. 未验证项与后续行动

1. K 为**复用**既有 Skill：除新增 1 行反指模式页链接外未改 Skill 正文；v1.0.0 内容与 100/100 门禁沿用 F-014–F-016。
2. 模式为 **L1-draft 单案例**：上游核验 ⚠️（插件清单、示例成片、热度数字）未在本链路重复验证；升级 L1.5 需第二个独立团队/产品走完六步并留下可复核成片与提示词契约。
3. 子模块 bundle `patterns.md` 未回写模式库链接（保持子模块工作树干净）；如需回写另行授权。
4. 本轮写盘产物**尚未提交与推送**，提交动作待用户另行授权；并行会话在途的 2 个修改文件保持原样。
