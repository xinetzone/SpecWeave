---
status: "completed"
version: "1.0"
---

# 秒悟 Meoo「安巡智眼」安全巡检案例博文 → OKF Wiki 教程 Spec

## Why

微信公众号「秒悟Meoo」（账号 `gh_56db2b150d94`，发布方即平台方）2026-12-09 19:05（CST）发布公开文章《告别「群聊式」问题反馈：高铁技师用 Meoo 搭建「智能工单」！》，正文约 1,980 字 / 25 段 / 17 图。文章讲述在宜涪高铁重庆段站前四标施工现场，中铁三局集团第六工程有限公司一位电力高级技师用 Meoo 零代码搭建微信小程序「安巡智眼」，把微信群「随手拍」隐患反馈接进「识别 → 下发 → 签收 → 整改 → 验收 → 销号」闭环；核心方法为知识底座三层（法规 → 21 个专项模块 → 判定要点）+ 强制条款挂载铁律 + 四道防线（置信度可见 / 一键纠偏 / 防幻觉开关 / 人工审核闸）。

按 `seven-concepts-cmd`（R→I→E→V→C 知识沉淀链路）转化为 OKF v0.2 知识包，归入 `jishu/ai/ecosystems/miaowu/` 分组。

## 内容敏感度预检

**结论：公开内容（Public）**。信源为公开发布的微信公众号文章，URL 不含 `share?code=`/`token=` 等访问控制参数，无登录墙；本地 `Invoke-WebRequest` 单通道取到完整正文（4,010,109 字节 HTML，正文 1,980 字）。→ 标准工作流，spec 位于 `.trae/specs/okf-wiki-ecosystem/`，产出物位于 `projects/awesome-okf-xs/doc/bundles/`。

## 归属判定

**结论：`jishu/ai/ecosystems/miaowu/miaowu-anxun-zhiyan-case/`**（⚙️ 技术域 / AI 与大模型 / 厂商与开源社区生态 / 秒悟 Meoo）

### 候选位置对照表

| 候选位置 | 判定 | 理由 |
|---|---|---|
| `jishu/ai/ecosystems/miaowu/miaowu-anxun-zhiyan-case/` | ✅ 采纳 | 与同分组既有 14 束同属 Meoo 平台生态；本束补齐「一线安全巡检闭环」案例面 |
| `sheke/industry/` | ❌ 排除 | 该处为 AI 行业与商业趋势分析；本文是单案例实践拆解，非行业趋势报道 |
| `jishu/ai/products/` | ❌ 排除 | 该处为面向终端任务的 AI 产品教程；本文主体是现场流程与防幻觉做法，非平台产品教程 |
| 新建分组 | ❌ 禁止 | 单篇博文不允许新建分组 |

### 同主题查重

全库检索 `miaowu|秒悟|Meoo|巡检|隐患|安巡智眼|安全`：既有 14 束主题分别为「怎么搭」「按阶段选 Skill」「平台共创计划」「创作者激励」「平台能力全景」「单案成交」「接单教程」「云服务就绪」「微信小程序上线案例」「CLI 与开放平台」「双端小程序」「小程序发布指南」「AI 客服与工单升级」「软件交付提效」。**无「一线安全巡检 / 隐患闭环 / 条款锚定防幻觉」主题** → 新建 bundle。

## 骨架判定（操作可复现性两问）

1. 博文是否有读者可照做的安装/配置/代码/实测流程？→ **否**：只有产品流程叙述（拍照→识别→五步流转）与做法描述（专项模块、四道防线），**无命令、无配置片段、无接口、无模型参数、无输入输出**。
2. 这些流程是否经作者实测、具备可复现性（有版本、有输入输出、有步骤顺序）？→ **否**：无实测样本、无总体准确率、无评测脚本；「95% 置信度」为单例；平台界面与模型会变化。

第 2 问为「否」→ **不设 `examples/`**。骨架：`index.md + log.md + concepts/ + references/`（另含 `insights.md`、`patterns.md` 承载 I/E 阶段产出）。

## What Changes

- 新增 OKF bundle：`doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-anxun-zhiyan-case/`
  - `index.md` + `log.md` + `concepts/`（6 篇 + index）+ `references/`（3 篇 + index）+ `insights.md` + `patterns.md`
  - 不设 `examples/`（无可复现流程）
