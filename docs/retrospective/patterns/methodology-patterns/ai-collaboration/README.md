---
type: Pattern
id: "docs-retrospective-patterns-methodology-patterns-ai-collaboration-index"
title: "AI 协作模式"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/patterns/methodology-patterns/ai-collaboration/README.toml"
category: "retrospective"
date: "2026-07-09"
---
# AI 协作模式

> 本目录 README 由 `generate-readme.py` 自动生成，可根据需要补充概述和导航说明。

<!-- README_INDEX_START -->

## 📄 文档索引

| 文档 | 说明 | 成熟度 | 标签 |
|------|------|--------|------|
| [行动优先Agent输出模式](./action-first-output-paradigm.md) | 行动优先Agent输出模式 | L2 已验证 |  |
| [对抗式审查 Prompt 模式（Adversarial Review Prompt Pattern）](./adversarial-review-prompt-pattern.md) | 对抗式审查 Prompt 模式（Adversarial Review Prompt Pattern） | L2 | `提示词工程` `对抗式审查` `代码审查` |
| [AI Agent 工作手册模式：.agents/ 目录让智能体高效参与项目](./ai-agent-workspace-handbook.md) | AI Agent 工作手册模式：.agents/ 目录让智能体高效参与项目 | - |  |
| [AI 多模态全栈开发闭环（AI Multimodal Full-Stack Development Loop）](./ai-multimodal-fullstack-dev-loop.md) | AI 多模态全栈开发闭环（AI Multimodal Full-Stack Development Loop） | L2 |  |
| [AI Skill 判断层设计模式](./ai-skill-judgment-layer.md) | AI Skill 判断层设计模式 | L2 |  |
| [AI系统透明优先原则（Transparency Over Cleverness Principle / Human-in-the-Loop by Default）](./ai-transparency-over-cleverness.md) | AI系统透明优先原则（Transparency Over Cleverness Principle / Human-in-the-Loop by Default） | L2 |  |
| [主动介入 Agent 模式（Ambient Proactive Agent）](./ambient-proactive-agent.md) | 主动介入 Agent 模式（Ambient Proactive Agent） | L2-validated |  |
| [分批创作+独立质检模式](./batched-creation-independent-review.md) | 分批创作+独立质检模式 | L2 |  |
| [双语提示词工程（Bilingual Prompt Engineering）](./bilingual-prompt-engineering.md) | 双语提示词工程（Bilingual Prompt Engineering） | L2 |  |
| [引文回证对账](./citation-evidence-reconciliation.md) | 引文回证对账 | L1-draft | `引用核查` `独立核验` `机械枚举` |
| [条款锚定四防线](./clause-anchored-four-defenses.md) | 高风险领域用 AI 做安全/合规/质检判断：条款锚定（无条款不出结论、条款号人工回核）+ 四道防线（置信度可见/一键纠偏/防幻觉开关/人工审核闸前置）+ 五步留痕 + 三类指标复盘；含 7 反模式与 6 条 V 意见；案例：秒悟 Meoo 高铁技师安全巡检（单源自述 flagged，1 次方法抽取，待第二现场升 L1.5） | L1-draft | `条款锚定` `防幻觉` `人工审核闸` |
| [代码渲染视频路线](./code-rendered-video-route.md) | 先判代码渲染/视频模型/剪映插件/漫剧插件四条路线，再写六件套时间分段提示词契约与可编辑交付；含 5 条反模式、12 项检查清单与 7 条检验标准；案例：TRAE 官方 CodeToVideo 教程（59 事实/25 项 P0 核验 17✅8⚠️0❌，1 次方法抽取，待第二团队/产品验证升 L1.5） | L1-draft | `代码渲染` `CodeToVideo` `路线判定` `时间分段提示词` |
| [上下文生命周期分层管理模式](./context-lifecycle-layering.md) | 上下文生命周期分层管理模式 | L2 |  |
| [Context 恢复协议重执行模式（Context Recovery Protocol Rerun）](./context-recovery-protocol.md) | Context 恢复协议重执行模式（Context Recovery Protocol Rerun） | L2 |  |
| [对话Agent四层评测模式（Dialog Agent Four-Layer Evaluation）](./dialog-agent-four-layer-evaluation.md) | 对话Agent四层评测模式（Dialog Agent Four-Layer Evaluation） | L1 | `Agent评测` `对话系统` `四层架构` |
| [双区开发模型](./dual-zone-development-model.md) | 双区开发模型 | L2 |  |
| [生态壁垒评估框架（Ecosystem Barrier Evaluation）](./ecosystem-barrier-evaluation.md) | 生态壁垒评估框架（Ecosystem Barrier Evaluation） | L2 |  |
| [编辑-验证分离模式](./edit-verify-separation.md) | 编辑-验证分离模式 | L2 | `ai-collaboration` `quality-assurance` `workflow` |
| [只讲不改勘察法](./explain-only-reconnaissance.md) | 只讲不改勘察法 | L1-draft | `只读勘察` `零改动验收` `陌生代码库` |
| [外部内容事实验证](./external-content-fact-verification.md) | 外部内容事实验证 | L2 | `ai-collaboration` `fact-checking` `hallucination-defense` |
| [外部技术文章学习三阶段闭环（LAV模型）](./external-tech-article-learning-closed-loop.md) | 外部技术文章学习三阶段闭环（LAV模型） | L1 | `ai-collaboration` `knowledge-management` `learning` |
| [文件存在性验证门模式（File Existence Verification Gate）](./file-existence-verification-gate.md) | 文件存在性验证门模式（File Existence Verification Gate） | L2 | `文件验证` `存在性检查` `上下文压缩幻觉` |
| [细粒度最小权限模式](./fine-grained-least-privilege.md) | 细粒度最小权限模式 | L1 | `security` `least-privilege` `permission-model` |
| [一等公民抽象模式](./first-citizen-abstraction.md) | 一等公民抽象模式 | L1-draft |  |
| [第一性原理 Prompt 模式（First-Principles Prompt Pattern）](./first-principles-prompt-pattern.md) | 第一性原理 Prompt 模式（First-Principles Prompt Pattern） | L3 | `提示词工程` `第一性原理` `Prompt模式` |
| [「四卡首跑法」：四步四产出 + 跑三次](./four-cards-first-run.md) | 把「一件重复工作第一次交给 AI」拆成四张可交接的卡（业务问题卡→工具选择与理由→现场实操记录→复跑行动计划），写清 AI 做什么、人检查什么，五维验收 + 跑三次才算数；案例：一场线下 AI 提效工作坊的招募文（单源 flagged·零结果数据，1 次方法抽取，待第二场景升 L1.5） | L1-draft | `工作坊设计` `业务问题卡` `三次复跑` |
| [四要素任务书法](./four-element-task-brief.md) | 四要素任务书法 | L1-draft | `任务书` `停点` `回报项` |
| [四问成技法](./four-question-skill-spec.md) | 四问成技法 | L1-draft | `技能固化` `四问` `触发条件` |
| [生成-验证闭环模式（Generation-Validation Closed Loop）](./generation-validation-closed-loop.md) | 生成-验证闭环模式（Generation-Validation Closed Loop） | L2 | `生成-验证闭环` `first-principles` `adversarial-review` |
| [生成艺术提示词契约（Generative-Art Prompt Contract）](./generative-art-prompt-contract.md) | 生成艺术/动效的提示词契约：三问定输入（词/参考图/参考视频）→开篇三件事→七段骨架→可复现三件套（固定步长/固定种子/?t 定位）→零 UI 禁令与 ×→✓ 避坑清单→验收断言（按时刻/按阶段）；含 7 条反模式与 6 条 V 意见；案例：秒悟 Meoo 数字艺术动画教程（单案例 draft，L1-draft） | L1-draft | `生成艺术` `提示词契约` `p5.js` |
| [Gotchas 领域特化：在通用模板框架上补充模块特有陷阱](./gotchas-domain-specialization.md) | Gotchas 领域特化：在通用模板框架上补充模块特有陷阱 | L1 |  |
| [隔离验证法：大树里的局部变更如何只验自己](./hermetic-isolated-verification.md) | 隔离验证法：大树里的局部变更如何只验自己 | L2 | `hermetic-verification` `isolated-build` `concurrent-writes` |
| [诚实承认局限性信任构建策略](./honest-limitation-acknowledgment.md) | 诚实承认局限性信任构建策略 | L1 | `信任构建` `局限性承认` `诚实沟通` |
| [人机协作70/30分工定律（Human-AI Collaboration 70/30 Rule）](./human-ai-collaboration-70-30-rule.md) | 人机协作70/30分工定律（Human-AI Collaboration 70/30 Rule） | L2 | `人机协作` `70/30定律` `分工` |
| [「辅助人工」而非「全自动」的人机协作设计](./human-in-the-loop-augmentation.md) | 「辅助人工」而非「全自动」的人机协作设计 | L2 | `人机协作` `Human-in-the-loop` `AI辅助` |
| [增量单文件 AI 开发（对话式开发 → 质量可验证）](./incremental-single-file-ai-development.md) | 增量单文件 AI 开发（对话式开发 → 质量可验证） | L1 | `AI 辅助开发` `增量迭代` `单文件交付` |
| [Ai Collaboration](./index.md) | Ai Collaboration | - |  |
| [隔离优于共享模式](./isolation-over-sharing.md) | 隔离优于共享模式 | L1-draft |  |
| [分层缓存模式](./layered-caching-pattern.md) | 分层缓存模式 | L2-validated | `LLM` `Token` `Caching` |
| [按需加载懒加载模式](./lazy-loading-pattern.md) | 按需加载懒加载模式 | L2-validated | `LLM` `Token` `Lazy-Loading` |
| [LLM Token优化反模式集](./llm-token-optimization-anti-patterns.md) | LLM Token优化反模式集 | L2-validated | `LLM` `Token` `Optimization` |
| [分层分治MapReduce模式](./mapreduce-divide-conquer.md) | 分层分治MapReduce模式 | L2-validated | `LLM` `Token` `Long-Context` |
| [Markdown即接口：用Markdown同时承载人类阅读与机器调用](./markdown-as-interface.md) | Markdown即接口：用Markdown同时承载人类阅读与机器调用 | L4 |  |
| [中等规模任务合并委派策略（Medium-Scale Task Merged Delegation Strategy）](./medium-task-merged-delegation-strategy.md) | 中等规模任务合并委派策略（Medium-Scale Task Merged Delegation Strategy） | L2 | `子代理委派` `任务合并` `任务拆分` |
| [模块级 .agents/ 扩展模式：通过继承避免重复，仅补充模块特化](./module-level-agents-extension.md) | 模块级 .agents/ 扩展模式：通过继承避免重复，仅补充模块特化 | L1 |  |
| [多子项目生态→OKF知识束归并生成模式](./multi-repo-ecosystem-okf-bundle-generation.md) | 多子项目生态→OKF知识束归并生成模式 | L1 |  |
| [导航枢纽文件名契约模式：全局清单 vs 局部清单](./navigation-hub-filename-contract.md) | [引言内容] | L2 |  |
| [安全不打扰UX模式](./non-intrusive-security-ux.md) | 安全不打扰UX模式 | L1 | `security` `ux` `ai-agent` |
| [「一人一项目」交付单元（One-Owner Project Delivery Unit）](./one-owner-project-delivery-unit.md) | 把交付单元从「按工种分段转述」改成「懂业务规则的一个人对一个项目负责」，用对话+预览、截图参考、预览内自测三件替代物补原岗位保真度，独立测试保留为上线闸；案例：某定制软件服务商 ERP 交付（厂商自述·粗估，1 次方法抽取，待第二案例升 L1.5） | L1-draft | `交付分工` `一人一项目` `人机协作` |
| [输出行为规范（Output Behavior Specification）](./output-behavior-specification.md) | 输出行为规范（Output Behavior Specification） | L2 |  |
| [输出格式-协作能力映射（Output Format – Collaboration Capability Mapping）](./output-format-collaboration-capability.md) | 输出格式-协作能力映射（Output Format – Collaboration Capability Mapping） | L2-validated |  |
| [内容绑定提示词（固定正文 × 内容文档）](./pattern-content-binding-prompt-template.md) | 固定提示词锁规格/分镜/视觉/声音/交付验收，可变内容提成字段占位符 + 同名内容文档 + 5 条绑定规则，换产品只换文档；含 8 条反模式与 6 条 V 意见；案例：Meoo 官方 Vibe 视频指南站（64 事实/5 洞察，1 次方法抽取，待第二产品复用升 L1.5） | L1-draft | `内容绑定` `提示词模板` `字段绑定规则` |
| [决策前三查检查清单（Pre-Decision Three Checks）](./pre-decision-three-checks.md) | 决策前三查检查清单（Pre-Decision Three Checks） | L2 | `决策检查` `第一性原理` `防错机制` |
| [上下文渐进式披露（Progressive Context Disclosure）](./progressive-context-disclosure.md) | 上下文渐进式披露（Progressive Context Disclosure） | L2 |  |
| [渐进式优化模式](./progressive-optimization-pattern.md) | 渐进式优化模式 | L2-validated | `LLM` `Token` `Optimization` |
| [渐进式模板化（Progressive Templating）](./progressive-templating.md) | 渐进式模板化（Progressive Templating） | L1 |  |
| [提示词到产品七步法](./prompt-to-product-seven-steps.md) | 提示词到产品七步法 | L1 | `Skill开发` `提示词工程` `产品化` |
| [PS5防御性Prompt模板模式（PS5-Defensive-Prompt）](./ps5-defensive-prompt.md) | 你是Windows PowerShell 5.1兼容性专家。为用户生成代码时，必须严格遵守以下约束： | L1 | `powershell` `powershell-5.1` `defensive-prompt` |
| [公版经典原文→OKF知识包生成工作流](./public-domain-classics-okf-bundle-workflow.md) | 公版经典原文→OKF知识包生成工作流 | L1 |  |
| [质量-成本动态平衡模式](./quality-cost-dynamic-balance.md) | 质量-成本动态平衡模式 | L2-validated | `LLM` `Token` `Quality` |
| [references/ 渐进式披露：通过引用已有知识文档避免内容重复](./references-progressive-disclosure.md) | references/ 渐进式披露：通过引用已有知识文档避免内容重复 | L1 |  |
| [截图成本裁剪法](./screenshot-step-cost-trimming.md) | 截图成本裁剪法 | L1-draft | `截图成本` `步数预算` `任务分段` |
| [七概念驱动的技术Wiki创作方法论](./seven-concepts-wiki-creation-methodology.md) | 七概念驱动的技术Wiki创作方法论 | L1 |  |
| [单产出拆分法](./single-output-work-slicing.md) | 单产出拆分法 | L1-draft | `多Agent编排` `任务切分` `交接单` |
| [Skill 发现协议增强 SOP](./skill-discovery-protocol.md) | Skill 发现协议增强 SOP | L1 |  |
| [Skill 五要素模型（Skill Five Elements Model）](./skill-five-elements-model.md) | Skill 五要素模型（Skill Five Elements Model） | L1 |  |
| [技能意图路由（Skill Intent Routing）](./skill-intent-routing.md) | 技能意图路由（Skill Intent Routing） | L2 |  |
| [技能知识操作分离（Skill Knowledge-Operation Separation）](./skill-knowledge-operation-separation.md) | 技能知识操作分离（Skill Knowledge-Operation Separation） | L2 |  |
| [Skill渐进式披露封装模式（SKILL.md Metadata + Python Executor）](./skill-progressive-disclosure-encapsulation.md) | Skill渐进式披露封装模式（SKILL.md Metadata + Python Executor） | L1 |  |
| [Skill标准化操作流程模式（Four Principles for Workflow Skill Design）](./skill-standardized-workflow-pattern.md) | Skill标准化操作流程模式（Four Principles for Workflow Skill Design） | L1 |  |
| [AI Skill 三层价值模型](./skill-three-layer-value-model.md) | AI Skill 三层价值模型 | L2 |  |
| [苏格拉底提问纠错模式（Socratic Questioning Correction）](./socratic-questioning-correction.md) | 苏格拉底提问纠错模式（Socratic Questioning Correction） | L1 | `苏格拉底提问` `纠错方式` `协作模式` |
| [源码锚点二次校验协议：研究-编写阶段的质量传递契约](./source-anchor-verification-protocol.md) | 源码锚点二次校验协议：研究-编写阶段的质量传递契约 | L1 |  |
| [源码→OKF 对抗性更新工作流](./source-code-to-okf-adversarial-update.md) | 源码→OKF 对抗性更新工作流 | L1 |  |
| [源码阅读→OKF Wiki生成工作流](./source-code-to-okf-wiki-workflow.md) | 源码阅读→OKF Wiki生成工作流 | L1 |  |
| [信源稳定性门（Source Stability Gate）](./source-stability-gate.md) | 信源稳定性门（Source Stability Gate） | L2 | `信源稳定性` `路径断裂` `质量门` |
| [规范主权桥接模式](./sovereign-spec-bridge.md) | 规范主权桥接模式 | L2 |  |
| [Spec 驱动 + 知识库驱动的文档批量产出模式](./spec-driven-batch-doc-generation.md) | Spec 驱动 + 知识库驱动的文档批量产出模式 | L1-draft |  |
| [Spec 驱动子代理执行模式](./spec-driven-subagent-execution.md) | Spec 驱动子代理执行模式 | L2-validated |  |
| [Spec Mode文档创建工作流：前置规划→原子执行→门禁验证](./spec-mode-doc-creation-workflow.md) | Spec Mode文档创建工作流：前置规划→原子执行→门禁验证 | L2 |  |
| [Spec 模式第七阶段独立验证机制](./spec-stage7-independent-validation.md) | Spec 模式第七阶段独立验证机制 | L1 | `spec-mode` `independent-validation` `checklist` |
| [风格-创意分离控制（Style-Creativity Separation Control）](./style-creativity-separation-control.md) | 风格-创意分离控制（Style-Creativity Separation Control） | L2 |  |
| [子代理原子任务描述模板：六要素精确委托法](./subagent-atomic-task-template.md) | [...按照要素3的结构化大纲写正文内容...] | L2 |  |
| [子代理"三不准"执行规范（Subagent Git Three Prohibitions）](./subagent-git-three-prohibitions.md) | 子代理"三不准"执行规范（Subagent Git Three Prohibitions） | L1 |  |
| [查多了什么](./surplus-content-acceptance-gate.md) | 查多了什么 | L1-draft | `生成型产物` `验收门` `负向约束` |
| [症状-处方 QA 系统（Symptom-Prescription QA）](./symptom-prescription-qa.md) | 症状-处方 QA 系统（Symptom-Prescription QA） | L2 |  |
| [任务类型预检防偏差](./task-type-precheck-bias-defense.md) | 任务类型预检防偏差 | L2 |  |
| [团队共享 AI 同事模式（Team Shared AI Colleague）](./team-shared-ai-colleague.md) | 团队共享 AI 同事模式（Team Shared AI Colleague） | L2-validated |  |
| [模板质量方差控制模式（Template Variance Control）](./template-variance-control.md) | 模板质量方差控制模式（Template Variance Control） | L1 |  |
| [工具采纳漏斗（Tool Adoption Funnel）](./tool-adoption-funnel.md) | 工具采纳漏斗（Tool Adoption Funnel） | - |  |
| [双轮信源·漂移检出法（源码轮 + 官方手册轮）](./two-round-source-strategy.md) | 双轮信源·漂移检出法（源码轮 + 官方手册轮） | L2 | `two-round-sources` `drift-detection` `code-is-authority` |
| [篇幅控制两阶段模式：先大纲后展开](./two-stage-outline-then-expand.md) | 篇幅控制两阶段模式：先大纲后展开 | L1 |  |
| [用户主权默认模式](./user-sovereignty-default.md) | 用户主权默认模式 | L1 | `security` `ai-agent` `trust` |
| [视觉操作闭环模式（Screenshot-Locate-Operate-Verify Loop）](./visual-operation-closed-loop.md) | 视觉操作闭环模式（Screenshot-Locate-Operate-Verify Loop） | L1 |  |
| [视觉通用操作模式（Visual-based Universal Operation）](./visual-universal-operation.md) | 视觉通用操作模式（Visual-based Universal Operation） | L2 |  |
| [弱约束几何兜底](./weak-constraint-geometric-fallback.md) | 弱约束几何兜底 | L1-draft | `generation` `constraint` `post-processing` |


<!-- README_INDEX_END -->

## 🔗 相关资源

- [🏠 返回上级：方法论模式](../README.md)
- [📚 文档首页](../../../../index.md)

---

<!-- generated by generate-readme.py on 2026-12-11 -->
