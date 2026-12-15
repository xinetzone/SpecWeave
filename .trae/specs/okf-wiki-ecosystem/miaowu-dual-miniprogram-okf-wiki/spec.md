---
status: "in_progress"
version: "1.0"
---

# 秒悟 Meoo 双端小程序（微信 + 支付宝）博文 → OKF Wiki 教程 Spec

## Why

微信公众号「秒悟Meoo」（账号 `gh_56db2b150d94`，发布方即平台方）2026-11-24 16:26（CST）发布公开文章《Meoo 新增支付宝小程序制作，一条命令，双端构建发布！》，正文约 1515 字，宣布 Meoo 小程序能力支持构建支付宝小程序、新建项目可双端构建、已有微信项目可在原项目拓展支付宝版、AppID 配置与授权内建、社区新增小程序产物预览，并附一条活动规则。

按 `seven-concepts-cmd`（R→I→E→V→C 知识沉淀链路）转化为 OKF v0.2 知识包，归入 `jishu/ai/ecosystems/miaowu/` 分组。

## 内容敏感度预检

**结论：公开内容（Public）**。信源为公开发布的微信公众号文章，URL 不含 `share?code=`/`token=` 等访问控制参数，无登录墙；本地 curl 单通道取到完整正文（3966711 字节 HTML，正文 1515 字）。→ 标准工作流，spec 位于 `.trae/specs/okf-wiki-ecosystem/`，产出物位于 `projects/awesome-okf-xs/doc/bundles/`。

## 归属判定

**结论：`jishu/ai/ecosystems/miaowu/miaowu-dual-miniprogram/`**（⚙️ 技术域 / AI 与大模型 / 厂商与开源社区生态 / 秒悟 Meoo）

### 候选位置对照表

| 候选位置 | 判定 | 理由 |
|---|---|---|
| `jishu/ai/ecosystems/miaowu/miaowu-dual-miniprogram/` | ✅ 采纳 | 与同分组既有 10 束同属 Meoo 平台生态；本束补齐「同一作品跨两个小程序渠道」的能力面 |
| `sheke/industry/` | ❌ 排除 | 该处为 AI 行业与商业趋势分析；本文是平台能力发布 + 操作口径，非行业趋势 |
| `jishu/ai/products/` | ❌ 排除 | 该处为面向终端任务的 AI 产品教程；本文主体是发布链路而非产品功能面 |
| 新建分组 | ❌ 禁止 | 单篇博文不允许新建分组 |

### 同主题查重

全库检索 `miaowu|秒悟|Meoo|支付宝小程序|双端`：既有 10 束主题分别为「怎么搭」「按阶段选 Skill」「平台共创计划」「创作者激励」「平台能力全景」「单个案成交」「接单教程」「云服务就绪」「微信小程序上线案例」「CLI 与开放平台」。**无「跨渠道（微信↔支付宝）复刻与分账」主题** → 新建 bundle。

## 骨架判定（操作可复现性两问）

1. 博文是否有读者可照做的安装/配置/代码/实测流程？→ **部分有**：给出授权三步（切换渠道 / 填 AppID + 扫码授权 / 预览）与已有项目拓展两路径，属 UI 配置步骤，**无命令、无代码、无版本号**。
2. 这些流程是否经作者实测、具备可复现性（有版本、有输入输出、有步骤顺序）？→ **否**：文章为平台方发布稿，未披露实测记录、输入输出与失败样本；复现需真实小程序账号与主体资质。

第 2 问为「否」→ **不设 `examples/`**。骨架：`index.md + log.md + concepts/ + references/`（另含 `insights.md`、`patterns.md` 承载 I/E 阶段产出）。

## What Changes

- 新增 OKF bundle：`doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-dual-miniprogram/`
  - `index.md` + `log.md` + `concepts/`（6 篇 + index）+ `references/`（3 篇 + index）+ `insights.md` + `patterns.md`
  - 不设 `examples/`（无实测可复现流程）
- 更新 `jishu/ai/ecosystems/miaowu/index.md`：束数 10→11，bullet 与 toctree 追加条目、description 更新
- 更新 `jishu/ai/ecosystems/index.md`：116→117，miaowu 表行 10→11
- 更新 `jishu/ai/index.md`：322→323，ecosystems 行 116→117
- 更新 `doc/bundles/index.md`：`total_bundles` 773→774、mermaid jishu 节点、jishu 节标题 571→572、ai 表行 322→323
- 更新 `doc/index.md` 与 `README.md`：三处规模数字 773→774（含 badge、AI 代表行束数）
- 新增 `.agents/skills/dual-channel-miniprogram-parity/`（E 阶段可复用 Skill）并完成四处登记

## 事实基础

共 46 条（F-001–F-046），详见 [facts.md](facts.md)；另有编者推断 T-001–T-008 显式分层。信源 S1–S9（S9 为本地仓内二手文档）。

**核验结果：P0 共 15 项 → 10 ✅ / 4 ⚠️ / 1 ❌**。❌ 项为标题「一条命令」与正文/官方文档不符；⚠️ 项含更新日志日期晚于文章、备案顺序口径差异、未备案受限上架窗口缺失、第三方媒体四端口径拔高。

## ADDED Requirements

### Requirement: Bundle 根索引
`index.md` frontmatter 含 `okf_version`/`type`/`title`/`description`/`tags`/`generated`/`verified`/`status`/`stale_after`/`sources`（S1 文章 + S2/S3/S4 官方核验源）；正文含「三句话先记住」「与同组各束的分工」「已知边界」，并显式声明「平台能力均为厂商口径」。

### Requirement: 概念文档（concepts/，6 篇）
- `00-overview.md`：发布事实层（时间线、四类能力、与官方日志的时间差）
- `01-dual-build-model.md`：一份代码两渠道的构建模型（共享面 / 独立面）
- `02-bind-appid-and-auth.md`：AppID 绑定与扫码授权（两条拓展路径 + 四类失败处置）
- `03-cross-channel-parity.md`：能力差异与真机验收（登录态不互通、接口差异、验收口径）
- `04-filing-boundary.md`：备案边界（微信备案 vs 支付宝 ICP 备案、受限上架窗口、五环节时限）
- `05-community-and-checklist.md`：社区展示前置条件与双端上线检查清单

### Requirement: 信源登记与核验（references/）
- `source-ledger.md`：F-001–F-046 事实台账（单唯一台账，不设第二份副本）
- `verification.md`：P0 核验表 + 勘误四张清单 + 口径冲突并置
- `knowledge-map.md`：骨架判定、归属对照、三层知识拆分与信源距离判定

### Requirement: 洞察与模式
- `insights.md`：≥5 条四元组洞察（陈述 / 证据 F 编号 / 反常识 / 行动）
- `patterns.md`：1 个可迁移模式「四账分账」，含触发边界、步骤、≥3 条反模式、检验标准与跨域迁移

## 质量门

| 门 | 判据 | 结果 |
|---|---|---|
| G1 | 事实无因果词、可追溯、≥20 条 | 46 条，逐条挂信源 |
| G2 | 洞察≥3 条且四元组完整 | 5 条 |
| G3 | 模式含触发/步骤/≥3 反模式/检验/迁移 | 1 个，L1（单源待复测） |
| V | 四视角审查≥5 条具体意见，采纳≥2 条 | 见 review.md |
| C | 显式文件列表、子模块先提交、不 push | 见 tasks.md |
