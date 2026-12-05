---
id: "templates"
title: "模板使用说明"
source: "AGENTS.md#模板"
x-toml-ref: "../../../.meta/toml/.agents/standards/templates/README.toml"
---

# 模板使用说明

本目录提供多智能体协作过程中使用的标准模板，用于规范任务定义与交接流程。

## 模板清单

| 模板 | 用途 | 使用场景 |
|---|---|---|
| [task-template.md](task-template.md) | 通用任务定义 | 创建新任务时（通用模板） |
| [handoff-template.md](handoff-template.md) | 任务交接 | 智能体间任务转移时 |
| [insight-extraction-template.md](insight-extraction-template.md) | 洞察萃取 | 复盘中萃取洞察、根因分析、改进建议时 |
| [cross-domain-mapping-template.md](cross-domain-mapping-template.md) | 跨领域映射 | 产品学习/竞品分析Wiki中"对AI Agent/其他系统启示"章节写作，四段式结构（相似性论证→原则映射→具体设计→边界声明）+ 质量检查清单 + 反模式警告 |
| [spec-release-checklist-template.md](spec-release-checklist-template.md) | 规范发布检查 | 新规范发布时遵循三同步原则的检查清单 |
| [document-governance-checklist-template.md](document-governance-checklist-template.md) | 文档治理检查 | 新建文档/原子化拆分/批量迁移时的质量门禁（frontmatter合规+工具清单+原则速查） |
| [wiki-spec-template.md](wiki-spec-template.md) | Wiki教程制作模板 | 外部资源学习类wiki教程创建，含四层信息加工漏斗、8章节标准结构、DoD完成定义 |
| [citation-redline-declaration-template.md](citation-redline-declaration-template.md) | 引用红线声明模板 | 版权书籍/课程衍生的知识包、教程类产出的 index"版权与使用说明"三段式声明（引用标准+溯源方式+使用边界），配套声明对账清单实证核验 |
| [declaration-reconciliation-reproduction-report-template.md](declaration-reconciliation-reproduction-report-template.md) | 声明对账模式复现报告模板（A-004） | 第 2 个独立任务完成后记录声明对账模式 5 步骤复现证据与升 L2 判定（7 节结构），配套复现检查清单；防"案例 1 充数"声明入首条提示 |
| [summary-over-transcription-reproduction-report-template.md](summary-over-transcription-reproduction-report-template.md) | 摘要替代转录模式复现报告模板（A-005） | 第 2 个独立扫描版版权材料任务完成后记录模式 6 步骤复现证据与升 L2 判定（7 节结构：案例信息→复现记录→验收→反模式自查→偏差教训→判定结论→收尾），配套复现检查清单 |
| [compliance-contracting-reproduction-report-template.md](compliance-contracting-reproduction-report-template.md) | 合规契约化模式复现报告模板（A-006） | 第 2 个独立案例（合规红线产出物，跨场景迁移类优先）完成后记录模式 4 步骤复现证据与升 L2 判定（7 节结构），配套复现检查清单；含"契约伪造确定性"专属反模式 |
| [path-naming-preflight-checklist-template.md](path-naming-preflight-checklist-template.md) | 路径与命名前置约束检查单 | 新建学习/文档类项目或任务链启动时一次性锚定三类约束：持久区落位（脚本判定非临时区）、英文 kebab-case 命名、相对路径基线；把事后重构的矫正成本前置为预防成本（源自 pipeline-parable 三轮重构复盘） |
| [subagent-wiki-delivery-checklist.md](subagent-wiki-delivery-checklist.md) | Wiki子代理验收清单 | 委派wiki创作任务时的前置检查、子代理自检、主代理8点验收检查 |
| [subagent-output-quality-checklist.md](subagent-output-quality-checklist.md) | 通用子代理输出质量清单 | 所有general_purpose_task委托的P0级检查清单，含：(1) 输出纯净性约束（防止工具标签污染）；(2) 输出完整性强制约束（禁止摘要/提前收尾）；(3) 任务粒度原则（禁止多任务合并）；(4) 子代理自检项；(5) 主代理8项验收检查；(6) 失败重试与"事不过二"兜底策略流程图。v1.1.0重大更新，覆盖文档+分析双场景。 |
| [tutorial-cognitive-ladder-template.md](tutorial-cognitive-ladder-template.md) | 教程认知阶梯模板 | 设计分层学习路径（入门/进阶/深入）时参考 |
| [wiki-atom-template/](wiki-atom-template/README.md) | Wiki原子化结构模板 | 预置索引页+5个标准原子文件骨架，复制后替换占位符即可快速开始（单产品/教程类） |
| [multi-product-wiki-template/](multi-product-wiki-template/README.md) | 多产品原子化Wiki模板包 | ≥3款同品类产品的技术学习/产品分析Wiki，11文件结构（00-overview→10-resources），含产品详解/对比/技术/场景/策略章节模板 |
| [comprehensive-retrospective-template/](comprehensive-retrospective-template/README.md) | 综合复盘报告模板包 | 项目全生命周期/里程碑复盘，7核心+2可选的多文件SSOT架构（README入口→执行概览→阶段详情→洞察萃取→改进建议→行动项→闭环总结），消除重复，每个文件单一事实源 |
| [task-retrospective-template/](task-retrospective-template/README.md) | 任务复盘报告模板包 | 单任务/单日复盘，3文件精简架构（README入口→完整报告→洞察萃取），适合有洞察和行动项但无需多阶段闭环的日常任务复盘 |
| [mdi-document-template.md](mdi-document-template.md) | MDI v1.0标准文档模板 | 单文件文档创建起点，预填6个必填frontmatter字段（id/title/source/x-toml-ref/date/tags） |
| [l0-l3-process-tier-template.md](l0-l3-process-tier-template.md) | L0-L3 流程分级示例模板 | 基于 Codex 三大产品哲学概念（baby Codex/home base/AGI-pilled）的流程分级框架，包含4级流程图、判定决策树、角色矩阵、AGI-pilled 形态-能力匹配检查清单与探针实现豁免规则 |
| [theme-templates/](theme-templates/README.md) | 主题任务模板 | 创建不同主题 spec 时的专用 tasks.md 模板（7 个主题） |
| [mermaid-templates/](mermaid-templates/README.md) | Mermaid 图表模板 | 编写 Mermaid 流程图/时序图时的安全格式模板（5 种常用图表） |
| [ci-quality-gates-template.md](ci-quality-gates-template.md) | CI/CD八项质量门禁配置模板 | 新项目建立CI流水线/添加提交前门禁，含8项核心门禁配置说明、双平台脚本模板、扩展门禁列表、接入指南、成熟度自评清单。配套 [ci-check-template.ps1](ci-check-template.ps1) + [ci-check-template.sh](ci-check-template.sh) |
| [development-standard-template.md](development-standard-template.md) | 开发规范文档模板 | 从5个可复用模式萃取的共性结构，用于将项目经验转化为团队可复用规范文档。含frontmatter标准+触发场景三要素+核心步骤法+反模式≥3个+检验标准+迁移示例+交叉引用的完整骨架，附填写指引和使用检查清单 |
| [cmake-code-pattern-template.md](cmake-code-pattern-template.md) | CMake代码模式文档模板 | 萃取自3个CMake模式（四层架构/公共配置函数/平台操作封装）的共性结构，专用于编写CMake构建系统类代码模式入库文档。9章节标准结构（概述→触发场景→核心步骤→反模式→检验标准→迁移验证→适用条件），配套TOML元数据模板 |
| [spec-templates/](spec-templates/README.md) | Spec 实战模板库 | 萃取自真实项目的完整 Spec 模板包（含 spec.md/tasks.md/checklist.md），针对特定任务类型提供预定义结构，目前包含 C++ 依赖瘦身模板 |
| [self-accumulating-mechanism-template.md](self-accumulating-mechanism-template.md) | 自积累机制负反馈设计模板 | 设计含"自学习/知识库/经验库/自适应"等正向积累特性的系统时，强制配套的负反馈设计模板（条目生命周期/置信度区间/防错误复合/冷启动策略），附完整示例与5条设计原则 |
| [legacy-system-ai-upgrade-kickoff-template.md](legacy-system-ai-upgrade-kickoff-template.md) | 存量系统智能化改造项目启动文档 | 基于七概念方法论 P-LEGACY-AI-UPGRADE-002 模式（5步SOP：API分级→Gateway接入→权限映射→Harness验证→MCP渐进优化）+ P-DEMO-TO-PROD-003 模式（12项生产检查）联合设计的可填写项目启动文档。含项目元信息/ SMART 目标/非目标/API分级矩阵/5步执行甘特表/RACI分工/4条反模式红线签字/风险矩阵/6阶段Gate/12项生产检查清单/会议机制/术语表。适用于工单/CRM/ERP/审批/订单等任意REST业务系统的 Agent 智能化改造项目，不绑定特定Agent平台。 |

