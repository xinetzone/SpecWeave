---
okf_version: "0.2"
type: Reference
id: "jia-xu"
title: "贾诩研读教程：乱世谋士的史料判读与决策结构（OKF 教程知识包）"
description: "以《三国志·魏书十·贾诩传》为母本、《后汉书·董卓列传》与《资治通鉴》转引对读的贾诩系统中文教程：66 条编号事实、22 个信源、8 组异文、3 条四元组洞察、2 个可迁移模式，附 P0 核验与四视角对抗审查"
status: "verified"
stale_after: "2027-11-17"
security_level: "public"
knowledge_type: "conditional"
validation_status: "verified"
summary: "以七概念方法论（R→I→E→V→C，depth=deep）沉淀贾诩研读 OKF 教程知识包。核心结论：贾诩评价的长期分裂不是史料分歧，而是才具／士节／秩序责任三把尺在量同一个人；而大众最熟悉的「毒士」「文和乱武」「贾诩策划宛城」分属四个不同史料层，细节越丰富往往离本传越远。教程把这两点抽象为 2 个可迁移模式（四层判源、归主三问），用于一切「二手内容→可信知识」的任务。本包对 4 项 P0 声明做了核验拦截，正文一律采用核验后的正确值。"
author: "SpecWeave Agent（方法论编排 session sc-20261117-jia-xu）"
source: "《三国志·魏书十·荀彧荀攸贾诩传》及裴松之注、《后汉书·董卓列传》、《资治通鉴》相关段落转引、历代评价汇编与当代层累材料；信源台账 S01~S22 见 references/source-inventory.md"
generated_by: "SpecWeave Agent / seven-concepts-cmd + blog-article-to-okf-wiki"
generated_at: "2026-11-17T23:10:00+08:00"
verified_by: "process:seven-concepts-v"
verified_at: "2026-11-17T23:10:00+08:00"
x-toml-ref: "../../../../.meta/toml/docs/knowledge/humanities/jia-xu/index.toml"
---

# 贾诩研读教程：乱世谋士的史料判读与决策结构（OKF 教程知识包）

> 一句话摘要：**读贾诩最大的难度不是计策有多难懂，而是分不清哪句话出自《三国志》，哪句话出自《三国演义》，哪句话出自游戏技能名。**
> 这份教程不替你裁决"贾诩该不该翻案"，而是给你一套可照做的分层与判读方法，以及知道何时**不该用**它的边界。

- **编排 session**：`sc-20261117-jia-xu`
- **场景与链路**：场景 4 知识沉淀，`R→I→E→V→C（入库）`，`depth=deep`，辅以 A 原子化
- **采集时点**：2026-11-17（联网核验 22 个信源，见 [信源台账](references/source-inventory.md)）
- **事实编号**：F-001~F-066；信源键 [S01]~[S22]；异文组 V-01~V-08
- **产出形态**：6 概念页 + 2 示例页 + 4 信源核验页 + 3 子目录索引 + 4 根文件 = 19 个原子 md
- **落点**：`docs/knowledge/jia-xu/`（依据与规范张力见 [log.md](log.md) §落点判定）

> ⚠️ **本包是"带勘误的可溯源教程"，不是原文转载**。古籍原文只作短语级引用并逐条标注；二手转述显式标 `[二手转引]`、`[工具书口径]`、`[网络观点]`；同一事在不同史源的字句差异**并列保留，不合并抹平**。读者转引前请先看 [适用边界与引用红线](concepts/05-boundaries-and-claims.md)。

---

## 0. 快速导航：按你的问题出发

| 我想…… | 去读哪一篇 |
|---|---|
| 第一次接触，先搞清贾诩是谁、史料分几层 | [00 全书概览](concepts/00-overview.md) |
| 建立一生的时间与地理骨架 | [01 生平与仕宦年表](concepts/01-life-chronology.md) |
| 逐案拆开四次关键决策 | [02 四次关键决策](concepts/02-four-decisions.md) |
| 弄明白"哪句能当史实"，特别是宛城之谜 | [03 史料四层](concepts/03-source-layers.md) |
| 搞懂陈寿与裴松之为什么给出相反评价 | [04 评价分裂谱系](concepts/04-evaluation-split.md) |
| 知道哪些场景**绝不该**套用本包方法 | [05 适用边界与伦理声明](concepts/05-boundaries-and-claims.md) |
| 按零基础／有基础／研究型三条路线读 | [01 阅读地图](examples/01-reading-map.md) |
| 拿到可自填的五栏决策分析模板 | [02 决策案例集](examples/02-decision-casebook.md) |
| 核查每条事实出处与证据分级 | [信源台账](references/source-inventory.md) |
| 对比本传／范书／通鉴转引的字句差异 | [异文对勘](references/textual-variants.md) |
| 查 4 项 P0 拦截与勘误四清单 | [P0 核验报告](references/verification.md) |
| 看本包经受了哪些攻击、哪些结论被修正 | [对抗审查记录](references/adversarial-review.md) |
| 直取 66 条事实 / 3 条洞察 / 2 个模式 | [facts.md](facts.md) · [insights.md](insights.md) |

