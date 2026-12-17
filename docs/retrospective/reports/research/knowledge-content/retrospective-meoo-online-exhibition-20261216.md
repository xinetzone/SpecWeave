---
type: Report
id: "retro-20261216-meoo-online-exhibition-wiki"
title: "秒悟 Meoo 线上展厅教程的知识沉淀复盘：素材职责分层、可拆声部与课赛结合"
scenario: knowledge
methodology: "seven-concepts R→I→E→V→C"
session: sc-20261216-miaowu-online-exhibition
scope: project
status: archived
topic: meoo-online-exhibition
source: "事件：对微信公众号「秒悟Meoo」2026-12-07 公开教程文《用 Meoo 做一座线上展厅：可看、可听、还可互动！》执行「全面学习+洞察」任务；采集 1 篇厂商案例文 + 三件作品页 + 赛事获奖页 + 阿里云教学方案报道 + 国务院非遗名录、浙江省非遗名录、书目、期刊作者简介、大广赛官网、湖州市政府网 + 1 份同库上游事实源，落盘为 OKF v0.2 知识包（53 条编号事实、22 项 P0 核验 14✅7⚠️1❌、5 条四元组洞察、12 条构造物、5 篇概念教程 + 3 篇 reference + 洞察/模式/日志），并萃取原生 Skill online-exhibition-design。任务：以七概念方法论编排执行 R→I→E→V→C、导出本报告。本会话未执行 git add/commit/push，但同窗口并行会话的提交（主仓 `edc0eafb1`、子模块 `5c676288`）已扫入本任务的主体文件与 Skill；余量（链接修正、log.md、本报告与目录索引增量）仍在工作区未暂存。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-meoo-online-exhibition-20261216.toml"
---

# 秒悟 Meoo 线上展厅教程的知识沉淀复盘：素材职责分层、可拆声部与课赛结合

## 执行摘要

任务范围：从用户给出的一篇微信公众号教程文（`https://mp.weixin.qq.com/s/wTuHWQN6G7NiTIrU02X86w`，标题《用 Meoo 做一座线上展厅：可看、可听、还可互动！》，2026-12-07 13:40，账号「秒悟Meoo」）出发，到 OKF v0.2 知识包 `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/` 落盘（14 个文件），再到萃取原生 Skill `online-exhibition-design` 并完成四处登记、导出本报告的完整闭环。

本次产出 **53 条编号事实**（页面事实 10 / 源文主张 43）、**22 项 P0 核验（14 ✅ / 7 ⚠️ / 1 ❌）**、**5 条四元组洞察（I1–I5）**、**12 条构造物（T-001–T-012）**、**4 条脱平台迁移实践（M1–M4）**、**1 个可复用模式「素材职责分层」**、**1 个原生 Skill（v1.0.0，质量门 100/100）**。

> **核心结论**：这篇文章最容易被复述的是「用 Meoo 做个好看的线上展厅」，最值得拿走的却是**素材与交互的分工结构**——① 先给素材派职责（全景交代空间、局部图对照、短视频说明连续动作、录音保留人声），再画页面；② 交互按三层分（路线/内容/进度），湖州三跳的做法是把表演拆成可开关声部，让观众「抽掉三跳板」听出差别，而不是加背景音乐；③ 云上茶席在分类展示之后才放测试、商品、活动与预约，形成「认知→自我关联→行动」的体验站链路；④ 课堂侧的顺序是「先定学生要练的能力，再找能接住这份作业的比赛」。反过来，三件作品中**云上茶席的链接在取证日 404**，全部交互描述只能算「源文描述，未能复核」（核验项 6 ❌、11 ⚠️）；**36 人 / 26 件的课堂数字**、线上作品集与校内展厅对接均为**源文单源自述**（核验项 19、20 ⚠️）；文章本身是 Meoo 官方公众号案例文且含已过期抽奖与咨询引导（核验项 21 ⚠️）——所以本束 `status: flagged`，并把「不把单源数字当基准、不把 404 描述写成实测」写成硬约束。

方法论链路：场景 4 知识沉淀（「全面学习+洞察」+「生成 OKF Wiki 教程」+「萃取可复用 Skill」+「导出报告」），链路 `R → I → E → V → C`，`depth=deep`。

> 本报告所有数字均为 **2026-12-16 现跑快照**。源文事实冻结在采集时点（`stale_after` 2027-06-07）；口径与具体平台解耦。