- 更新 `jishu/ai/ecosystems/miaowu/index.md`：description、bullet 与 toctree 追加条目
- 更新 `jishu/ai/ecosystems/index.md`：120→121，miaowu 表行 14→15、description 追加
- 更新 `jishu/ai/index.md`：326→327，ecosystems 行 120→121
- 更新 `jishu/index.md`：ai 行 326→327
- 更新 `doc/bundles/index.md`：`total_bundles` 777→778、计数行 777→778、mermaid jishu 575→576、jishu 节标题 575→576、ai 表行 326→327
- 更新 `doc/index.md` 与 `README.md`：三处规模数字 777→778（含 badge、AI 代表行束数 326→327、jishu 行 575→576）
- 更新 `doc/bundles-knowledge-system.md`：777→778
- 更新 `doc/_search/okf-userdict.txt`：新增 安巡智眼 / 宜涪高铁 / 站前四标 / 防幻觉
- 新增 `.agents/skills/ai-field-inspection-closed-loop/`（E 阶段可复用 Skill）并完成四处登记

## 事实基础

共 61 条（F-001–F-061），详见 [facts.md](facts.md)；另有编者构造物 T-001–T-010 显式分层。信源 S1–S15。

**核验结果：P0 共 22 项 → 14 ✅ / 6 ⚠️ / 2 ❌**。❌ 项为：① 项 9 示范条款编号误引（源文把圆盘锯条文写作 JGJ 33-2012 第 8.2.1 条；核验 8.2 为混凝土搅拌机、圆盘锯在 10.3 节，10.3.1 为强制性条文）；② 项 17 核心成效数字（300 条 / 23 条 / 7.7% / 41 人 / 30 分钟→2-3 分钟）无独立出处 → `status: flagged`。⚠️ 项含主创者身份、GB 50720 改名换号、隐患分级口径、95% 示例置信度、21 模块与四道防线无效果数据、引文出处不可独立查看。

## ADDED Requirements

### Requirement: Bundle 根索引
`index.md` frontmatter 含 `okf_version`/`type`/`title`/`description`/`tags`/`generated`/`verified`/`status`/`stale_after`/`sources`（S1 文章 + S2/S3 官方文档 + S4/S7/S12 核验源）；正文含「厂商自述数据提示」「勘误提示」「三句话先记住」「与同组各束的分工」「已知边界」，并显式声明不设 `examples/` 及条款编号勘误。

### Requirement: 概念文档（concepts/，6 篇）
- `00-overview.md`：一页速览（关键数字对照表、五段结构、三句话、读者路径）
- `01-pain-and-entry.md`：现场三痛点（写不规范 / 依据难查 / 进度易丢）与载体选择（为什么是微信小程序）
- `02-ai-inspection-and-workflow.md`：识别五要素、圆盘锯示范与条款编号勘误、耗时对比单源边界、五步流转
- `03-anti-hallucination.md`：知识底座三层、三类误判、四道防线、「副驾驶」原则、置信度怎么读
- `04-pilot-results-and-boundaries.md`：试运行数据、7.7% 三层解读、一线变化、八条边界与对外引用写法
- `05-adoption-checklist.md`：可复制性四问、四步路线、22 项检查清单（A–E）、三类指标、停止条件

### Requirement: 信源登记与核验（references/）
- `source-ledger.md`：S1–S15 信源台账 + F-001–F-061 + T-001–T-010 + 7 项放弃核验 + 5 条口径提醒
- `verification.md`：P0 核验报告（22 项：14✅/6⚠️/2❌）+ 勘误两条
- `knowledge-map.md`：三层知识地图、5 条四元组洞察（I1–I5）、4 条脱平台迁移实践（M1–M4）、`examples/` 两问判定

### Requirement: 洞察与模式
- `insights.md`：5 条四元组洞察（现象 / 机制假设 / 影响 / 行动 / 反常识）
- `patterns.md`：1 个可迁移模式「条款锚定四防线」，含适用边界、触发条件、6 步做法、检验标准、5 条反模式、7 条 Gotchas、4 条跨域迁移

### Requirement: 可复用 Skill
- 新增 `.agents/skills/ai-field-inspection-closed-loop/`，完成四处登记（README、02-skills、CHANGELOG、`.meta/toml`）并通过质量门与登记面检查

## 质量门

| 门 | 判据 | 结果 |
|---|---|---|
| G1 | 事实无因果词、可追溯、≥20 条 | 61 条，逐条挂信源 |
| G2 | 洞察≥3 条且四元组完整 | 5 条 |
| G3 | 模式含触发/步骤/≥3 反模式/检验/迁移 | 1 个，L1-draft（单源待复测）；已独立入库方法论模式库 [clause-anchored-four-defenses.md](../../../../docs/retrospective/patterns/methodology-patterns/ai-collaboration/clause-anchored-four-defenses.md)（入库版扩充为 7 条反模式、12 项检查清单、6 条 V 意见） |
| V | 四视角审查≥5 条具体意见，采纳≥2 条 | 见 review.md |
| C | 显式文件列表、子模块先提交、不 push | 见 tasks.md |
