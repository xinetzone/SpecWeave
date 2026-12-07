---
id: "context-routing"
title: "上下文路由表"
source: "AGENTS.md#上下文路由表"
x-toml-ref: "../.meta/toml/.agents/context-routing.toml"
---
# 上下文路由表

本文件是智能体启动协议步骤 2 的核心依据，定义任务类型与必读规范入口的映射关系。所有智能体在执行任务前必须查阅本表，确定需要加载的规范文件。

## 🧭 vendor 方法论资产（任务类型预检·必查）

> 以下资产位于 vendor 子模块中，是对应任务类型最权威的方法论来源。**无论当前工作目录是否在 vendor/ 内，只要任务类型命中就必须读取。** 这防范了"就近直觉"偏差——只看工作目录附近文件而忽略 vendor 中更成熟的方法论资产。

| 任务类型 | 必读入口 | 为什么必须读 |
|---|---|---|
| Skill 创建/优化/调试 | [projects/xuanspace/libs/tao/apps/chaos/.agents/skills/skill-creator/SKILL.md](../projects/xuanspace/libs/tao/apps/chaos/.agents/skills/skill-creator/SKILL.md) + [rules/skill-development.md](standards/rules/skill-development.md)（SpecWeave补充规范） | Skill 开发方法论权威来源：description触发词优化、渐进式披露、长度控制、Why解释原则；补充规范增加三层路由合规、五要素模型、双方案模式、资产盘点、验证清单等SpecWeave特有要求 |
| Skill 目录结构与规范 | [projects/xuanspace/libs/tao/apps/chaos/.agents/rules/skills.md](../projects/xuanspace/libs/tao/apps/chaos/.agents/rules/skills.md) | Skill 的SKILL.md格式、目录组织、验证机制等规范定义 |
| 跨项目子模块协同 | [VENDOR-INTEGRATION.md](VENDOR-INTEGRATION.md)（边界划分/版本控制/更新同步/测试隔离/模式萃取）+ [vendor/AGENTS.md](../vendor/AGENTS.md) | 三层路由体系与 vendor 子模块协作规范 |

## 📋 常规任务路由