---

## 1. 客观事实清单（R 阶段）

> 全部为可复核的客观陈述。完整台账见知识包 [references/source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/references/source-ledger.md)。

| 类型 | 条数 | 编号区间 | 含义 |
|---|---|---|---|
| `page_fact` | 10 | F-001–F-010 | 标题「用 Meoo 做一座线上展厅：可看、可听、还可互动！」；账号「秒悟Meoo」；时间 2026-12-07 13:40（`ct=1796622016`）；URL；体量约 1,500 字符 / 28 段 / 14 图；无 h 标签、无作者、正文无 `<a>`；文末含 12 月 14 日截止留言抽奖与咨询引导；全文无价格/模型/耗时/访问/效果数据；无第三方引用与参考文献；分 6 部分 |
| `author_claim` | 43 | F-011–F-053 | 导语 5 + 南浔 7 + 云上茶席 8 + 湖州三跳 8 + 课堂与课赛结合 12 + 活动尾 3 |
| **合计** | **53** | F-001–F-053 | 厂商教程口径；文化背景/教师身份部分经 `S7`–`S12` 交叉印证 |

**信源清单**：`S1` 源文；`S2` 南浔古镇作品页（200）；`S3` 云上茶席作品页（**404**）；`S4` 湖州三跳作品页（200）；`S5` 全国高校 AI 应用创作大赛获奖页；`S6` 新浪财经转阿里云《Meoo 上线高校 AI 应用教学方案》（2026-11-17）；`S7` 国务院第五批国家级非遗名录通知（2021-06-10）；`S8` 浙江省非遗网「三跳（湖州三跳）」；`S9` 书目百科《信息可视化设计》（陈冉、李方舟主编）；`S10` 维普期刊作者简介（陈冉，湖州职业技术学院艺术设计学院）；`S11` 大广赛官网；`S12` 湖州市政府网南浔古镇报道；`S13` 同库上游 `miaowu-product-guide`。注意：`S2`–`S5` 与 `S1` 同属 Meoo 平台生态，作品页是一手物证、赛事页是旁证，不构成对教学效果与课堂数字的独立核验；`S7`–`S12` 独立于平台，但只覆盖文化背景、教师身份与专业方向。

关键事实抽样：

| 编号 | 事实 |
|---|---|
| F-001–F-009 | 标题/账号/时间/URL 一致；约 1,500 字符 / 28 段 / 14 图；无 h 标签、无作者、正文无超链接；文末抽奖截止 12-14；全文无价格/模型/耗时/访问/效果数据 |
| F-011–F-015 | 地方文化展最常见素材是照片、文字和几段录音；用 Meoo 做成可逛可动手体验的网页；三件作品分别对应南浔古镇、云上茶席、湖州三跳 |
| F-017–F-022 | 南浔：沿河街景管路线、宅院互动管内容、明信片管进度；场景导航适合有位置关系的展项；素材分工「全景-局部图-短视频-录音」；明信片和长卷把独立展项变成有结尾的参观 |
| F-023–F-030 | 云上茶席：分类展示 + 茶类测试 + 商品页 + 活动预约入口（**链接 404**）；温杯/投茶点击、注水长按；「测测你的本命茶」参考 MBTI，结果页给茶系/风味/冲泡提示；商品页展示茶品与价格，活动页含采茶/工坊参观 + 预约表单 |
| F-031–F-038 | 湖州三跳：舞台摆人物和乐器；观众认出唱的人/打板的人/伴奏的人并决定让谁上台；对应声部加进同一段表演；「抽掉三跳板」听有板声与无板声的差别；给出「给每个声部配角色→观众加减→放回合奏」结构 |
| F-039–F-047 | 来源：Meoo 应用创作大赛 → 湖州职业技术学院陈冉老师《信息可视化设计》课作业（选湖州非遗/地方文化主题，用 Meoo 做公开可访问、能互动的网页交互界面信息可视化作品）；老师定主题范围、学生去校内非遗展厅取材、受众/设备/互动自定，画草图→搭原型→试玩修改；全班 36 人、投稿 26 件；建议「先定能力，再找比赛」 |
| F-048–F-053 | 赛后整理线上作品集、对接校内展厅、与博物馆/非遗馆合作仍在探索；邀请评论与咨询小助理；12 月 14 日抽 1 位送 Meoo 包包（已过期） |

**外部核验要点（2026-12-16 抓取）**：

