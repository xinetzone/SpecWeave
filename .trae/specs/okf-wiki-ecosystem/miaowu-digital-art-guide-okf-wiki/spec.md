---
status: "completed"
version: "1.0"
---

# 秒悟 Meoo「数字艺术动画」教程博文 → OKF Wiki 教程 Spec

## Why

微信公众号「秒悟Meoo」（账号 `gh_56db2b150d94`，发布方即平台方）2026-12-03 15:28（CST）发布公开文章《小红书刷屏的数字艺术，用 Meoo 就能做！（附提示词）》，正文约 14,613 字符 / 224 段 / 8 图 / 1 内嵌视频，含 4 段完整提示词。文章以「三种方式」教读者用 Meoo 做数字艺术动画：只给提示词（《捕梦网》七段式提示词）、提示词 + 参考图（《MoonFishing》/《Moonlight Garden》/《琴上星河》）、只给参考视频（《月流》复刻 + 改稿）；核心方法为「开篇三件事」+「可复现三件套」+「零 UI 与禁止清单」+「避坑清单与验收检查点」。

按 `seven-concepts-cmd`（R→I→E→V→C 知识沉淀链路）转化为 OKF v0.2 知识包，归入 `jishu/ai/ecosystems/miaowu/` 分组。

## 内容敏感度预检

**结论：公开内容（Public）**。信源为公开发布的微信公众号文章，URL 不含 `share?code=`/`token=` 等访问控制参数，无登录墙；本地 `Invoke-WebRequest` 单通道取到完整正文（4,167,101 字节 HTML，正文 14,613 字符）。→ 标准工作流，spec 位于 `.trae/specs/okf-wiki-ecosystem/`，产出物位于 `projects/awesome-okf-xs/doc/bundles/`。

## 归属判定

**结论：`jishu/ai/ecosystems/miaowu/miaowu-digital-art-guide/`**（⚙️ 技术域 / AI 与大模型 / 厂商与开源社区生态 / 秒悟 Meoo）

### 候选位置对照表

| 候选位置 | 判定 | 理由 |
|---|---|---|
| `jishu/ai/ecosystems/miaowu/miaowu-digital-art-guide/` | ✅ 采纳 | 与同分组既有束同属 Meoo 平台生态；本束补齐「生成艺术动画 / p5.js 提示词」面 |
| `jishu/ai/practice/` | ❌ 排除 | 该处为工程实践与行业洞察；本文是单平台教程文拆解，非行业研究 |
| `jishu/ai/products/` | ❌ 排除 | 该处为面向终端任务的 AI 产品工具；本文主体是提示词方法与创作流程 |
| 新建分组 | ❌ 禁止 | 单篇博文不允许新建分组 |

### 同主题查重

全库检索 `miaowu|秒悟|Meoo|数字艺术|生成艺术|p5.js|p5js|Canvas`：同组既有束管的是小程序、交付提效、安全巡检、知识短片（Vibe 视频）等；**无「数字艺术动画 / 生成艺术提示词」主题** → 新建 bundle。与 `miaowu-vibe-video-guide` 的边界：对方把代码动画**录成知识短片**（分镜时间轴 + 模板变量 + 片头片尾），本束做**实时交互的生成艺术动画**（三档输入 + 七段骨架 + 可复现三件套）。

## 骨架判定（操作可复现性两问）

1. 博文是否有读者可照做的安装/配置/代码/实测流程？→ **部分**：有 4 段可直接复制的提示词文本，但无安装命令、配置文件、接口或可运行代码（F-008、F-013）。
2. 这些流程是否经作者实测、具备可复现性（有版本、有输入输出、有步骤顺序）？→ **否**：无成片链接、无源码、无成功率、无模型版本号；平台界面与模型会变。

第 2 问为「否」→ **不设 `examples/`**。骨架：`index.md + log.md + concepts/ + references/`（另含 `insights.md`、`patterns.md` 承载 I/E 阶段产出）。

## What Changes

- 新增 OKF bundle：`doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-digital-art-guide/`
  - `index.md` + `log.md` + `concepts/`（6 篇 + index）+ `references/`（3 篇 + index）+ `insights.md` + `patterns.md`
  - 不设 `examples/`（无可复现示例）