### 0.1 术语速查

| 术语 | 本包内的含义 | 常见混淆 |
|---|---|---|
| **本传** | 《三国志·魏书十》〈贾诩传〉陈寿正文 | 不等于裴松之注，也不等于《三国演义》 |
| **裴注** | 南朝宋裴松之注，引《魏略》《傅子》《吴书》《世语》等 | 注中的批评是裴松之观点，非陈寿 |
| **评曰** | 陈寿卷末评语「良、平之亚欤」 | 与「臣松之以为」分属两人 |
| **层累** | 后世叠加的细节与标签 | 不是伪史料，但不能升格为史实 |
| **四层判源** | ① 本传 ② 裴注与异史 ③ 演义 ④ 当代二创 | 层号不等于可信度排名，但决定能否进结论 |
| **乡侯／亭侯** | 汉代列侯爵级，乡侯高于亭侯 | 网络常误写「魏寿亭侯」 |

---

## 1. R 阶段：客观事实清单（摘要）

> **G1 已通过**：F-001~F-066 共 **66 条**，全部为可验证的客观陈述或逐字引文，无因果／判断词；A/B/C 三级证据分级；二手转述与工具书口径显式标注；异文并列不合并。完整台账见 [facts.md](facts.md)。

| 组 | 范围 | 覆盖 |
|---|---|---|
| A 身份档案 | F-001~F-010 | 卷次、籍贯、阎忠评语、察孝廉、生卒的工具书口径、著作、太尉与魏寿乡侯 |
| B 早年与凉州 | F-011~F-018 | 汧地诈称段颎外孙、平津都尉讨虏校尉、牛辅军、李傕等欲解散、王允拒赦 |
| C 乱武与善后 | F-019~F-030 | 劝西攻长安的三源异文、破城、辞封侯、典选举、还印绶、裴松之斥乱源 |
| D 段煨张绣宛城 | F-031~F-042 | 换主、说绣连和、**本传不载宛城**、两次追曹的相反预判与机理 |
| E 归曹与谋划 | F-043~F-052 | 三宜从、执金吾都亭侯、官渡四胜、赤壁前谏、渭南离间、立嗣用典 |
| F 自保与评价 | F-053~F-060 | 阖门自守、先文后武、陈寿评曰、裴注两段、八君子、历代贬评 |
| G 层累与流变 | F-061~F-066 | 「毒士」「文和乱武」的核验范围、演义增饰、爵谥讹变 |

**信源 22 个**：A 级 4（本传原文、裴注辑录、范书李贤注、卢弼集解）；B 级 9（含光明日报引《傅子》、历代评价汇编、集解转录）；C 级 9（工具书与网络层累线索）。分级判据与未核项清单见 [信源台账](references/source-inventory.md)。

**8 组异文**：V-01「所在收兵」有无、V-02「征／正天下」、V-03 首句与退路措辞、V-04「一岁不可再赦」纪年抵牾、V-05 爵谥讹变、V-06 人名与转录异字、V-07 归曹系年两说、V-08 **宛城之役四层有无**。见 [异文对勘](references/textual-variants.md)。

---

## 2. I 阶段：3 条核心洞察（四元组）

> **G2 已通过**：3 条各含 **陈述 / 证据（F 编号）/ 反常识 / 行动**，三维度（决策结构 / 评价尺度 / 史料分层）互不重叠。完整版见 [insights.md](insights.md)。

### I-1　贾诩的「算」，目标函数是自身存活，不是主公胜负
- **陈述**：把每次献策按"保护谁"重排，可见先确保自己与家小的安全边界，再让计策对当下主公有效；"高明"来自两层目标被精确对齐。
- **证据**：F-012~F-014、F-026~F-027、F-031~F-033、F-043~F-045、F-053、F-006。
- **反常识**：把「算无遗策」读成"算尽天下"，恰好漏掉本传写得最清楚的部分 —— 识别自己何时会成为代价。
- **行动**：读计策前先写两栏「对主公的收益」「对献策者自身风险的处置」，两栏都填得出才算读懂。