| 口径 | 外部来源给出什么 | 与源文/作品比对 |
|---|---|---|
| 三件作品可访问性 | `S2` 200（title「南浔古镇水乡文化」）；`S3` `/experience` 与根路径均 404；`S4` 200（`<title>meoo-app-name</title>` 为默认占位） | 源文称可公开访问；取证日一件已失联（核验项 6 ❌） |
| 南浔交互构件 | `S2` JS 包（约 42 万字符）命中「明信片」11 次、「长卷」7 次、「街景」2 次、「地图」1 次、「南浔」21 次 | 印证 F-017、F-019、F-022 的构件存在（未做端到端交互实测） |
| 三跳交互构件 | `S4` JS 包（约 227 万字符）命中「三跳板」14 次、「抽掉」3 次、「唱腔」7 次、「舞台」4 次、「乐器」2 次、「伴奏」4 次；文本写「拆成可独立开关的分轨……逐条试听、自由组合」「弦子、三弦与鼓板」；音源标注「CCTV空中剧院《十二月花名赋》实录 · 戴育莲 演唱」 | 印证 F-032–F-036；音源授权源文未提（核验项 10） |
| 云上茶席旁证 | `S5` 获奖页展示三等奖「交互页面设计 By 绳俊豪」链接到同一子域 `dypmueabazh9.meoo.info/products` | 同子域曾参赛获奖；路由与文章 `/experience` 不同，且当前全站 404（核验项 7 ⚠️） |
| 湖州三跳非遗 | `S7` 国务院公报第五批国家级非遗名录；`S8` 浙江省非遗网：国家级、第五批、2021-06-10 公布、曲艺、湖州市本级；`S12` 等补充「纤板书/三敲板、因三跳板得名」 | 文化背景属实（核验项 12 ✅） |
| 南浔古镇 | `S12` 湖州市政府网：江南六大古镇之一、国家 5A 级旅游景区、世界文化遗产等 | 文化背景属实（核验项 13 ✅） |
| 陈冉与教材 | `S9` 《信息可视化设计》陈冉、李方舟主编（全国艺术设计专业十三五规划教材），作者简介：湖州职业技术学院艺术设计学院；`S10` 维普作者简介：讲师，研究方向视觉传达设计、交互设计、信息可视化设计 | 身份与专业方向属实（核验项 14、15 ✅）；不覆盖具体课堂过程 |
| 大广赛 | `S11` 大广赛官网 + 多校 2026 年第 18 届参赛通知 | 赛事存在（核验项 16 ✅） |
| Meoo 大赛 | `S5` 公开可查为「全国高校 AI 应用创作大赛」（2026-08-25 至 10-15，四赛道） | 源文简称「Meoo 应用创作大赛」，名称口径略异（核验项 17 ⚠️） |
| Meoo 高校教学方案 | `S6` 阿里云 2026-11-17 稿：AI 应用创作赛事、行业实践课程（首批覆盖数字出版、软件应用开发、艺术设计等）、公益微课三类路径 | 「课赛结合」语境合理（核验项 18 ✅） |

## 2. 洞察（I 阶段）：5 条四元组（I1–I5）

| 编号 | 洞察 | 现象依据 | 根因（推断） | 影响 | 行动 |
|---|---|---|---|---|---|
| I-1 | 展厅不是把素材搬上网，先给素材派交互职责 | F-011–F-012、F-017、F-021 | 素材擅长的信息类型不同；先写「素材→职责」映射再画页面，信息架构才有依据（T-002） | 堆瀑布流/轮播会变成「网盘」 | 开工前填素材—职责表；无职责素材删或再加工 |
| I-2 | 「可听」的关键是可拆可对照，不是加背景音乐 | F-033–F-037；`S4` JS 文本 | 听觉展项需「可分辨声部 + 可执行开关 + 同一段对照回放」（T-005） | 只加配乐→声音成装饰，听不懂结构 | 拆 3–5 分轨，配可辨认角色，做减法对照；验收「关掉一个能听出区别」 |
| I-3 | 进度感让独立展项变成一次有终点的参观 | F-017、F-022；`S2` JS 命中 | 收集物（明信片）+ 终局（长卷）提供隐含路线与终点（T-001 第三层） | 无进度→观众看一两个点就走 | 设与内容相关的收集物与终局展示；不用无意义积分 |
| I-4 | 从展示到体验站：后续入口排认知之后 | F-024–F-030（**源文描述，未能复核**） | 价值链：认知→自我关联（测试）→兴趣对象→行动；测试把公共知识转成个人信息（T-007、T-008） | 开屏卖货折损信任；只展示不留入口「看完就没了」 | 先分类/流程→测试→商品/活动/预约；结果页给匹配+解释+提示 |
| I-5 | 课赛结合：先定能力，再找能接住作业的比赛 | F-041、F-043–F-048 | 先找比赛再倒推会让课程变成填赛制模板；作业本身有可评价产出，投稿是副产品（T-009、T-010） | 只到交稿评分→作品停在硬盘里，学生不知为谁而做 | 六步：定能力→主题范围→取材现场→学生自定受众/设备/互动→四次迭代→对接赛制；配作品集与回流 |