| 任务类型 | 必读入口 |
|---|---|
| 内容敏感度预检（公开/私域判定与工作流分流） | [rules/content-sensitivity-precheck.md](standards/rules/content-sensitivity-precheck.md)（判定信号清单、决策树、私域工作流规范） |
| Skill 创建/优化/调试（SpecWeave 主权区补充规范） | [rules/skill-development.md](standards/rules/skill-development.md)（五要素模型、双方案模式、资产盘点、验证清单） |
| 能力注册与发现中心（渐进式披露三层架构规范与模板） | [capabilities/](contract/capabilities/README.md)（L0 ONBOARDING <100行 / L1 SKILL+REGISTRY <500行 / L2 深度文档不限） |
| 角色定义、职责分工 | [roles/](standards/roles/README.md) |
| 角色协作场景、触发条件 | [roles/collaboration-scenarios.md](standards/roles/collaboration-scenarios.md) |
| 自我演进模块定义 | [modules/](standards/modules/README.md) |
| 系统提示词、few-shot | [prompts/](standards/prompts/README.md) |
| 工具调用规范 | [tools/](standards/tools/README.md) |
| 协作协议、通信机制 | [protocols/](standards/protocols/README.md) |
| 工作区发现与零安装自举（五步发现流程、AGENTS.md最小可行子集） | [protocols/workspace-discovery.md](standards/protocols/workspace-discovery.md) |
| 一句话提示词自举（8条安全规则、环境自适应路径、边界情况处理） | [protocols/prompt-bootstrap.md](standards/protocols/prompt-bootstrap.md) |
| 开发操练场（`.chaos` 三方库试用/一次性脚本/临时环境/实验产物） | [protocols/chaos-sandbox.md](standards/protocols/chaos-sandbox.md)（定位与存在理由、四条硬约束（零入库/单向依赖/不作信源/不接子模块）、四桶结构、升级出口与迁移检查单、清理节奏） |
| 临时依赖与中间产物治理（`.temp` 存放位置、`vendor` 元数据、禁止提交项） | [protocols/dependency-management.md](standards/protocols/dependency-management.md)（存放位置、vendor 标准结构、元数据规范、清理机制、验证脚本） |
| 标准工作流 | [workflows/](standards/workflows/README.md) |
| 任务与交接模板 | [templates/](standards/templates/README.md) |
| 团队管理、权限系统、角色创建 | [teams/](standards/teams/README.md) |
| flexloop 子模块治理团队（版本管理/边界合规/沙箱安全/模式萃取） | [teams/flexloop-team.md](standards/teams/flexloop-team.md) |
| flexloop 团队工作流操作手册（详细步骤/验证清单/应急处理） | [teams/flexloop-team-operations.md](standards/teams/flexloop-team-operations.md) |
| Trae 边界情况处理（IDE集成/论坛操作/工具链/Work） | [teams/trae-edge-case-handler.md](standards/teams/trae-edge-case-handler.md) |
| Mermaid图表专项团队（模板/检查/协作/质量扫描） | [teams/mermaid-team.md](standards/teams/mermaid-team.md) |
| 团队协作执行、环境管理 | [worlds/](standards/worlds/README.md) |
| Git 忽略规则验证 | [scripts/git-repo/check-gitignore.py](scripts/git-repo/check-gitignore.py) |
| vendor 目录合规性验证 | [scripts/git-repo/check-vendor.py](scripts/git-repo/check-vendor.py)（`--deep` 执行 submodule 深度集成验证：初始化状态、工作树清洁度、元数据一致性、非法引用、测试隔离） |
| 链接有效性验证与自动修复 | [skills/link-check-cmd/](skills/link-check-cmd/SKILL.md) → [scripts/docs-metadata/check-links.py](scripts/docs-metadata/check-links.py)（`--fix` 自动修复相对路径层级错误、绝对路径转换；`--check-external` 检查外部 URL 可达性，结果缓存7天） |
| 文件路径迁移 | [scripts/docs-metadata/check-move.py](scripts/docs-metadata/check-move.py) |
| 角色权限验证 | [scripts/retro-methodology/check-role-permissions.py](scripts/retro-methodology/check-role-permissions.py) |
| 派生产物溯源 | [scripts/knowledge-search/check-source-traceability.py](scripts/knowledge-search/check-source-traceability.py) |
| 阶段守卫日志分析 | [scripts/retro-methodology/check-stage-guardrails.py](scripts/retro-methodology/check-stage-guardrails.py)（`--log-file <path>` 分析SG-LOG/PDR-LOG，检测拦截/跳转/缺失异常；`--demo` 演示） |
| 阶段守卫日志可视化仪表盘 | [scripts/retro-methodology/generate-sg-dashboard.py](scripts/retro-methodology/generate-sg-dashboard.py)（`--demo` 生成8会话示例仪表盘；默认扫描 `.agents/logs/` 聚合多会话日志输出HTML到 `.agents/reports/sg-dashboard.html`；`--json` 输出JSON数据） |
| 规格一致性验证 | [scripts/spec-planning/check-spec-consistency.py](scripts/spec-planning/check-spec-consistency.py) |
| Spec 全局看板与7主题分类体系 | [.trae/specs/README.md](../.trae/specs/README.md)（创建新 spec 前必读：归类决策树、主题边界定义、命名规范；**三件套为 spec.md + tasks.md + review.md，禁止使用 checklist.md**） |
| Spec 主题目录看板 | [.trae/specs/](../.trae/specs/README.md)（core-foundation/roles-governance/standards-tools/readme-branding/docs-restructure/retrospectives-insights/migration-archival 各主题 README.md） |
| Spec Mode 规范工作流（复杂变更端到端） | [skills/TRAE-spec-mode/SKILL.md](skills/TRAE-spec-mode/SKILL.md)（五阶段：Specify→Plan→Approve→Implement→Review；产物：spec.md + tasks.md + review.md；验收词汇：rule/rubric；此为 Spec Mode 唯一权威规范） |
| Spec 创建前预检（位置+格式） | [rules/spec-creation-precheck.md](standards/rules/spec-creation-precheck.md)（创建任何 spec 前必读：读主题 README 确认位置 → 读 SKILL.md + 参照已有 spec 确认格式，阻断位置错误与格式漂移） |
| 文档索引与看板生成（导航/看板/应用清单） | [skills/docgen-cmd/](skills/docgen-cmd/SKILL.md) → [scripts/docs-metadata/docgen.py](scripts/docs-metadata/docgen.py)（nav/dashboard/apps/all 子命令，标记区域幂等覆盖；旧脚本 generate-nav.py/generate-dashboard.py/generate-apps-index.py 均为向后兼容包装） |
| 原子化操作一键收尾 | [skills/atomization-finalize-cmd/](skills/atomization-finalize-cmd/SKILL.md) → [scripts/retro-methodology/finalize-atomization.py](scripts/retro-methodology/finalize-atomization.py)（原子化/文件移动后自动断链修复、导航更新、看板刷新，支持dry-run） |
| 文件引用反向索引 | [scripts/docs-metadata/build-ref-index.py](scripts/docs-metadata/build-ref-index.py)（构建 `{目标:[引用方]}` 索引，移动/删除文件前查询受影响范围） |
| 测试骨架生成 | [scripts/spec-planning/generate-tests.py](scripts/spec-planning/generate-tests.py) |
| 项目脚手架初始化 | [scripts/external-integration/agents.py](scripts/external-integration/agents.py) init |
| 共享工具库 | [scripts/lib/](scripts/lib/README.md) |
| CI 综合检查（8步流水线） | [skills/ci-check-cmd/](skills/ci-check-cmd/SKILL.md) → [scripts/git-repo/ci-check.ps1](scripts/git-repo/ci-check.ps1) / [scripts/git-repo/ci-check.sh](scripts/git-repo/ci-check.sh)（提交前必跑，跨平台双版本） |
| 跨文件重复代码检测 | [skills/check-duplication-cmd/](skills/check-duplication-cmd/SKILL.md) → [scripts/retro-methodology/check-duplication.py](scripts/retro-methodology/check-duplication.py)（N元语法指纹检测≥10行重复，新增脚本前必跑） |
| 原子化覆盖率预检 | [scripts/retro-methodology/check-atomization-coverage.py](scripts/retro-methodology/check-atomization-coverage.py) |
| 原子化内容一致性 | [scripts/retro-methodology/check-atomization-duplication.py](scripts/retro-methodology/check-atomization-duplication.py) |
| 复盘报告归类验证 | [scripts/retro-methodology/check-report-categorization.py](scripts/retro-methodology/check-report-categorization.py) |
| 概念查阅/知识检索（最高可信度源） | [projects/awesome-okf-xs/doc/bundles/index.md](../projects/awesome-okf-xs/doc/bundles/index.md)（OKF 知识包总索引；优先级高于 `docs/knowledge/`，概念冲突时以 bundles 为准；只读引用，不修改子项目文件） |
| 技术知识库查阅 | [docs/knowledge/README.md](../docs/knowledge/README.md) |
| 复盘体系与可复用模式 | [docs/retrospective/README.md](../docs/retrospective/index.md) |
| 可复用模式库（架构/代码/方法论） | [docs/retrospective/patterns/README.md](../docs/retrospective/patterns/index.md) |
| 资产清单与复用指南 | [docs/retrospective/assets/asset-inventory.md](../docs/retrospective/assets/asset-inventory.md) |
| 任务执行总结 | [docs/retrospective/reports/milestones/task-reports/README.md](../docs/retrospective/reports/milestones/task-reports/README.md) |
| 提示词工程模式 | [docs/retrospective/prompt-extraction.md](../docs/retrospective/patterns/methodology-patterns/prompt-extraction.md) |
| 提示词萃取系统 | [apps/dev-tools/prompt_extraction/](../apps/dev-tools/prompt_extraction/README.md) |
| 提示词萃取系统架构 | [systems/prompt-extraction.md](standards/systems/prompt-extraction.md) |
| 项目复用案例 | [cases/agentforge-adoption.md](standards/cases/agentforge-adoption.md) |
| 指令集（复盘/洞察/第一性原理/对抗审查/萃取/方法论编排/导出报告/原子化/原子提交/Mermaid图表管理） | [commands/](standards/commands/README.md) |
| 七概念方法论体系（方法论编排底层方法论R-I-E-C-A-F-V/质量标准/实战演练） | [docs/retrospective/patterns/methodology-patterns/governance-strategy/README.md](../docs/retrospective/patterns/methodology-patterns/governance-strategy/README.md) |
| 硬编码治理规则体系 | [rules/](standards/rules/README.md) |
| 硬编码识别与判断 | [rules/identification-standards.md](standards/rules/identification-standards.md) |
| 硬编码替代方案查找 | [rules/alternatives-guide.md](standards/rules/alternatives-guide.md) |
| 硬编码例外申请与审批 | [rules/allowable-scenarios.md](standards/rules/allowable-scenarios.md) |
| 硬编码检测与报告 | [rules/detection-and-reporting.md](standards/rules/detection-and-reporting.md) |
| 硬编码治理规则执行 | [rules/enforcement-guidelines.md](standards/rules/enforcement-guidelines.md) |
| AI编码行为准则（歧义澄清/简约设计/精确编辑/目标驱动） | [rules/ai-coding-guidelines.md](standards/rules/ai-coding-guidelines.md)（一分钟速查表+正反例+工作流整合） |
| AI智能体互联数据安全治理体系 | [rules/data-security/README.md](standards/rules/data-security/README.md)（分类分级/出境评估/脱敏加密/供应商管理/监控应急/角色职责） |
| 开发流程阶段守卫（阶段边界/拦截/审批/结构化日志SG-LOG） | [rules/stage-guardrails.md](standards/rules/stage-guardrails.md) |
| 前置文档强制读取协议（必读清单/确认机制/结构化日志PDR-LOG） | [protocols/pre-document-reading.md](standards/protocols/pre-document-reading.md) |
| 阶段守卫日志分析工具（SG-LOG/PDR-LOG离线检测拦截/跳转/缺失异常） | [scripts/retro-methodology/check-stage-guardrails.py](scripts/retro-methodology/check-stage-guardrails.py) |
| 阶段守卫运行时强制执行（状态管理/边界校验/拦截格式化/运行时门面） | [scripts/retro-methodology/check-stage-guardrail-runtime.py](scripts/retro-methodology/check-stage-guardrail-runtime.py) |
| 阶段守卫日志聚合可视化仪表盘 | [scripts/retro-methodology/generate-sg-dashboard.py](scripts/retro-methodology/generate-sg-dashboard.py) |
| 功能演进分类（新功能/扩展/重构三路径） | [workflows/feature-development.md](standards/workflows/feature-development.md) |
| 应用开发生命周期（.temp/ → apps/ 迁移） | [protocols/app-development-workflow.md](standards/protocols/app-development-workflow.md) |
| apps 区域入口路由（主仓库内置应用路由） | [apps/AGENTS.md](../apps/AGENTS.md)（应用路由表、可用资产索引、跨应用调用规范、边界声明） |
| projects 区域入口路由（第一方子项目路由） | [projects/AGENTS.md](../projects/AGENTS.md)（子项目路由表、可用资产索引、跨子项目调用规范、边界声明） |
| vendor 区域入口路由（三层路由中间层） | [vendor/AGENTS.md](../vendor/AGENTS.md)（子模块路由表、可用资产索引、跨边界调用规范、边界声明） |
| 外部子模块协同集成方案（git submodule） | [VENDOR-INTEGRATION.md](VENDOR-INTEGRATION.md)（边界划分、版本控制、更新同步、测试隔离、模式萃取） |
| 阶段守卫运行时使用指南（8阶段权限矩阵/CLI工具/SG-LOG示例） | [rules/stage-guardrails-guide.md](standards/rules/stage-guardrails-guide.md) |
| 三层路由协议（完整版：apps/projects/vendor全覆盖） | [protocols/four-region-routing-architecture.md](standards/protocols/four-region-routing-architecture.md)（四区域路由架构规范：架构定义、路由流程、对称结构、对比表、新增区域SOP）；vendor专用见 [protocols/three-layer-routing.md](standards/protocols/three-layer-routing.md)（vendor→flexloop嵌套路由与异常分支） |
| CMD-LOG命令集执行日志规范（5大命令集结构化日志/事件枚举/解析正则） | [rules/cmd-log-specification.md](standards/rules/cmd-log-specification.md) |
| 能力边界声明 | [capability-boundaries.md](capability-boundaries.md) |
| 完整开发规范 | [docs/development-standards.md](../docs/tech/references/development-standards.md) |
| 根目录卫生检查（新增根层条目 / 未登记的入库条目 / 未忽略的未跟踪条目 / 空目录） | [scripts/git-repo/check-root-hygiene.py](scripts/git-repo/check-root-hygiene.py)（只读检查，默认严格、`--warn-only` 只告警；准入规则见根 [AGENTS.md](../AGENTS.md)「根目录准入规则」） |
| DeepSeek Harness 宿主入口桥（启动协议注入/任务路由/校验命令） | [specweave-bridges/dsh/README.md](../specweave-bridges/dsh/README.md)（dsh Host 侧 Cordis 插件：工作区内按用户消息层注入启动协议 brief，提供 `specweave_route`/`specweave_status`/`specweave_check`/`specweave_protocol` 工具与 `/specweave` 命令；接入指南见 [ACCESS.md](../specweave-bridges/dsh/ACCESS.md)，安装走 `plugin_manager install_bundle`；宿主桥统一归位于 [specweave-bridges/](../specweave-bridges/README.md)） |