## 主题任务模板

[theme-templates/](theme-templates/README.md) 目录提供了按主题分类的 spec 任务模板，创建新 spec 时根据归类选择对应模板：

| 主题 | 模板文件 | 适用场景 |
|---|---|---|
| core-foundation | [core-foundation-task-template.md](theme-templates/core-foundation-task-template.md) | 从零创建核心系统/目录/基础设施 |
| roles-governance | [roles-governance-task-template.md](theme-templates/roles-governance-task-template.md) | 新增角色、添加治理规则、同步索引 |
| standards-tools | [standards-tools-task-template.md](theme-templates/standards-tools-task-template.md) | 编写规范文档、开发检查脚本、IDE 适配 |
| readme-branding | [readme-branding-task-template.md](theme-templates/readme-branding-task-template.md) | 修改 README、品牌定位、对外展示 |
| docs-restructure | [docs-restructure-task-template.md](theme-templates/docs-restructure-task-template.md) | 文档拆分/合并/重命名/目录重组 |
| retrospectives-insights | [retrospectives-insights-task-template.md](theme-templates/retrospectives-insights-task-template.md) | 任务复盘、问题诊断、经验萃取 |
| migration-archival | [migration-archival-task-template.md](theme-templates/migration-archival-task-template.md) | 外部内容迁移、沙箱治理、归档清理 |