> 现象均回指 F 编号；根因与行动为编者推断（T 编号见台账 §5）。与知识包 [insights.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/insights.md) 同源。

## 3. 萃取（E 阶段）：12 条构造物、1 个模式、1 个 Skill

### 3.1 构造物（T-001–T-012）

| 编号 | 构造物 | 一句话用法 |
|---|---|---|
| T-001 | 三层展厅交互分配表 | 路线层（导航）/ 内容层（分层与多媒体）/ 进度层（收集与收尾） |
| T-002 | 素材—职责对照表 | 全景→空间、局部图→对照、短视频→连续动作、录音→人声、文字→名称/背景 |
| T-003 | 场景导航选型表 | 街景 / 地图 / 空间示意图的适用条件与入口设计 |
| T-004 | 交互构件选型表 | 场景导航 / 流程模拟 / 趣味测试 / 可拆声部 / 收集进度 / 后续入口；先选 1 个主构件 |
| T-005 | 可拆声部设计表 | 选实录→拆 3–5 分轨→配视觉角色→加减→减法对照→回放合奏 |
| T-006 | 流程模拟手势分配表 | 点击（瞬时动作）/ 长按（持续动作）/ 拖动（选放）+ 可见提示 |
| T-007 | 趣味测试设计表 | 题目来源 + 结果页三件套（匹配对象 / 特征解释 / 可执行提示） |
| T-008 | 后续入口三段表 | 认知 → 自我关联 → 行动；入口不与主内容抢位 |
| T-009 | 课赛结合设计表 | 定能力→定主题→取材→学生自定→四次迭代→找比赛 |
| T-010 | 作业规格五要素表 | 主题范围 / 受众 / 设备 / 交互要求 / 交付与公开性 |
| T-011 | 展厅验收 12 项清单 | 入口、目录、素材职责、总览先于细节、主构件、即时反馈、进度、可对照、测试结果页、后续入口顺序、设备、吃亏标题/死链 |
| T-012 | 引用与核验提示表 | 死链、单源数字、未给链接的产物、过期活动、厂商引导与音源授权口径 |

### 3.2 可复用模式：「素材职责分层」（G3）

- 成熟度 **L1-draft（单案例待验证）**；写入知识包 `patterns.md`。
- 六步：素材职责盘点（T-002）→ 选三层骨架（T-001）→ 选 1 个主构件（T-004）→ 做可对照反馈（T-005/6/7）→ 排后续入口（T-008）→ 试玩与验收（T-011 + 18 项检查）。
- 检验标准 7 条；反模式 5 条（瀑布流网盘、先画框架再塞素材、可听=背景音乐、无终点或积分榜、开屏卖货/只展示不留入口）+ 1 条教学场景反模式；陷阱 8 条（占位标题 `meoo-app-name`、链接会过期、代码命中≠体验好、游戏化≠积分榜、测试缺下一步、音源授权未声明、课堂数字别当基准、厂商引导与过期活动）。
- 迁移：校史/校园导览、企业展馆/开放日、产品发布/品牌故事站、课程作品集、课堂教学五场景；明确了不要照搬的部分（湖州题材与 CCTV 音源、36 人/26 件指标）。

### 3.3 原生 Skill：`online-exhibition-design`（v1.0.0，L1）