## 🆕 新增顶层区域标准操作流程（SOP）

当需要在项目根目录新增第五个顶层区域（除 .agents/apps/projects/vendor 之外）时，必须严格按照以下对称检查表执行，确保架构一致性。

### 对称检查表（新增区域必过）

| 检查项 | 必需/建议 | 说明 |
|--------|----------|------|
| ▢ 该区域是否有自己的 AGENTS.md 入口文件？ | 必需 | 即使区域再简单，也要有最小入口（参考对称目录结构模式） |
| ▢ AGENTS.md 是否包含「区域性质」章节？ | 必需 | 明确管理方式、是否可修改、与其他区域的本质区别 |
| ▢ AGENTS.md 是否包含「子模块路由表」？ | 必需 | 即使当前没有子模块，也要有表格占位 |
| ▢ AGENTS.md 是否包含「边界声明」？ | 必需 | 明确默认行为、权限约束、跨区域交互规则 |
| ▢ 该区域是否有 .agents/README.md 元数据容器？ | 必需 | 即使内容极简，也要占位说明归属关系 |
| ▢ 根 AGENTS.md 顶层对比表是否已添加该区域行？ | 必需 | 在四大区域对比表中添加一行，保持对称 |
| ▢ 根 AGENTS.md 启动协议步骤 2.1 是否已添加判断分支？ | 必需 | 在固定判断顺序中加入该区域 |
| ▢ 本路由表（context-routing.md）是否已注册该区域入口？ | 必需 | 在常规任务路由中添加该区域入口路由项 |
| ▢ 该区域 README.md 是否包含智能体入口引用？ | 建议 | 在顶部添加「AI 智能体入口」指向 AGENTS.md |
| ▢ 是否已从其他区域视角验证路由可达？ | 建议 | 从其他区域进入该区域时路径正确 |

### 参考模式文档

- [三层路由协议](../docs/retrospective/patterns/architecture-patterns/three-layer-routing-protocol.md) - 路由设计规范
- [对称目录结构设计](../docs/retrospective/patterns/methodology-patterns/governance-strategy/symmetric-directory-structure.md) - 最小结构模板
- [入口对比表模式](../docs/retrospective/patterns/methodology-patterns/document-architecture/entry-comparison-table.md) - 对比表设计原则

## 关联入口

- [AGENTS.md](../AGENTS.md) - 智能体全局契约入口（含启动协议）
- [global-core-rules.md](global-core-rules.md) - 全局核心规则
- [.agents/README.md](README.md) - .agents 规范容器总览