### I-2　评价分裂不是史料分歧，而是三把不同的尺子
- **陈述**：陈寿「良、平之亚」与裴松之「自古兆乱」分别是才具尺、士节尺、秩序责任尺在量同一个人；"翻案"之争多在换尺而不自知。
- **证据**：F-055、F-056、F-030、F-057~F-060、F-024、F-026~F-029。
- **反常识**：预设存在一把唯一正确的尺，于是争"该不该翻案"；实际上三把尺互不驳倒。
- **行动**：引用评价前打三标签 —— 评价者时代／所用尺度／依据层级，不齐不写进结论。

### I-3　层累形象的可核查分层：细节越多，往往离本传越远
- **陈述**：「毒士」「文和乱武」「策划宛城」「邹氏盗戟」分属四层，常被合并成一段"《三国志》记载"。
- **证据**：F-040、F-034~F-039、F-061~F-065、V-08。
- **反常识**：直觉以为叙述越细越可信；本传写两次追曹只给一段机理，最脍炙人口的细节全在裴注、小说、游戏层。**信息密度不能当史料等级的代理指标**。
- **行动**：建固定四层标签，任何转引先标层再决定是否入结论。

---

## 3. E 阶段：2 个可迁移模式（G3）

> **G3 已通过**：两模式各含适用／不适用边界、3—7 步骤、≥3 反模式、检验标准、跨域迁移与成熟度。完整版见 [insights.md](insights.md)。

| 模式 | 一句话 | 步骤 | 反模式 | 成熟度 |
|---|---|---|---|---|
| **P-1 四层判源** | 人物／事件类二手内容入库前，先给每条叙述打"本传／注与异史／文学／当代二创"标签，再决定能否当史实 | 7 步：切条→打层→查本传有无→并列异文→标转引→分级引用→声明时效 | 5 条（跨层合并、以细节密度代可信度、异文选顺眼、全称否定、由沉默推动机） | L1-draft |
| **P-2 归主三问** | 读一条计策连问三次"它保护的是谁"，把"高明"从形容词变成可核查的目标函数 | 6 步：抄原文→问主公收益→问献策者风险→问第三方代价→对齐判定→补伦理边界 | 5 条（单尺道德定性、跳过第三方代价、厚黑学化、幸存者偏差、硬填三栏） | L1-draft |

**跨域迁移**：竞品分析（厂商公告／评测／用户故事／榜单）、舆情复盘（原始通报／转载加注／自媒体演绎／梗图）、技术调研（规范／博客／讲义／八股）、投资研究（研报受益方识别）。共同结构是**信息在传播中增细节而不增可信度**。

> ⚠️ **伦理边界**：本包把贾诩作为史料判读与决策结构的**训练载体**，不提供行为榜样、不推荐"自保优先"作为现代组织策略。I-1 只描述目标函数，不构成辩护；192 年长安浩劫（F-024、F-030）的第三方代价不作折算。详见 [05 适用边界与伦理声明](concepts/05-boundaries-and-claims.md)。

---

## 4. V 阶段：4 视角对抗审查（摘要）

> 完整问题清单、裁定与回归确认见 [对抗审查记录](references/adversarial-review.md)。**V 门结论**：4 视角全覆盖、意见 **8 条**、**6 采纳 2 部分采纳**、全部回归关闭，**通过**。

主要修正：① 排除"本传无载 → 曹魏系统性删记录"的不可证推论；② 「未见『毒士』」限定为核验范围内的否定；③ 删去「所在收兵体现系统性思维」的过度阐释；④ 前置术语速查表与四层表，补官职爵位最小注；⑤ 明确本包为方法训练载体，补 2 模式、跨域迁移与可自填模板；⑥ 全包设 `stale_after` 时点声明；⑦ 伦理边界**独立成篇**，4 处产物加显式边界声明。

**P0 核验另拦截 4 项**（信源层，与 V 意见独立不混计）：E-1 爵谥讹变、E-2 毒士／文和乱武误作正史词、E-3 宛城误作本传明文、E-4 工具书口径升格。见 [P0 核验报告](references/verification.md)。

---

## 5. 质量门与编排记录

| 门 | 标准 | 结果 |
|---|---|---|
| G1 | 事实 ≥20、无因果词、可溯源、异文并列、计数一致 | PASS（F-001~F-066 共 66 条，S01~S22 共 22 个，A/B/C 三级；V-01~V-08 共 8 组） |
| G2 | 洞察 ≥3 且四元组完整、维度独立 | PASS（I-1 决策结构 / I-2 评价尺度 / I-3 史料分层） |
| G3 | 模式含边界、3—7 步骤、≥3 反模式、检验、跨域、成熟度 | PASS（P-1 七步五反模式、P-2 六步五反模式，均 L1-draft） |
| V 门 | 4 视角、意见 ≥5 且具体、采纳 ≥2 并回归 | PASS（8 条，6 采纳 2 部分采纳，回归关闭） |
| G4 | 原子化：单一职责、可独立验证、链接与命名、索引登记 | PASS（19 原子 md + 19 TOML 镜像 + 双索引接入） |