- 位置：`.agents/skills/online-exhibition-design/SKILL.md`；TOML 镜像 `.meta/toml/.agents/skills/online-exhibition-design/SKILL.toml`；`writes-state: false`（纯文档 SOP，无 scripts）。
- 六步流程：S1 定主题、受众与设备 → S2 素材职责盘点 → S3 搭三层导览 → S4 选 1 个主交互构件并做可对照反馈 → S5 排后续入口 → S6 试玩验收与发布收口。
- 含决策树、检验标准 6 条、反模式 5 条、Gotchas 10 条、错误处理 8 类、安全检查清单 14 项、变更记录。
- 四处登记：`README.md` 完整 Skill 103→104 + 新增一行；`02-skills.md` 103→104 + 新增一行；`CHANGELOG.md` 新增 v1.132；新建 TOML 镜像。
- 去重判定：与 `frontend-design`（网页视觉）、`teaching-game-design-gate`（教学游戏玩法验收）、`contest-playbook`（比赛规则拆解）、`ui-screenshot-review`（UI 截图走查）、`vendor-case-claim-audit`（案例数字审计）、`wechat-public-okf`（文章→OKF 产线）边界分明——本技能只管「素材→展厅交互」的设计方法与验收，不做平台功能评测、教学效果承诺或比赛规则解读。

## 4. 对抗审查（V 阶段）：22 项 P0 核验与修正

结果：**14 ✅ / 7 ⚠️ / 1 ❌**（完整表见知识包 [references/verification.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/references/verification.md)）。

### 4.1 分布

| 结论 | 项号 | 要点 |
|---|---|---|
| ✅ 14 项 | 1、2、3、4、5、8、9、10、12、13、14、15、16、18 | 源文 200、三要素一致、体量结构与 F 忠实；南浔 200 且 JS 命中明信片/长卷/街景/地图；三跳 200 且 JS 命中三跳板/抽掉/舞台/乐器/伴奏；湖州三跳为国家级非遗；南浔古镇 5A/世界文化遗产；陈冉身份与教材；大广赛存在；Meoo 高校教学方案存在 |
| ⚠️ 7 项 | 7、11、17、19、20、21、22 | 云上茶席同子域获奖旁证但路由不同且当前 404；茶席交互无法复核；赛事全称/赛程口径与源文简称略异；36 人/26 件单源；线上作品集与展厅回流单源且无链接；厂商官微+已过期抽奖；全文无价格/模型/耗时/访问/效果数据 |
| ❌ 1 项 | 6 | 云上茶席 `/experience` 与根路径取证日均 404 → `status: flagged` 触发项 |

### 4.2 审查发现与采纳修正

1. **死链显式降级**：云上茶席全部交互描述标注「源文描述，未能复核」，概念文档不作为可复现示例；index 顶部、00 概览、01 作品页、I-4、Skill 硬约束同步落实（不把 404 描述写成实测）。
2. **课堂数字单源**：36 人 / 26 件不换算「投稿率」等衍生指标；线上作品集、校内展厅对接、博物馆合作写成「源文称，进行中/探索中」；`status: flagged`。
3. **三档口径区分**：正文统一「页面可核 / 源文描述 / 未能复核」三档；页面可核仅到「静态 HTML 与 JS 包文本命中」，并写明「未做端到端交互实测」。
4. **页面标题占位**：三跳 `<title>` 为默认 `meoo-app-name`，写入 Gotchas 与验收清单第 12 项（发布前查标题/分享标题）。
5. **违规外推阻断**：全文无任何成本/耗时/效果数据（核验项 22）；「课赛结合」写成作者建议而非被验证教学法；音源写明「页面写明」，不替平台背书版权授权。
6. **活动时效与厂商属性**：12 月 14 日抽奖已截止、文末含咨询小助理引导，写入引用口径与安全检查清单。
7. **赛事名称口径**：正文保留源文简称并补注公开全称「全国高校 AI 应用创作大赛」，不据此声称三件作品均获奖（仅见同子域三等奖旁证）。

## 5. 闭环与交付物（C 阶段）

### 5.1 交付物清单

