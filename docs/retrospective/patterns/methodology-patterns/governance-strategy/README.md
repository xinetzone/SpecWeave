---
type: Pattern
id: "docs-retrospective-patterns-methodology-patterns-governance-strategy-index"
title: "治理策略模式"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/patterns/methodology-patterns/governance-strategy/README.toml"
category: "retrospective"
date: "2026-07-09"
---
# 治理策略模式

> 本目录 README 由 `generate-readme.py` 自动生成，可根据需要补充概述和导航说明。

## 📁 案例材料

模式的具体项目验证材料存放在 [cases/](cases/README.md) 目录：

| 案例目录 | 对应模式 | 项目来源 |
|---|---|---|
| [cases/local-dependency-cache-proxy/](cases/local-dependency-cache-proxy/README.md) | [本地依赖缓存代理体系](local-dependency-cache-proxy.md) | TVM Python 3.14 + LLVM 22 构建环境 |

<!-- README_INDEX_START -->

## 📄 文档索引

| 文档 | 说明 | 成熟度 | 标签 |
|------|------|--------|------|
| [V阶段对抗审查「用户视角优先」权重分配模式](./adversarial-perspective-weighting.md) | V阶段对抗审查「用户视角优先」权重分配模式 | L1 |  |
| [两栖定位模型（Amphibious Positioning Model）](./amphibious-positioning-model.md) | 两栖定位模型（Amphibious Positioning Model） | L1 |  |
| [命令别名重生法（AppX 别名重生术）](./appx-alias-rebirth.md) | 命令别名重生法（AppX 别名重生术） | L1 | `应用执行别名` `Appx` `Windows Terminal` |
| [信息架构优先于算法补全：结构决定连接](./architecture-over-algorithm.md) | 系统的连接性由结构决定而非算法补全：大量孤立节点的根因通常是信息架构缺陷（无分层分类、无导航路径、未定义语义关系），而非算法不足。好的架构天然消除80%以上孤立问题，算法只应处理剩余边缘案例。决策框架：孤立率>50%先做架构，<20%可用算法补全。正反验证：best-practices（0孤立，无算法）vs adversarial-review（67孤立，有配置）。 | L1 | `信息架构` `推荐算法` `知识图谱` |
| [同源产物形态坍缩法](./artifact-form-collapse.md) | 同源产物形态坍缩法 | L1-draft | `产物治理` `多形态冗余` `再生依赖图` |
| [资产复用最后一公里：配套集成指南](./asset-reuse-last-mile-integration-guide.md) | 资产复用最后一公里：配套集成指南 | L1-实验性 | `asset-reuse` `integration-guide` `last-mile` |
| [自动化统计三防线模式：路径校验→环比告警→人工复盘](./automated-stats-three-defense-lines.md) | 自动化统计三防线模式：路径校验→环比告警→人工复盘 | L1.5 |  |
| [可得性启发结构性防范模式（Availability Heuristic Structural Guard）](./availability-heuristic-structural-guard.md) | 可得性启发结构性防范模式（Availability Heuristic Structural Guard） | L1 |  |
| [公理系统一致性第一性原理（Axiom System: Consistency Enables Composability）](./axiom-system-consistency-principle.md) | 公理系统一致性第一性原理（Axiom System: Consistency Enables Composability） | L2 | `第一性原理` `公理系统` `一致性` |
| [底座先行最小定制法](./base-first-minimal-customization.md) | 底座先行最小定制法 | L1-draft | `底座二次开发` `最小改动` `定制落点` |
| [行为取证固化测试法](./behavior-characterization-freeze.md) | 行为取证固化测试法 | L1 |  |
| [规范自举性驱动持续演化](./bootstrap-driven-self-evolution.md) | 规范自举性驱动持续演化 | L2 | `meta-methodology` `lifecycle` `bootstrap` |
| [瓶颈优先重构法：按全局瓶颈而非实施难度排序重构优先级](./bottleneck-first-refactoring.md) | 瓶颈优先重构法：按全局瓶颈而非实施难度排序重构优先级 | L2 |  |
| [有界迭代预算：长时程自主系统的强制收敛契约](./bounded-iteration-budget.md) | 有界迭代预算：长时程自主系统的强制收敛契约 | L1-draft | `迭代预算` `强制收敛` `长时程自主` |
| [能力复制边界判断法](./capability-replication-boundary.md) | 能力复制边界判断法 | L1 | `能力迁移` `产业转移` `组织扩张` |
| [能力栈渐进构建：按依赖分层的复杂系统迭代方法论](./capability-stack-progressive-building.md) | 能力栈渐进构建：按依赖分层的复杂系统迭代方法论 | L1-draft | `incremental` `capability-stack` `iterative-development` |
| [章节类型分层文件大小策略](./chapter-type-tiered-file-size.md) | 章节类型分层文件大小策略 | L1 |  |
| [回收前置条件解耦法](./cleanup-precondition-decoupling.md) | 回收前置条件解耦法 | L1-draft | `临时目录` `自动回收` `门禁` |
| [认知偏差递归防御体系（Cognitive Practice Gap Recursive Defense）](./cognitive-practice-gap-recursive-defense.md) | 认知偏差递归防御体系（Cognitive Practice Gap Recursive Defense） | L2 | `践行鸿沟` `递归践行` `认知偏差` |
| [组合价值评估三原则（Combination Value Triple Test）](./combination-value-triple-test.md) | 组合价值评估三原则（Combination Value Triple Test） | L1 | `decision-making` `combination-evaluation` `anti-overengineering` |
| [指令集↔知识库关联对应性前提（Command-Knowledge Link Pattern）](./command-knowledge-link.md) | 指令集↔知识库关联对应性前提（Command-Knowledge Link Pattern） | L2 |  |
| [指令集与Skill边界判断（Command vs Skill Boundary）](./command-vs-skill-boundary.md) | 指令集与Skill边界判断（Command vs Skill Boundary） | L1 | `command-set` `skill` `boundary-judgment` |
| [提交质量门——三查暂存法（Commit Quality Gate: Three-Check Staging Inspection）](./commit-quality-gate-staging-inspection.md) | 提交质量门——三查暂存法（Commit Quality Gate: Three-Check Staging Inspection） | L2 |  |
| [社区指标三查法（口径-时点-独立性 Community Metric Triple Check）](./community-metric-triple-check.md) | 社区指标三查法（口径-时点-独立性 Community Metric Triple Check） | L1-draft | `community-health` `metric-validation` `vendor-caliber` |
| [合规驱动规则建设五步法](./compliance-driven-rule-building.md) | 合规驱动规则建设五步法 | L1 |  |
| [配置缓存分离：环境目录备份迁移的二分类法](./config-cache-separation-backup.md) | 配置缓存分离：环境目录备份迁移的二分类法 | L2 | `backup` `config-assets` `runtime-cache` |
| [配置持久化全链路覆盖模式](./config-persistence-full-chain-coverage.md) | 配置持久化全链路覆盖模式 | L1 实验性 | `config` `persistence` `cmake` |
| [公私域内容分离路由](./content-sensitivity-routing.md) | 公私域内容分离路由 | L1-draft | `内容敏感度` `公私域分离` `文档治理` |
| [约定驱动创建模型：范例即模板](./convention-driven-creation.md) | 约定驱动创建模型：范例即模板 | L2 |  |
| [收口期三线闭环：版本定源、约定门禁化与文档诚实化的顺序治理](./convergence-period-triple-track.md) | 收口期三线闭环：版本定源、约定门禁化与文档诚实化的顺序治理 | L1 |  |
| [凭证副本最小化：目录镜像/备份/同步中的凭证防护法](./credential-copy-minimization.md) | 凭证副本最小化：目录镜像/备份/同步中的凭证防护法 | L2 | `credential` `backup-safety` `mirror` |
| [跨期指标口径对齐先行](./cross-period-metric-scope-alignment.md) | 跨期指标口径对齐先行 | L1 |  |
| [跨平台门禁权威分工法](./cross-platform-gate-authority.md) | 跨平台门禁权威分工法 | L1 |  |
| [跨Wiki引用目录优先验证模式](./cross-wiki-reference-directory-first.md) | 跨Wiki引用目录优先验证模式 | L2 |  |
| [量化数据验证四查法](./data-validation-four-checks.md) | 量化数据验证四查法 | L2 | `data-validation` `documentation` `drift-detection` |
| [声明面与执行面的双侧对账](./declared-vs-executed-dual-surface-reconciliation.md) | 声明面与执行面的双侧对账 | L1 |  |
| [防御性编程第一性原理：7项根因原则](./defensive-programming-first-principles.md) | 防御性编程第一性原理：7项根因原则 | L2 |  |
| [依赖序切片门禁法](./dependency-ordered-slice-gates.md) | 依赖序切片门禁法 | L1 |  |
| [开发环境 Dockerfile 优化法：优先排序而非最小化](./dev-env-dockerfile-optimization.md) | 开发环境 Dockerfile 优化法：优先排序而非最小化 | L1 |  |
| [Docker 作为规范构建环境——构建验证的黄金标准](./docker-canonical-build-environment.md) | Docker 作为规范构建环境——构建验证的黄金标准 | L2-validated | `docker` `build-environment` `reproducibility` |
| [文档即产品经营法](./docs-as-product.md) | 文档即产品经营法 | L1-draft | `文档产品化` `Sphinx` `Diátaxis` |
| [双版漂移对账：双实例环境漂移的三态对账法](./dual-env-drift-reconciliation.md) | 双版漂移对账：双实例环境漂移的三态对账法 | L2 | `drift-detection` `dual-instance` `reconciliation` |
| [双闸门不可逆动作防护](./dual-gate-irreversible-action.md) | 双闸门不可逆动作防护 | L1-draft | `不可逆动作` `能力闸门` `确认点` |
| [双模式子模块治理框架：分类管理 Git Submodule](./dual-mode-submodule-governance.md) | 双模式子模块治理框架：分类管理 Git Submodule | L2 |  |
| [子代理双重质量门模式（事前约束+事后校验）](./dual-quality-gate-subagent.md) | 子代理双重质量门模式（事前约束+事后校验） | L2 |  |
| [双轨元数据一致性模式：Frontmatter-正文漂移与TOML双星同步](./dual-track-metadata-consistency.md) | 双轨元数据一致性模式：Frontmatter-正文漂移与TOML双星同步 | L1 | `metadata` `frontmatter` `toml` |
| [双轨演进制：依赖成熟度渐进切换模式](./dual-track-progressive-evolution.md) | 双轨演进制：依赖成熟度渐进切换模式 | L1 |  |
| [重复代码利息模型：复制一时爽，维护火葬场](./duplication-interest-model.md) | 重复代码有利息成本：复制时节省几秒钟本金，但每次修改需同步改所有副本付利息，遗漏副本导致bug付违约金。维护成本与需要同步修改的位置数量成正比。决策矩阵：重复2次+逻辑可能变→应该提取；重复≥3次→必须提取。 | L1 | `重复代码` `DRY` `技术债务` |
| [弹性流程分级：按变更风险选择流程路径](./elastic-workflow-classification.md) | 弹性流程分级：按变更风险选择流程路径 | L2 |  |
| [熵增定律自动化第一性原理（Entropy Law: Automation Against Chaos）](./entropy-law-automation-principle.md) | 熵增定律自动化第一性原理（Entropy Law: Automation Against Chaos） | L2 | `第一性原理` `熵增定律` `自动化` |
| [证据链工程化（过程约束 → 可审计证据资产）](./evidence-chain-engineering.md) | 证据链工程化（过程约束 → 可审计证据资产） | L1 | `证据链` `合规审计` `过程留痕` |
| [证据时序门](./evidence-timing-gate.md) | 证据时序门 | L1 | `不可逆动作` `证据就绪` `资格门` |
| [豁免机制合法化](./exemption-mechanism-legalization.md) | 豁免机制合法化 | L2 | `exemption` `governance` `legalization` |
| [讲解自犯效应（Explainer Self-Violation Effect）](./explainer-self-violation-effect.md) | 讲解自犯效应（Explainer Self-Violation Effect） | L2 | `元认知` `认知偏差` `讲解自犯` |
| [显式报错优于静默降级：自动化系统故障显性化原则](./fail-loud-over-silent-fallback.md) | 显式报错优于静默降级：自动化系统故障显性化原则 | L2 | `显式报错` `静默降级` `故障显性化` |
| [用户反馈措辞诊断模式（Feedback Wording Diagnosis）](./feedback-wording-diagnosis.md) | 用户反馈措辞诊断模式（Feedback Wording Diagnosis） | L1 |  |
| [文件创建前置检查模式（File Creation Precheck Pattern）](./file-creation-precheck-pattern.md) | 文件创建前置检查模式（File Creation Precheck Pattern） | L3 |  |
| [第一性原理调试法（First-Principles Debugging）](./first-principles-debugging.md) | 第一性原理调试法（First-Principles Debugging） | L2 | `第一性原理` `调试方法论` `Bug修复` |
| [第一性原理决策质量门禁（First Principles Decision Quality Gate）](./first-principles-decision-quality-gate.md) | 第一性原理决策质量门禁（First Principles Decision Quality Gate） | L1 | `first-principles` `decision-quality` `cognitive-bias` |
| [五要素Skill格式标准化：从通用工具文档到项目标准Skill的改造](./five-factor-skill-format-standardization.md) | 五要素Skill格式标准化：从通用工具文档到项目标准Skill的改造 | - |  |
| [五闸上线](./five-gate-launch-acceptance.md) | 用真机基线 / 对外能力 / 素材与内容 / 合规长尾 / 上线后复测五道闸，把「AI 能做出东西」推进到「别人能用」；案例：零基础用 Meoo 做微信小程序（1 次验证，待第二案例升 L1.5） | L1-draft | `上线验收` `环境分层` `对外能力` `合规长尾` |
| [五层治理体系架构模式](./five-layer-governance-architecture.md) | 五层治理体系架构模式 | L2 |  |
| [格式证据优先于记忆模式（Format Evidence Over Memory Pattern）](./format-evidence-over-memory-pattern.md) | 格式证据优先于记忆模式（Format Evidence Over Memory Pattern） | L2 |  |
| [四维留余框架：不确定环境下长期存续的冗余管理策略](./four-dimension-margin-framework.md) | 四维留余框架：不确定环境下长期存续的冗余管理策略 | L2 | `风险管理` `冗余` `决策` |
| [外部依赖四不原则](./four-negatives-external-dependency.md) | 外部依赖四不原则 | L3 | `governance` `external-dependency` `vendor` |
| [第一性原理多维证伪验收法](./fp-multi-dimensional-falsification.md) | 第一性原理多维证伪验收法 | L1 |  |
| [基线型门禁的写盘不变量：生成器不得洗白漂移](./gate-baseline-write-invariants.md) | 基线型门禁的写盘不变量：生成器不得洗白漂移 | L1 |  |
| [治理×引擎双件闭环](./governance-engine-dual-loop.md) | 治理×引擎双件闭环 | L1.5 | `治理×引擎` `双件闭环` `自进化` |
| [治理基建四层递进模型](./governance-four-layer-progressive.md) | 治理基建四层递进模型 | L2 |  |
| [治理演化三阶段：修复→预防→闭环](./governance-three-stage-evolution.md) | 治理演化三阶段：修复→预防→闭环 | L2 | `meta-methodology` `governance` `quality` |
| [治理层级优先级排序法（Governance Tier Priority）](./governance-tier-priority.md) | 治理层级优先级排序法（Governance Tier Priority） | L1 |  |
| [Harness架构分层模式](./harness-architecture-layered-model.md) | Harness是模型接入真实世界之前的运行骨架，包含Workflow/Tools/Permissions/Memory/Evaluation五层架构，最小核心骨架为chooseTool→runTool→updateContext→saveArtifacts→shouldStop。核心反常识结论：模型只是引擎，Harness才是整辆车。操作步骤包括Workflow设计（打破单轮问答循环）、文件系统记忆（冷热分层）、权限与恢复设计（三级权限）。反模式包括参数崇拜、上下文窗口越大越好、单轮问答逻辑。迁移验证覆盖智能体测试平台、文档自动化工具、数据分析平台、传统软件开发流程。 | L1 | `Harness` `Agent架构` `运行时设计` |
| [不可变约束清单模式：踩坑经验的工程化沉淀](./immutable-constraint-documentation.md) | 每一条都对应过真实的失败现场，**禁止凭印象撤销**。 | - |  |
| ["实现→审查→加固"三段式SOP：核心机制类代码开发流程](./implement-review-harden-sop.md) | "实现→审查→加固"三段式SOP：核心机制类代码开发流程 | L2 |  |
| [索引优于记忆原则（Index Over Memorization Principle）](./index-over-memorization.md) | 索引优于记忆原则（Index Over Memorization Principle） | L2 | `索引优先` `认知分工` `外部记忆` |
| [Governance Strategy](./index.md) | Governance Strategy | - |  |
| [知识沉淀二次验证SOP](./knowledge-crystallization-second-validation-sop.md) | 知识沉淀二次验证SOP | L1 |  |
| [知识沉淀「中间产物→质量门→最终产出」双层架构模式](./knowledge-dual-layer-architecture.md) | 知识沉淀「中间产物→质量门→最终产出」双层架构模式 | L1 |  |
| [知识资产「萃取→归档→删除」生命周期闭环模式](./knowledge-lifecycle-extract-archive-delete.md) | 知识资产「萃取→归档→删除」生命周期闭环模式 | L1-draft | `methodology` `knowledge-management` `lifecycle` |
| [知识库→指令集转化管道（Knowledge-to-Command Pipeline）](./knowledge-to-command-pipeline.md) | 知识库→指令集转化管道（Knowledge-to-Command Pipeline） | L1 | `knowledge-base` `command-set` `methodology-adoption` |
| [分层分级降维模式（Layered Priority Dimension Reduction）](./layered-priority-dimension-reduction.md) | 分层分级降维模式（Layered Priority Dimension Reduction） | L1 | `分层架构` `优先级分级` `复杂系统` |
| [分层修复验证法（Layered Repair Verification）](./layered-repair-verification.md) | 分层修复验证法（Layered Repair Verification） | L1 | `分层修复` `验证闭环` `分层错误屏蔽` |
| [Learn-Validate-Adopt：外部标准采用三步法](./learn-validate-adopt.md) | Learn-Validate-Adopt：外部标准采用三步法 | L1 |  |
| [台账存量审计：注册清单与磁盘存量的一致性审计法](./ledger-stock-consistency-audit.md) | 台账存量审计：注册清单与磁盘存量的一致性审计法 | L2 | `ledger` `inventory-audit` `shadow-assets` |
| [本地依赖缓存代理体系：多层缓存加速构建](./local-dependency-cache-proxy.md) | 本地依赖缓存代理体系：多层缓存加速构建 | L1-draft |  |
| [本地不可自测面的显式立项](./locally-unobservable-surface-explicit-scoping.md) | 本地不可自测面的显式立项 | L1 |  |
| [审查低危问题「登记不修」闭环门](./low-risk-wontfix-closure-gate.md) | 审查低危问题「登记不修」闭环门 | L1 | `review-closure` `wontfix` `risk-acceptance` |
| [元方法论自举行动计划——七概念触发匹配CLI工具](./meta-bootstrap-action-plan.md) | 元方法论自举行动计划——七概念触发匹配CLI工具 | L1 | `行动计划` `元方法论` `自举验证` |
| [元方法论自举模式](./meta-methodology-bootstrap.md) | 元方法论自举模式 | L2 | `meta-methodology` `bootstrap` `self-validation` |
| [元复盘闭环：交付后主动自我审查的完整改进循环](./meta-retrospective-closed-loop.md) | 元复盘闭环：交付后主动自我审查的完整改进循环 | L1 | `meta-retrospective` `closed-loop` `self-correction` |
| [指令集元审查设计模式（Meta-Review-in-Command）](./meta-review-in-command.md) | 指令集元审查设计模式（Meta-Review-in-Command） | L1 | `meta-review` `self-validation` `command-set` |
| [方法论构造性验证](./methodology-constructive-validation.md) | 方法论构造性验证 | L2 | `meta-methodology` `constructive-validation` `bootstrap` |
| [方法论自反性测试（Methodology Reflexivity Test）](./methodology-reflexivity-test.md) | 方法论自反性测试（Methodology Reflexivity Test） | L2 | `方法论` `自反性` `自指` |
| [迁移窗口的结构约定对齐法（迁入即治理）](./migration-triggered-convention-alignment.md) | 迁移窗口的结构约定对齐法（迁入即治理） | L1 |  |
| [专项突破资产化标准流程](./milestone-breakthrough-assetization-process.md) | 专项突破资产化标准流程 | L1-experimental | `methodology` `process` `assetization` |
| [最小充分脚手架选型法](./minimal-sufficient-scaffold-selection.md) | 最小充分脚手架选型法 | L1-draft | `ai-agent` `agent-harness` `技术选型` |
| [模块大小-Bug密度非线性相关模式（Module Size-Bug Density Correlation）](./module-size-bug-correlation.md) | 模块大小-Bug密度非线性相关模式（Module Size-Bug Density Correlation） | L1-draft |  |
| [机制组合互斥预检模式（Mutual-Exclusion Composability Precheck）](./mutual-exclusion-composability-precheck.md) | 机制组合互斥预检模式（Mutual-Exclusion Composability Precheck） | L1-实验性 | `mutual-exclusion` `composability` `double-insurance` |
| [MVP未验证代码债务模式（MVP Unvalidated Code Debt）](./mvp-unvalidated-code-debt.md) | MVP未验证代码债务模式（MVP Unvalidated Code Debt） | L1-draft |  |
| [边界成对交付](./negative-boundary-paired-delivery.md) | 边界成对交付 | L1 | `negative-boundary` `paired-delivery` `single-source` |
| [净时薪四问](./net-value-four-questions.md) | 净时薪四问 | L1-draft | `决策框架` `选项筛选` `净收益` |
| [不重构清单：明确划定不改动边界防止范围蔓延](./no-touch-list.md) | 不重构清单：明确划定不改动边界防止范围蔓延 | L2 |  |
| [去噪容器：固定周期高密度冲刺的双层组织设计](./noise-free-container.md) | 去噪容器：固定周期高密度冲刺的双层组织设计 | L1 | `去噪容器` `驻场冲刺` `注意力管理` |
| [缺陷放大与非线性纠偏成本模式（Defect Amplification & Nonlinear Correction Cost）](./nonlinear-correction-cost.md) | 缺陷放大与非线性纠偏成本模式（Defect Amplification & Nonlinear Correction Cost） | L2 | `非线性成本` `缺陷放大` `质量左移` |
| [私域内容单向脱敏四步法](./one-way-anonymization-four-steps.md) | 私域内容单向脱敏四步法 | L1 | `anonymization` `privacy` `desensitization` |
| [编排-执行分层法](./orchestration-execution-layering.md) | 编排-执行分层法 | L1 |  |
| [企业级AI Agent平台9维度选型评估框架](./P-AGENT-SELECT-001-agent-platform-selection-framework.md) | 企业级AI Agent平台9维度选型评估框架 | L1 |  |
| [AI Agent 平台选型 9 维度评分卡（可直接套用）](./P-AGENT-SELECT-001-agent-platform-selection-scorecard.md) | 企业级 AI Agent 平台/框架选型的 9 维度加权评分卡（含权重、1-5分标准、加权公式、示例打分、决策建议）。复制本文件填写候选平台分数，计算加权总分直接排序。可用于 Dify/Coze/LangGraph/LlamaIndex/AutoGen/AgentKit 等任何 Agent 平台或 AI 基础设施选型。 | - | `选型评估` `Agent平台` `决策工具` |
| [智能体从Demo到生产的12项检查清单](./P-DEMO-TO-PROD-003-demo-to-prod-checklist.md) | 智能体从Demo到生产的12项检查清单 | L1 |  |
| [存量业务系统智能化改造5步SOP](./P-LEGACY-AI-UPGRADE-002-legacy-ai-upgrade-sop.md) | 存量业务系统智能化改造5步SOP | L1 |  |
| [知识类项目Spec「硬软AC双轨验收」模式](./P-SPEC-AC-DUAL-TRACK-004-spec-hard-soft-ac-dual-track-acceptance.md) | 知识类项目Spec「硬软AC双轨验收」模式 | L1 |  |
| [模式入库三维去重裁决](./pattern-dedup-three-axis-ruling.md) | 模式入库三维去重裁决 | L1 | `pattern-dedup` `knowledge-sedimentation` `three-axis-ruling` |
| [模式渐进式工具提取：L1实验阶段即可提取轻量工具](./pattern-tooling-progressive-extraction.md) | 模式渐进式工具提取：L1实验阶段即可提取轻量工具 | L1 | `pattern-tooling` `progressive-extraction` `checklist` |
| [性能优化五步法：测量→诊断→优化→验证→萃取](./performance-optimization-five-step-method.md) | 性能优化五步法：测量→诊断→优化→验证→萃取 | L1-实验性 | `performance-optimization` `five-step-method` `measure-diagnose-optimize-verify-extract` |
| [分层渐进优化策略：安全场景先行+复杂场景后置的风险控制方法论](./phased-incremental-optimization.md) | 分层渐进优化策略：安全场景先行+复杂场景后置的风险控制方法论 | L2-validated | `optimization` `risk-control` `phased-delivery` |
| [方法论推广渐进式验证模式](./phased-rollout-validation.md) | 方法论推广渐进式验证模式 | L2 |  |
| [插件桥接规范集成法](./plugin-bridge-standard-integration.md) | 插件桥接规范集成法 | L1 | `agent-platform` `workspace-governance` `plugin` |
| [践行鸿沟与递归践行定律（Practice Gap & Recursive Practice Law）](./practice-gap-recursive-practice.md) | 践行鸿沟与递归践行定律（Practice Gap & Recursive Practice Law） | L3 | `践行鸿沟` `递归践行` `认知偏差` |
| [流程合规 vs 经验直觉区分模式（Process Compliance vs Experience Intuition）](./process-vs-experience-intuition.md) | 流程合规 vs 经验直觉区分模式（Process Compliance vs Experience Intuition） | L2 |  |
| [递进式需求澄清：先定范围、再定细节](./progressive-requirement-clarification.md) | 递进式需求澄清：先定范围、再定细节 | L2 |  |
| [证明有用性自检模式](./prove-usefulness-check.md) | 证明有用性自检模式 | L2 |  |
| [发布链四段核验](./publication-chain-stage-verification.md) | 发布链四段核验 | L1-draft | `发布核验` `部署链` `多远端` |
| [Python 标准库系统优化四步法：基线采集→能力映射→量化验证→测试兜底](./python-stdlib-systematic-optimization-four-steps.md) | Python 标准库系统优化四步法：基线采集→能力映射→量化验证→测试兜底 | L1-draft | `python` `stdlib` `code-coverage` |
| [质量资产沉淀闭环模式（Quality Asset Accumulation Loop）](./quality-asset-accumulation-loop.md) | 质量资产沉淀闭环模式（Quality Asset Accumulation Loop） | L1 | `资产沉淀` `质量闭环` `知识积累` |
| [质量保证三层分工模型（Quality Assurance Three-Layer Model）](./quality-assurance-three-layer-model.md) | 质量保证三层分工模型（Quality Assurance Three-Layer Model） | L2 | `质量保证` `三层分工` `自动化` |
| [引用即触发（Reference-as-Trigger）协作模式](./reference-as-trigger.md) | 引用即触发（Reference-as-Trigger）协作模式 | L2 |  |
| [发布资格不变量与发布路径对账](./release-eligibility-invariant-gate.md) | 发布资格不变量与发布路径对账 | L1 |  |
| [风险转移非意图后果模型](./risk-transfer-unintended-consequences.md) | 风险转移非意图后果模型 | L1 | `风险管理` `供应链` `决策陷阱` |
| [角色最小化原则（RACI扩展优先于角色新增）](./role-minimization-principle.md) | 角色最小化原则（RACI扩展优先于角色新增） | L1 |  |
| [根因诊断模式](./root-cause-diagnosis.md) | 根因诊断模式 | L2 |  |
| [场景区间选型法](./scenario-interval-selection.md) | 场景区间选型法 | L1-draft | `技术选型` `根社区` `开源治理` |
| [安全基线跨实例统一：多实例默认姿态的对齐拉平法](./security-baseline-cross-instance-alignment.md) | 安全基线跨实例统一：多实例默认姿态的对齐拉平法 | L1 | `security-baseline` `default-deny` `multi-instance` |
| [自指性规范体系（Self-Referential Specification System）](./self-referential-spec-system.md) | 自指性规范体系（Self-Referential Specification System） | L1 |  |
| [原子提交会话边界原则（Session-Boundary-Commit）](./session-boundary-commit.md) | 原子提交会话边界原则（Session-Boundary-Commit） | L1 |  |
| [七概念方法论自举对抗性审查报告](./seven-concepts-adversarial-review.md) | 七概念方法论自举对抗性审查报告 | L2 | `方法论` `七概念` `治理策略` |
| [七概念五种核心组合应用流程](./seven-concepts-core-workflows.md) | 七概念五种核心组合应用流程 | L2 | `方法论` `七概念` `治理策略` |
| [七概念交互机制与接口规范](./seven-concepts-interaction-spec.md) | 七概念交互机制与接口规范 | L2 | `方法论` `七概念` `治理策略` |
| [七概念方法论体系索引](./seven-concepts-methodology-index.md) | 七概念方法论体系索引 | L2 | `方法论` `七概念` `治理策略` |
| [七概念本质定位与五层层级模型](./seven-concepts-positioning-model.md) | 七概念本质定位与五层层级模型 | L2 | `方法论` `七概念` `治理策略` |
| [七概念方法论质量标准与检查清单](./seven-concepts-quality-standards.md) | 七概念方法论质量标准与检查清单 | L2 | `方法论` `七概念` `治理策略` |
| [七概念方法论统一速查手册](./seven-concepts-quick-reference.md) | 七概念方法论统一速查手册 | L2 | `方法论` `七概念` `治理策略` |
| [七概念方法论体系-项目全面系统性复盘报告](./seven-concepts-retrospective-report.md) | 七概念方法论体系-项目全面系统性复盘报告 | L2 | `方法论` `七概念` `治理策略` |
| [七概念组合触发决策树](./seven-concepts-trigger-decision-tree.md) | 七概念组合触发决策树 | L2 | `方法论` `七概念` `治理策略` |
| [共享索引计数耦合与同批判决](./shared-index-count-coupling.md) | 共享索引计数耦合与同批判决 | L2 | `shared-index` `count-coupling` `atomic-commit` |
| [短指令模式](./short-command-patterns.md) | 短指令模式 | L2 |  |
| [简单任务高风险定律（Simple Task High-Risk Law）](./simple-task-high-risk.md) | 简单任务高风险定律（Simple Task High-Risk Law） | L2 | `简单任务陷阱` `认知偏差` `System1接管` |
| [单一权威源与多载体声明面对齐](./single-authority-declaration-alignment.md) | 单一权威源与多载体声明面对齐 | L2 |  |
| [Skill迁移位置治理：统一Skill存放位置的五步标准化流程](./skill-migration-position-governance.md) | Skill迁移位置治理：统一Skill存放位置的五步标准化流程 | - |  |
| [快照对拍迁移法](./snapshot-parity-migration.md) | 快照对拍迁移法 | L1 |  |
| [规范可发现性保障模式（Spec Discoverability Guarantee）](./spec-discoverability-guarantee.md) | 规范可发现性保障模式（Spec Discoverability Guarantee） | L1 |  |
| [规范层纵深防御模型：安全设计前置](./spec-level-defense-in-depth.md) | 规范层纵深防御模型：安全设计前置 | L2 |  |
| [Spec引用验证通用原则（Specification Reference Validation Pattern）](./spec-reference-validation.md) | Spec引用验证通用原则（Specification Reference Validation Pattern） | L2 |  |
| [规范三同步原则：新规范落地必须完成的三个同步动作](./spec-triple-sync.md) | 新规范发布后必须立即完成三个同步动作：①顶层开发规范引用 ②导航入口更新 ③存量迁移示范，三个动作缺一不可，解决"规范悬空"问题——规范写了但没人看、看到了不会用、想用但没示例 | L2 | `规范落地` `治理策略` `文档索引` |
| [止损前置倒排（硬截止 + 不可控依赖 → 计划内止损）](./stop-loss-backward-scheduling.md) | 止损前置倒排（硬截止 + 不可控依赖 → 计划内止损） | L1 | `止损` `倒排计划` `硬截止` |
| [强约束语言自检启发式](./strong-constraint-self-check.md) | 强约束语言自检启发式 | L1 |  |
| [结构阅读先行（Structure-First Extension）](./structure-first-extension.md) | 结构阅读先行（Structure-First Extension） | L3 |  |
| [风格锚定一致性保证法](./style-anchoring-consistency.md) | 风格锚定一致性保证法 | L1 |  |
| [子代理职责分层模式](./subagent-responsibility-layering.md) | Subagent的本质是职责分层而非简单分工，主代理专注判断和归纳，子代理负责高噪音强搜索弱决策工作，核心机制是上下文污染隔离。职责分层架构分为主代理（决策层：目标判断、归纳收敛、最终决策、结果摘要）和子代理（执行层：日志检索、文件搜索、测试缺口分析、代码审查、数据采集、模式匹配）。操作步骤包括定义子代理角色、建立摘要传递协议、实现上下文污染隔离。反模式包括子代理=并行加速、主代理亲自做搜索、子代理返回原始数据。迁移验证覆盖七概念执行流程、代码审查平台、数据分析报告生成、团队项目管理。 | L1 | `Subagent` `职责分层` `上下文隔离` |
| [子模块目录约定模式（Submodule Directory Convention）](./submodule-directory-convention.md) | 子模块目录约定模式（Submodule Directory Convention） | L1-draft |  |
| [对称目录结构设计（Symmetric Directory Structure）](./symmetric-directory-structure.md) | 本目录是 <区域名称> 区域的规范元数据容器。 | L3 | `directory-structure` `architecture-symmetry` `governance` |
| [任务类型优先索引模式（Task-Type-First Indexing）](./task-type-first-indexing.md) | 任务类型优先索引模式（Task-Type-First Indexing） | L1 |  |
| [技术选型「偏好-惯例-本质」三查法（Preference-Convention-Essence Three Checks）](./tech-selection-three-checks.md) | 技术选型「偏好-惯例-本质」三查法（Preference-Convention-Essence Three Checks） | L2 | `decision-making` `tech-selection` `three-checks` |
| [权宜之计技术债追踪（Technical Debt Workaround Tracking）](./technical-debt-workaround-tracking.md) | 权宜之计技术债追踪（Technical Debt Workaround Tracking） | L1 | `技术债` `权宜之计` `临时方案` |
| [临时目录「可再生分级」清理法](./temp-directory-recoverability-triage.md) | 临时目录「可再生分级」清理法 | L1-draft | `临时目录` `清理` `可再生性` |
| [模板跨平台验证模式（Template Cross-Platform Validation）](./template-cross-platform-validation.md) | 模板跨平台验证模式（Template Cross-Platform Validation） | L1-draft |  |
| [模板占位符的粒度设计原则](./template-placeholder-granularity-design.md) | 模板占位符的粒度设计原则 | L2 |  |
| [测试覆盖率边际收益递减拐点](./test-coverage-diminishing-returns.md) | 测试覆盖率边际收益递减拐点 | L1 |  |
| [三之位：二元僵持的关系位破解法](./three-as-relation-position.md) | 三之位：二元僵持的关系位破解法 | L2 | `三之位` `关系位` `二元对立` |
| [规则落地三层模型：定义+痕迹+验证](./three-layer-rule-enforcement.md) | 规则落地三层模型：定义+痕迹+验证 | L2 |  |
| [规范约束三层次模型（Three-Layer Spec Constraint Model）](./three-layer-spec-constraint.md) | 规范约束三层次模型（Three-Layer Spec Constraint Model） | L2 |  |
| [问题解决三层跃迁范式（Three-Level Problem Solving Paradigm）](./three-level-problem-solving.md) | 问题解决三层跃迁范式（Three-Level Problem Solving Paradigm） | L1 |  |
| [三对象分账法](./three-object-ledger.md) | 三对象分账法 | L1 | `交付客体分账` `工具资格` `许可登记` |
| [三段式内容验证模式：任务级→专项→终验](./three-stage-content-validation.md) | 三段式内容验证模式：任务级→专项→终验 | L1 |  |
| [三态决策模式：做/明确不做/推迟（Do/Explicitly-No/Defer）](./three-state-decision.md) | 三态决策模式：做/明确不做/推迟（Do/Explicitly-No/Defer） | L1 | `decision-making` `governance` `retrospective` |
| [三层看板体系：看-管-建全生命周期覆盖](./three-tier-board-system.md) | 三层看板体系：看-管-建全生命周期覆盖 | L1 |  |
| [三层治理模型：原子化→自动化→验证](./three-tier-governance.md) | 三层治理模型：原子化→自动化→验证 | L3 | `governance` `quality` `three-tier` |
| [三区域边界模型](./three-zone-boundary-model.md) | 三区域边界模型 | L2 | `governance` `external-dependency` `boundary` |
| [工具链项目五阶段演进路径](./toolchain-five-stage-evolution.md) | 工具链项目五阶段演进路径 | L1 |  |
| [三角困境→架构级解决框架](./trilemma-architectural-resolution.md) | 三角困境→架构级解决框架 | L1 | `三角困境` `架构级突破` `困境突破` |
| [文档治理双维度检查模型（Two-Dimension Document Governance Model）](./two-dimension-document-governance.md) | 文档治理双维度检查模型（Two-Dimension Document Governance Model） | L2 |  |
| [两阶段开发模式（Two-Phase Development: Validate First, Optimize Later）](./two-phase-development.md) | 两阶段开发模式（Two-Phase Development: Validate First, Optimize Later） | L1-draft |  |
| [第三方供应商全生命周期治理模型](./vendor-lifecycle-governance.md) | 第三方供应商全生命周期治理模型 | L1 |  |
| [核验范围限定](./verification-scope-bounding.md) | 核验范围限定 | L1 | `核验范围` `结论口径` `证据边界` |
| [版本涟漪Grep清扫模式：单点更新后的多点引用同步](./version-ripple-grep-sweep.md) | 版本涟漪Grep清扫模式：单点更新后的多点引用同步 | L2 | `version-control` `consistency` `grep` |
| [Wiki双轨Frontmatter规范模式](./wiki-dual-track-frontmatter.md) | Wiki双轨Frontmatter规范模式 | L2 |  |
| [Wiki创作三查流程模式（Wiki Pre-Creation Three Checks Pattern）](./wiki-pre-creation-three-checks.md) | Wiki创作三查流程模式（Wiki Pre-Creation Three Checks Pattern） | L3 |  |

## 📁 子目录导航

| 子目录 | 文档数 | 说明 |
|--------|--------|------|
| ✅ [Cases](./cases/README.md) | 1 | （1个子目录） |
| ✅ [Exercises](./exercises/README.md) | 4 |  |


<!-- README_INDEX_END -->

## 🔗 相关资源

- [🏠 返回上级：方法论模式](../README.md)
- [📚 文档首页](../../../../index.md)

---

<!-- generated by generate-readme.py on 2026-12-15 -->