- 更新 `jishu/ai/ecosystems/miaowu/index.md`：description、bullet 与 toctree 追加条目
- 更新 `jishu/ai/ecosystems/index.md`：miaowu 表行 16→17、description 追加
- 更新 `jishu/ai/index.md`：ai 束数、ecosystems 行
- 更新 `jishu/index.md`：ai 行束数
- 更新 `doc/bundles/index.md`：`total_bundles`、计数行、mermaid jishu 节点、jishu 节标题、ai 表行（在并发在途改动基础上顺延）
- 更新 `doc/index.md` 与 `README.md`：规模数字（含 badge、AI 代表行束数、jishu 行束数）
- 更新 `doc/bundles-knowledge-system.md`：总数
- 更新 `doc/_search/okf-userdict.txt`：新增 数字艺术动画 / 生成艺术 / 捕梦网 / 星月流 等
- 新增 `.agents/skills/generative-art-prompt-design/`（E 阶段可复用 Skill）并完成四处登记
- 新增方法论模式 `docs/retrospective/patterns/methodology-patterns/ai-collaboration/generative-art-prompt-contract.md` 及伴生 TOML 与三处索引登记
- 新增复盘报告 `docs/retrospective/reports/research/knowledge-content/retrospective-meoo-digital-art-20261216.md` 及伴生 TOML 与 README/index 登记

## 事实基础

共 44 条（F-001–F-044），详见 [facts.md](facts.md)；另有编者构造物 T-001–T-012 显式分层。信源 S1–S7。

**核验结果：18 项 P0 → 14 ✅ / 4 ⚠️ / 0 ❌**。⚠️ 项：① 项 6「极致模式」未获官方文档印证（`S2`/`S3` 检索不到模式名，「极致」仅出现在模型文案）；② 项 9「数字艺术动画 = p5.js 动画」为窄化定义（p5.js 只是创意编程库之一）；③ 项 11「小红书刷屏」无独立热度证据；④ 项 17 参考图/效果图授权未声明。核验确认：三个模型名在 `S3` 均存在（Qwen4-Max 还写明支持图片/视频输入）；`S2` 确认「支持上传附件（图片/视频/文件）」与调整需求/版本回滚/版本对比；全文无成本、成功率、作品链接或源码。

## ADDED Requirements

### Requirement: Bundle 根索引
`index.md` frontmatter 含 `okf_version`/`type`/`title`/`description`/`tags`/`generated`/`verified`/`status`/`stale_after`/`sources`（S1–S5）；正文含「口径提示」「勘误式提醒」「三句话先记住」「与同组各束的分工」「已知边界」，并显式声明不设 `examples/`。

### Requirement: 概念文档（concepts/，6 篇）
- `00-overview.md`：一页速览（关键数字对照表、五段结构、三句话、读者路径、同组分工）
- `01-three-ways.md`：三档输入一览与选择判据、「开篇三件事」模板、参考图两种用法、参考视频复刻与单变量迭代、模型与模式引用边界
- `02-prompt-anatomy.md`：《捕梦网》七段结构表（含关键约束与 F 编号）、七段骨架提炼、可复现三件套
- `03-reference-driven.md`：三个例子对比、底图约束五句否定式、参数化模板、6 条返工教训、验收检查点写法
- `04-boundaries-and-trust.md`：四层可信度分层、18 项 P0 核验摘要、术语门槛表、空白清单、版权红线、对外引用写法
- `05-adoption-checklist.md`：选档三问、五步入门路线、24 项自查清单（A–E）、停止条件、反模式速记

### Requirement: 信源登记与核验（references/）
- `source-ledger.md`：S1–S7 信源清单 + F-001–F-044（页面事实 14 + 源文主张 30）+ T-001–T-012
- `verification.md`：18 项 P0 核验（14✅/4⚠️/0❌）+ 五条结论 + 复核触发条件
- `knowledge-map.md`：三层知识地图、5 条洞察索引、4 条脱平台迁移实践（M1–M4）、`examples/` 两问判定

### Requirement: 洞察与模式
- `insights.md`：5 条四元组洞察（现象 / 机制假设 / 影响 / 行动 / 反常识）
- `patterns.md`：1 个可迁移模式「生成艺术提示词契约」，含适用边界、触发信号、6 步做法、检验标准、5 条反模式、7 条 Gotchas、4 条跨场景迁移

### Requirement: 可复用 Skill
- 新增 `.agents/skills/generative-art-prompt-design/`，完成四处登记（README、02-skills、CHANGELOG、`.meta/toml`）并通过质量门与登记面检查

## 质量门

| 门 | 判据 | 结果 |
|---|---|---|
| G1 | 事实无因果词、可追溯、≥20 条 | 44 条，逐条挂信源 |
| G2 | 洞察≥3 条且四元组完整 | 5 条 |
| G3 | 模式含触发/步骤/≥3 反模式/检验/迁移 | 1 个，L1-draft（单源待复测）；已独立入库方法论模式库 [generative-art-prompt-contract.md](../../../../docs/retrospective/patterns/methodology-patterns/ai-collaboration/generative-art-prompt-contract.md) |
| V | 四视角审查≥5 条具体意见，采纳≥2 条 | 见 review.md |
| C | 显式文件列表、子模块先提交、不 push | 见 tasks.md |