## 模板准入标准与归档区

新增文档进入本目录前，按以下标准判定落位：

| 判定 | 标准 | 落位 |
|---|---|---|
| 可复用模板 | 结构骨架 + 占位符（`{}`/`{{}}`/`<>`/空白待填字段），可参数化套用于不同项目 | 本目录根级或对应子目录 |
| 一次性交付物 | 含项目特定数据、具体业务数值或特定用户场景的已填充内容，无法参数化复用 | `archive/` 归档区 |

归档不是删除：归档文件仍可通过相对路径访问，保留历史可追溯。

### 归档清单

| 文件 | 归档原因 |
|---|---|
| [new-user-first-quota-onboarding.md](archive/new-user-first-quota-onboarding.md) | 已填充的特定场景设计文档（含特定产品内容与既定流程），无占位符、不可参数化 |
| [saas-pricing-quickref.md](archive/saas-pricing-quickref.md) | 含特定产品实际定价数值的已填充速查卡，无占位符、不可参数化 |

## 使用方法

1. **复制模板**：根据任务类型，复制对应的模板文件。
2. **填写字段**：将模板中以 `{占位符}` 形式标注的字段替换为实际内容。
3. **遵循协议**：填写完成后，依据相关协议提交任务或执行交接。

### 任务模板使用示例

```
任务名称: 实现用户登录接口
任务类型: feature
优先级: high
负责人: developer-01
```

### 交接模板使用示例

```
交接方: architect
接收方: developer
任务名称: 实现用户登录接口
任务 ID: TASK-2026-001
交接时间: 2026-06-23T10:00:00+08:00
```

## 与协议的关系

- **交接协议**：使用 `handoff-template.md` 时，须遵循 `protocols/handoff.md` 中定义的交接协议，确保上下文、已完成工作与待办事项完整传递。
- **消息协议**：任务创建与交接的通知消息，须遵循 `protocols/messaging.md` 中定义的消息格式与通信规范。
