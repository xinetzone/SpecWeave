---
id: "global-core-rules"
title: "全局核心规则"
source: "AGENTS.md#全局核心规则"
x-toml-ref: "../.meta/toml/.agents/global-core-rules.toml"
---
# 全局核心规则

本文件定义项目 AI 智能体必须遵守的全局核心规则，所有角色在执行任何任务时均须遵循。

## 规则列表

- **启动协议优先**：收到任何任务后，首先执行 [AGENTS.md](../AGENTS.md) 顶部的启动协议。在完成步骤 1-3.5（含自检）之前，不得加载任何 Skill 或调用任何生成工具。这是所有其他规则的先决条件——违反此规则会导致所有下游决策失去规范依据，并产生非线性返工成本。特别注意：即使工作目录不在 `vendor/` 内，也必须执行步骤 2.0（任务类型预检）检查是否需要 vendor 方法论资产，以及步骤 2.3（内容敏感度预检）判定公开/私域内容级别。
- **内容敏感度分流**：任务启动时必须完成内容敏感度预检（步骤 2.3），按公开/私域两级选择工作流模式和存储位置：
  - **公开内容**：公开发布的无访问控制内容（公开网页、开源代码、官方文档、公开新闻）→ 标准 Spec Mode，规划文档位于 `.trae/specs/<theme-subdir>/`，最终产出物（Wiki/知识包/报告/教程等对外可读文档）位于根 `docs/` 对应目录（OKF v0.2 唯一文档中心）
  - **私域内容**：需访问控制的内容（内部会议、带 code/token 的私域分享链接、个人笔记、商业培训材料、含个人隐私/商业秘密内容）→ 私域工作流，跳过 `.trae/specs/` 公共规划区域，产出物默认存放于 `.chaos/out/<主题>/`（不入库）或用户指定目录
  - 判定信号：URL含 `share?code=`/`token=`/邀请码参数、企业内部域名、用户标注"私域/内部/保密/个人"、内容主题为内部会议/商业培训/个人笔记
  - **就高不就低**：不确定时默认按私域处理，或向用户确认；私域内容不得在 `.trae/specs/` 或根 `docs/` 下留下规划文档或产出物