### 计数核对表（与 [facts.md](facts.md) 末尾逐词一致）

| 项 | 数值 |
|---|---|
| 事实总数 | **66 条**（F-001~F-066） |
| 信源总数 | **22 个**（S01~S22） |
| 异文对勘 | **8 组**（V-01~V-08） |
| 核心洞察 | **3 条**（I-1~I-3） |
| 可迁移模式 | **2 个**（P-1、P-2） |
| V 审查意见 | **8 条**（6 采纳 / 2 部分采纳） |
| P0 核验拦截 | **4 项**（E-1~E-4） |
| 概念页 / 示例页 / 信源核验页 | **6 / 2 / 4** 篇 |
| 原子 md / TOML 镜像 | **19 / 19** |

**局限声明**：① 本包未核《资治通鉴》《隋书·经籍志》《新唐书·艺文志》《唐会要》原刻、裴注引《吴书》原刻、历代别集、《三国演义》原文及易中天原书，相关条目均标 `[二手转引]`；② 「未见『毒士』」为核验范围内的否定，非全称断言；③ 陈寿、裴松之及历代评价本包只作分层呈现，不裁决史实真伪；④ ④ 层（当代标签）为 2026-11 时点快照；⑤ P-1／P-2 为 L1-draft；⑥ 本包采用深度摘要 + 原创改写路线（`route: chaptered-summary`），不保留古籍连续表达。

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261117-jia-xu | msg=方法论编排开始：贾诩全面洞察与学习转 OKF wiki 教程 | ctx={"scenario":"knowledge","topic":"jia-xu","depth":"deep"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261117-jia-xu | msg=场景4知识沉淀：创作文档+深度研究 | ctx={"matched":["全面洞察","学习","生成教程","深度研究"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2 | event=CHAIN_SELECTED | session=sc-20261117-jia-xu | msg=R→I→E→V→C 入库，A 原子化前置，depth=deep 不裁剪，F 不适用 | ctx={"chain":["R","I","E","V","C"],"aux":["A"],"skipped":["F"],"depth":"deep"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=R | event=CONCEPT_COMPLETED | session=sc-20261117-jia-xu | msg=R阶段完成：66条客观事实+22信源+8组异文+4项P0拦截 | ctx={"facts":"F-001~F-066","sources":"S01~S22","variants":"V-01~V-08","corrections":4}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G1 | event=GATE_PASSED | session=sc-20261117-jia-xu | msg=66条事实无因果词，A/B/C分级，异文并列，计数跨文件一致 | ctx={"facts":66}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=I | event=CONCEPT_COMPLETED | session=sc-20261117-jia-xu | msg=I阶段完成：3条四元组洞察 | ctx={"insights":["I-1","I-2","I-3"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G2 | event=GATE_PASSED | session=sc-20261117-jia-xu | msg=3条洞察四元组完整、维度独立 | ctx={"insights":3}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=E | event=CONCEPT_COMPLETED | session=sc-20261117-jia-xu | msg=E阶段完成：四层判源/归主三问两模式 L1-draft | ctx={"patterns":["four-layer-provenance-tagging","whose-payoff"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G3 | event=GATE_PASSED | session=sc-20261117-jia-xu | msg=7步/6步各5反模式，含边界/检验/跨域/成熟度 | ctx={"patterns":2}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=A | event=CONCEPT_COMPLETED | session=sc-20261117-jia-xu | msg=A阶段完成：19原子md，每概念页500-5000字符 | ctx={"md":19}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V | event=GATE_PASSED | session=sc-20261117-jia-xu | msg=4视角8意见，6采纳2部分采纳，回归关闭 | ctx={"opinions":8,"adopted":6,"partial":2}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G4 | event=GATE_PASSED | session=sc-20261117-jia-xu | msg=19原子md+19TOML+双索引接入，门禁自检通过 | ctx={"md":19,"toml":19}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261117-jia-xu | msg=66事实/22信源/8异文/3洞察/2模式/4拦截/8意见/19原子文件 | ctx={"gates":["G1","G2","G3","V","G4"],"deliverable":"docs/knowledge/jia-xu/"}
```

```{toctree}
:hidden:
:maxdepth: 7

concepts/index
examples/index
references/index
facts
insights
log
```
