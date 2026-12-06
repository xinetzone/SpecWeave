---
id: "templates"
title: "模板使用说明"
source: "AGENTS.md#模板"
x-toml-ref: "../../../.meta/toml/.agents/standards/templates/README.toml"
---

# 模板使用说明

本目录提供多智能体协作过程中使用的标准模板。一级子目录按**使用场景**划分；模板包内部结构保持不变，`archive/` 保存不可参数化的历史交付物。

## 分组导航

| 目录 | 放什么 |
|---|---|
| [task-collaboration/](#任务与协作) | 任务定义、交接、子代理指令与验收、并行上下文、Spec 主题任务 |
| [retrospective-insight/](#复盘与洞察) | 复盘报告、洞察萃取、周历节奏、模式复现报告 |
| [knowledge-wiki/](#知识与-wiki) | Wiki/教程、跨域映射、引用声明、分析维度与 Mermaid 模板 |
| [quality-governance/](#质量与治理) | 检查单、发布与迁移治理、TDD、CI 门禁、Spec 模板包 |
| [engineering-scaffolds/](#工程脚手架) | 项目启动、开发规范、MDI、L0–L3 与语言脚本骨架 |
| [code-snippets/](#代码片段) | CMake、文件 I/O、Docker、Shell 与三层修复代码模板 |
| [project-decision/](#项目与产品决策) | 价值评估、定价、负反馈设计、系统改造、UI 与设计评审 |
| [archive/](#归档区) | 已填充且不可参数化的一次性交付物 |

### 任务与协作

| 模板 | 用途 |
|---|---|
| [task-template.md](task-collaboration/task-template.md) | 通用任务定义与 group-id 合并规则 |
| [handoff-template.md](task-collaboration/handoff-template.md) | 智能体间任务交接 |
| [subagent-analysis-instruction-template.md](task-collaboration/subagent-analysis-instruction-template.md) | 子代理分析任务标准指令 |
| [subagent-output-quality-checklist.md](task-collaboration/subagent-output-quality-checklist.md) | 通用子代理输出 P0 验收清单 |
| [subagent-wiki-delivery-checklist.md](task-collaboration/subagent-wiki-delivery-checklist.md) | Wiki 子代理委派、自检与主代理验收 |
| [integration-notes-template.md](task-collaboration/integration-notes-template.md) | 多子代理产出的信息取舍记录 |
| [two-stage-parallel-context-template.md](task-collaboration/two-stage-parallel-context-template.md) | 两阶段并行任务上下文 |
| [preflight-exploration-template.md](task-collaboration/preflight-exploration-template.md) | 任务前探索与约束确认 |
| [theme-templates/](task-collaboration/theme-templates/README.md) | 7 个 Spec 主题的 tasks.md 模板 |

### 复盘与洞察

| 模板 | 用途 |
|---|---|
| [insight-extraction-template.md](retrospective-insight/insight-extraction-template.md) | 单份洞察萃取报告 |
| [weekly-retrospective-template.md](retrospective-insight/weekly-retrospective-template.md) | 周迭代复盘 |
| [engineering-debug-retrospective-template.md](retrospective-insight/engineering-debug-retrospective-template.md) | P0/P1 工程攻坚强制复盘 |
| [dual-track-weekly-calendar-template.md](retrospective-insight/dual-track-weekly-calendar-template.md) | 事件驱动 + 时间驱动的双轨周历 |
| [declaration-reconciliation-reproduction-report-template.md](retrospective-insight/declaration-reconciliation-reproduction-report-template.md) | 声明对账模式复现报告（A-004） |
| [summary-over-transcription-reproduction-report-template.md](retrospective-insight/summary-over-transcription-reproduction-report-template.md) | 摘要替代转录模式复现报告（A-005） |
| [compliance-contracting-reproduction-report-template.md](retrospective-insight/compliance-contracting-reproduction-report-template.md) | 合规契约化模式复现报告（A-006） |
| [comprehensive-retrospective-template/](retrospective-insight/comprehensive-retrospective-template/README.md) | 全生命周期/里程碑多文件复盘包 |
| [task-retrospective-template/](retrospective-insight/task-retrospective-template/README.md) | 单任务/单日三文件复盘包 |

### 知识与 Wiki

| 模板 | 用途 |
|---|---|
| [wiki-spec-template.md](knowledge-wiki/wiki-spec-template.md) | 外部资源学习类 Wiki 教程工作流与 DoD |
| [tutorial-cognitive-ladder-template.md](knowledge-wiki/tutorial-cognitive-ladder-template.md) | 入门/进阶/深入分层学习路径 |
| [cross-domain-mapping-template.md](knowledge-wiki/cross-domain-mapping-template.md) | 跨领域启示映射与边界声明 |
| [citation-redline-declaration-template.md](knowledge-wiki/citation-redline-declaration-template.md) | 版权材料引用红线三段式声明 |
| [analysis-dimension-templates/](knowledge-wiki/analysis-dimension-templates/README.md) | CI、CLI、Demo、基建、Skills/插件分析维度 |
| [mermaid-templates/](knowledge-wiki/mermaid-templates/README.md) | 流程图、时序图、状态图、思维导图等安全模板 |
| [wiki-atom-template/](knowledge-wiki/wiki-atom-template/README.md) | 单产品/教程的索引 + 原子文件骨架 |
| [multi-product-wiki-template/](knowledge-wiki/multi-product-wiki-template/README.md) | ≥3 款同品类产品的多产品 Wiki 包 |

### 质量与治理

| 模板 | 用途 |
|---|---|
| [bug-fix-1n1-checklist-template.md](quality-governance/bug-fix-1n1-checklist-template.md) | Bug 修复 + N 个预防测试 + 1 个规范提交 |
| [ci-quality-gates-template.md](quality-governance/ci-quality-gates-template.md) | CI/CD 八项门禁说明与接入指南 |
| [ci-check-template.ps1](quality-governance/ci-check-template.ps1) / [ci-check-template.sh](quality-governance/ci-check-template.sh) | 双平台 CI 检查脚本起点 |
| [document-governance-checklist-template.md](quality-governance/document-governance-checklist-template.md) | 文档 frontmatter、链接与原子化治理 |
| [spec-release-checklist-template.md](quality-governance/spec-release-checklist-template.md) | 新规范发布三同步检查 |
| [path-naming-preflight-checklist-template.md](quality-governance/path-naming-preflight-checklist-template.md) | 路径落位、kebab-case 与相对路径基线前置检查 |
| [migration-cascade-checklist-template.md](quality-governance/migration-cascade-checklist-template.md) | 迁移级联引用检查 |
| [tdd-five-suites-checklist-template.md](quality-governance/tdd-five-suites-checklist-template.md) | TDD 五套件检查 |
| [three-tier-quality-gate-template.md](quality-governance/three-tier-quality-gate-template.md) | L0/L1/L2 三层质量门禁 |
| [spec-templates/](quality-governance/spec-templates/README.md) | 完整 Spec 实战包（当前含 C++ 依赖瘦身） |

### 工程脚手架

| 模板 | 用途 |
|---|---|
| [project-bootstrap-template.md](engineering-scaffolds/project-bootstrap-template.md) | 新项目启动 Spec 骨架 |
| [development-standard-template.md](engineering-scaffolds/development-standard-template.md) | 可复用开发规范文档骨架 |
| [l0-l3-process-tier-template.md](engineering-scaffolds/l0-l3-process-tier-template.md) | L0–L3 流程分级、决策树与角色矩阵 |
| [mdi-document-template.md](engineering-scaffolds/mdi-document-template.md) | MDI v1.0 文档与 frontmatter 起点 |
| [pwsh7-script-template.ps1](engineering-scaffolds/pwsh7-script-template.ps1) | PowerShell 7.4+ 脚本骨架 |
| [python-script-template.py](engineering-scaffolds/python-script-template.py) | Python 命令行脚本骨架 |

### 代码片段

| 模板 | 用途 |
|---|---|
| [cmake-code-pattern-template.md](code-snippets/cmake-code-pattern-template.md) + [TOML](code-snippets/cmake-code-pattern-template.toml) | CMake 代码模式文档与元数据 |
| [file-io-concurrency-safety-template.md](code-snippets/file-io-concurrency-safety-template.md) | 文件 I/O 原子写入与并发安全规范 |
| [docker-snippets/](code-snippets/docker-snippets/README.md) | 构建环境复用、Wheel 依赖捆绑、多层脚本挂载 |
| [shell-snippets/](code-snippets/shell-snippets/README.md) | Bash/PowerShell/WSL 日志与部署片段 |
| [three-layer-repair-closure-template/](code-snippets/three-layer-repair-closure-template/README.md) | 代码修复、预防与闭环的三层脚本 |

### 项目与产品决策

| 模板 | 用途 |
|---|---|
| [combination-value-evaluation-template.md](project-decision/combination-value-evaluation-template.md) | 技术/产品组合价值三问决策记录 |
| [saas-pricing-checklist-template.md](project-decision/saas-pricing-checklist-template.md) | SaaS 定价与套餐自检 |
| [self-accumulating-mechanism-template.md](project-decision/self-accumulating-mechanism-template.md) | 自学习/知识库系统的负反馈设计 |
| [legacy-system-ai-upgrade-kickoff-template.md](project-decision/legacy-system-ai-upgrade-kickoff-template.md) | 存量 REST 系统智能化改造启动文档 |
| [design-review-standards.md](project-decision/design-review-standards.md) | 情绪曲线与跨平台设计评审 |
| [ui-pitfalls-guide.md](project-decision/ui-pitfalls-guide.md) | UI 常见陷阱与验收参考 |

## 主题任务模板

[theme-templates/](task-collaboration/theme-templates/README.md) 目录提供了按主题分类的 spec 任务模板，创建新 spec 时根据归类选择对应模板：

| 主题 | 模板文件 | 适用场景 |
|---|---|---|
| core-foundation | [core-foundation-task-template.md](task-collaboration/theme-templates/core-foundation-task-template.md) | 从零创建核心系统/目录/基础设施 |
| roles-governance | [roles-governance-task-template.md](task-collaboration/theme-templates/roles-governance-task-template.md) | 新增角色、添加治理规则、同步索引 |
| standards-tools | [standards-tools-task-template.md](task-collaboration/theme-templates/standards-tools-task-template.md) | 编写规范文档、开发检查脚本、IDE 适配 |
| readme-branding | [readme-branding-task-template.md](task-collaboration/theme-templates/readme-branding-task-template.md) | 修改 README、品牌定位、对外展示 |
| docs-restructure | [docs-restructure-task-template.md](task-collaboration/theme-templates/docs-restructure-task-template.md) | 文档拆分/合并/重命名/目录重组 |
| retrospectives-insights | [retrospectives-insights-task-template.md](task-collaboration/theme-templates/retrospectives-insights-task-template.md) | 任务复盘、问题诊断、经验萃取 |
| migration-archival | [migration-archival-task-template.md](task-collaboration/theme-templates/migration-archival-task-template.md) | 外部内容迁移、沙箱治理、归档清理 |

## 模板准入标准与归档区

新增文档进入本目录前，按以下标准判定落位：

| 判定 | 标准 | 落位 |
|---|---|---|
| 可复用模板 | 结构骨架 + 占位符（`{}`/`{{}}`/`<>`/空白待填字段），可参数化套用于不同项目 | 按上表用途进入对应一级分组；模板包整体迁移，不拆散内部结构 |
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

- **交接协议**：使用 `task-collaboration/handoff-template.md` 时，须遵循 [交接协议](../protocols/handoff.md) 中定义的流程，确保上下文、已完成工作与待办事项完整传递。
- **消息协议**：任务创建与交接的通知消息，须遵循 [消息协议](../protocols/messaging.md) 中定义的格式与通信规范。