| 产物 | 路径 | 规模 |
|---|---|---|
| OKF 知识包 | `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/` | 14 文件（index / log / insights / patterns + concepts 6 + references 4），不设 examples |
| 子模块索引同步 | `doc/bundles/index.md`、`jishu/index.md`、`jishu/ai/index.md`、`jishu/ai/ecosystems/index.md`、`miaowu/index.md`、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt` | 见 §5.2 门禁复跑（与并行会话合并计数） |
| 原生 Skill | `.agents/skills/online-exhibition-design/SKILL.md` | 10 节，v1.0.0，L1，质量门 100/100 |
| Skill 登记面 | `.agents/skills/README.md`、`.agents/contract/capability-registry/02-skills.md`、`.agents/skills/CHANGELOG.md`（v1.132）、`.meta/toml/.agents/skills/online-exhibition-design/SKILL.toml` | 完整 Skill 103→104 |
| 复盘报告 | `docs/retrospective/reports/research/knowledge-content/retrospective-meoo-online-exhibition-20261216.md` + TOML 镜像 + 目录索引/README | 本文件 |

> **提交状态**：用户未要求提交，本会话**未执行 git add / commit / push**。**据实记录并发**：同窗口并行会话的主仓提交 `edc0eafb1`（新增 8 个原生 Skill）与子模块提交 `5c676288`（新增 8 个知识包并同步五级索引计数）已扫入本任务的主体文件与 Skill；本会话后续修正的 4 处链接、`log.md`、本报告与目录索引增量仍在工作区（未暂存），未回退、未改动其他会话内容。

### 5.2 门禁复跑

| 门 | 结果（2026-12-16 复跑快照） |
|---|---|
| `check-bundles-index.py`（子模块） | ✅ `9 域 / 65 组 / 787 束，frontmatter、计数行、节标题、分组表、toctree 五面一致` |
| `check-toctrees.py`（子模块） | ✅ `全部 index.md 引用有效，所有内容文档均可达` |
| `check-asset-baseline.py`（子模块） | ✅ `基线口径一致，规模数字无矛盾，行尾归一自证成立`（total_bundles=787） |
| `check-skill-quality.py --path .agents/skills/online-exhibition-design --verbose` | ✅ **100/100、32 项全 PASS** |
| `check-skill-registration.py`（主仓） | ✅ `count_drift=0，cross_surface=0，unregistered_native=0，toml_drift=0，changelog_missing=0`（复跑时点两个登记面均为「完整 Skill 110 个」；并发会话的同日新增技能均已登记） |
| `check-links.py`（知识包，子模块 cwd） | ✅ 14 个 md、105 条内联链接（本地 92 / 外部 13 未检）、frontmatter 路径全部有效、0 断链 |
| `check-links.py`（主仓本束技能+报告+目录索引） | ✅ 4 个 md、35 条本地引用全部存在、frontmatter 路径全部有效、0 断链（跳过 1 条散文化 source） |

> 计数说明：`787 束`、`完整 Skill 110 个` 等是复跑时点快照；同日并行会话持续新增束与技能，本束只新增自己的目录与索引行，最终以各门当次输出为准。本束落盘时的 Skill 表头变化为 `103→104`（`CHANGELOG.md` 记为 v1.132），随后并行会话继续递增至 110。

## 6. 行动项

1. **想动手**：按 Skill S1–S6 走一遍——先填素材—职责表（T-002），再从交互构件里选 1 个主构件，别一次全上。
2. **做可听展项**：按 T-005 把一段可合法使用的实录拆 3–5 个分轨，做减法对照；验收「关掉一个能听出区别」。
3. **做体验站**：按 T-008 排入口——分类/流程 → 测试 → 商品/活动/预约；不要开屏就卖。
4. **是老师**：按 T-009 先定能力再找比赛，用 T-010 写清作业规格五要素；不要把 36 人/26 件当自己的指标。
5. **对外引用**：按 T-012 标清三档口径（页面可核 / 源文描述 / 未能复核）；不写源文没有的访问/转化/教学效果数字；注明 12 月 14 日抽奖已过期。
6. **二次核验**：云上茶席链接恢复或学院公开课程材料/作品集后，按 verification 触发条件复跑核验项 6、7、11、19、20。
7. **要沉淀**：模式「素材职责分层」现有 `validation_count: 1`；在第二个主题/团队实跑成功后再考虑升 L2 或入方法论模式库。

## 7. 产物索引

- 知识包总索引：[miaowu-online-exhibition-guide/index.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/index.md)
- 事实台账：[references/source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/references/source-ledger.md)
- 核验记录：[references/verification.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/references/verification.md)
- 知识地图：[references/knowledge-map.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/references/knowledge-map.md)
- 洞察与模式：[insights.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/insights.md) · [patterns.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/patterns.md)
- 概念教程：[concepts/index.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-online-exhibition-guide/concepts/index.md)
- 原生 Skill：[online-exhibition-design/SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/online-exhibition-design/SKILL.md)