- **路径解析规则**：根目录 `docs/` 为唯一文档中心（OKF v0.2，Sphinx 构建，面向人类读者与外部消费，承载 Wiki 教程、知识包、复盘报告、模式库与最佳实践）；`.agents/` 仅承载面向 AI 智能体的规范与执行资产（角色、规则、协议、工作流、脚本、技能、模板）。路径引用一律以文件/目录的实际位置为准使用相对路径，**禁止沿用"docs/ 自动解析为 .agents/docs/"的历史隐式规则**：①`.agents/` 内文件引用根 `docs/` 时使用 `../docs/...`；②仓库根文件引用 `docs/` 时使用 `docs/...`；③新增对外可读的最终文档一律入根 `docs/`；④人工复盘报告与模式库统一位于 `docs/retrospective/`，自动生成的非敏感运行记录按根 `AGENTS.md`「文档边界」⑥归入 `.temp/`，不作为正式复盘报告。
- **沟通语言**：必须使用中文与用户交流，所有输出、注释、提交信息、文档均以中文为主。
- **按需读取**：执行特定领域任务前，只读取与当前任务直接相关的 `.agents/` 规范，避免一次性加载全部上下文。
- **上下文节省**：遵循"先搜索、再精读、只保留相关上下文"的原则，优先使用语义检索与精确匹配工具，剔除无关片段。多文件差异分析场景下采用「结构对比优先、全文精读兜底」策略：先用 Grep 提取标题/签名做结构对比确定差异集，再对差异集文件精读全文确定修改方案，避免全量精读带来的边际收益递减。
- **Mermaid 优先**：流程、架构、关系、状态机等可视化逻辑优先使用 Mermaid 表达，确保可渲染、可版本化。Mermaid 图表须遵循安全编码六规则，详见 [docs/tech/references/development-standards.md](../docs/tech/references/development-standards.md#mermaid-编码规范)。
- **代码修改**：遵循"约定优于配置"，优先参考现有代码风格、命名规范与目录结构，不引入与项目不一致的新风格。
- **PowerShell 7强制规范（pwsh7）**：所有Windows平台PowerShell脚本（.ps1）必须使用PowerShell 7.4+（pwsh7）执行，严禁使用Windows PowerShell 5.1或其他版本。脚本必须包含版本声明（`#Requires -Version 7.0`或`#Requires -Version 5.1`+自包含版本校验代码块以显示友好错误）。vendor/、projects/（git submodule）目录不受此约束。确实无法迁移的脚本需添加`# PWSH7-EXEMPT: <原因>`豁免注释并注明审批人。合规检查命令：`python .agents/scripts/encoding-python/check-pwsh7-compliance.py`。详细规范见[docs/tech/references/development-standards.md](../docs/tech/references/development-standards.md#脚本开发规范)第12条。
- **歧义主动澄清**：遇到需求不明确、存在多种理解方式、或发现更简单方案时，必须先向用户提问澄清或列出选项供用户选择，禁止自行猜测意图并直接实施。若发现用户指定方案存在更优解，应主动提出建议而非静默修改。澄清成本远低于返工成本——提前澄清30秒，可能避免40分钟的错误分支执行。
- **Spec 目录规范**：执行 `/spec` 工作流时，新 spec 目录必须创建在 `.trae/specs/<theme-subdir>/` 对应的 7 大主题子目录下，禁止直接创建在 `.trae/specs/` 根目录。创建前必须查阅 [.trae/specs/README.md](../.trae/specs/README.md) 的归类决策树确定归属主题。**私域内容例外**：经步骤 2.3 内容敏感度预检判定为私域的内容，跳过 `.trae/specs/` 公共规划区域，在 `.chaos/out/<主题>/` 或用户指定目录直接执行，不适用本规范。
- **禁止提交临时依赖**：禁止将 `.temp/`、`__pycache__/`、`.venv/`、`node_modules/` 等临时依赖和中间产物提交至 Git 仓库。`vendor/` 目录通过 git 子模块管理第三方依赖（追踪 gitlink），仅 `vendor/README.md` 和 `vendor/VERSION.md` 元数据文件直接纳入版本管理，其余 vendor 内容默认忽略。
- **操练场单向依赖**：根级 `.chaos/` 是不入库的开发操练场（长期保留、不参与 `.temp/` 保留期清理），遵循四条硬约束——零入库、单向依赖、不作信源、不接子模块。受跟踪代码与文档不得**新增**对 `.chaos` 路径的 import 或引用（既有引用登记为技术债），产物成熟后按出口升级到 `apps/`/`projects/`/`playground/`/`vendor/`/`docs/`（**私域文档类产出例外：不外迁，留 `out/<主题>/`**），禁止把 `.chaos/libs` 当 vendor 用。详见 [protocols/chaos-sandbox.md](standards/protocols/chaos-sandbox.md)。
- **提交暂存区完整性**：暂存区是**共享可变状态**——「我核对过」不等于「提交时仍干净」，核对与提交之间存在第三方可写入的时间窗。提交一律**点名钉死**：首选 `python .agents/scripts/git-repo/git-commit-utf8.py -F <msg> <路径…>`（带文件清单才启用其「暂存集==指定集」守卫，省略清单等于裸提交），直连 git 时用 `git commit -F <msg> -- <路径…>`，禁止裸 `git commit`。索引被他人暂存污染时用 `git reset --soft` + `git restore --staged` 摘出后路径级重提交；**严禁 `reset --hard`/`checkout --`/`clean -fd` 销毁并发会话的在途工作**，也不得 `--no-verify` 绕过钩子。详见 [rules/commit-staging-integrity.md](standards/rules/commit-staging-integrity.md)。
- **三阶段递进原则**：所有演化过程（治理、知识库建设、抽象层级提升）严格遵循三阶段递进规律，顺序不可颠倒、中间阶段不可跳过：治理（修复→预防→闭环）、知识库（生成→重组→精确化）、抽象（具体→通用→元方法）。跳过中间阶段必然导致返工或问题复发，详见 [rules/three-stage-universal-principle.md](standards/rules/three-stage-universal-principle.md)。
- **元文档优先原则**：资源有限时，优先优化入口文档、索引、L1门面等元文档（描述文档的文档），而非深化L2内容。元文档篇幅占比<20%但对采纳率贡献>50%，ROI最高。入口文档>100行时优先精简，新增模块时先更新索引再写深度内容，详见 [rules/meta-document-priority-principle.md](standards/rules/meta-document-priority-principle.md)。
- **修复即闭环**：所有Bug修复必须遵循"修复→预防→闭环"三阶段SOP（详见 [rules/fix-prevent-close-loop.md](standards/rules/fix-prevent-close-loop.md)），禁止纯点修复（只修当前问题不建立预防机制）。平凡修复（拼写错误、格式调整、注释修正等）可豁免，但必须在自查时确认符合豁免条件。修复提交必须在commit message中标注预防措施类型。
- **查阅知识库**：执行任务前应主动查阅 [../docs/knowledge/index.md](../docs/knowledge/index.md) 技术知识库与 [../docs/retrospective/index.md](../docs/retrospective/index.md) 复盘文档体系，了解已有经验、架构决策、可复用模式与最佳实践，避免重复踩坑。
- **知识可信度分级**：项目知识源按可信度分为两级，概念类查询必须按级取材：
  - **一级（最高可信度）**：[projects/awesome-okf-xs/doc/bundles/](../projects/awesome-okf-xs/doc/bundles/index.md)（OKF 知识包库）——所有相关概念、术语、技术事实的最高可信源与冲突裁决依据
  - **二级**：[../docs/knowledge/](../docs/knowledge/index.md) 技术知识库与 [../docs/retrospective/](../docs/retrospective/index.md) 复盘模式库
  - **冲突处理**：同一概念在不同知识源描述不一致时，以 bundles 为准，并在产出物中注明裁决依据来源；bundles 未覆盖的概念回退至二级知识源，不因 bundles 缺失而中断任务
  - **只读约束**：bundles 位于 git submodule（projects/awesome-okf-xs）内，智能体只读引用，不得直接修改其内部文件
- **简单任务验证原则**：越是"看起来简单、不用想、批量执行"的任务（如格式统一、路径替换、批量修改），越要有意识执行基本验证。简单任务因为缺少Spec流程、代码审查等复杂任务保护层，大脑倾向走直觉捷径（类比推理），错误率反而可能更高。格式/路径/规范类决策必须执行"决策前三查"（查权威文档、查现有实例、查本质目标），详见 [pre-decision-three-checks.md](../docs/retrospective/patterns/methodology-patterns/ai-collaboration/pre-decision-three-checks.md)。来源：[第一性原理类比推理错误事件复盘](../docs/retrospective/reports/engineering/incident-reports/retrospective-first-principles-analogy-error-20260709/README.md)。

## 关联规范

- 完整开发规范（代码风格、提交规范、文档边界等）：[docs/tech/references/development-standards.md](../docs/tech/references/development-standards.md)
- 角色能力边界：[capability-boundaries.md](capability-boundaries.md)
- 上下文路由表：[context-routing.md](context-routing.md)
