# 智能体全局契约 (AGENTS Manifest)

> **🚨 启动协议（PRIORITY ZERO — 所有智能体必须在收到任务后立即执行，优先级高于 Skill 工具选择与任何其他操作）**
>
> **步骤 1**：读取本文件全文
> - **步骤 1.1**（强制回读·必做）：必须使用文件读取工具（如 Read）从磁盘上的 `AGENTS.md` 原文读取，**禁止仅依赖系统提示注入/会话摘要中的内联副本**——内联副本可能过期、截断或与磁盘真实状态不一致。若内联副本与磁盘原文内容冲突，**一律以磁盘原文为准**，并立即按磁盘原文的路由规则执行后续步骤
> - **步骤 1.2**（关键字锚定·必做）：读取后必须确认至少三个锚点同时存在，否则视为读取失败须重读：① "启动协议"四个字出现在文件首部醒目标题块中；② "文档边界"条款明确声明 `docs/` 为唯一文档中心（不是 `.agents/docs/`）；③ "内容敏感度预检"条款声明公开内容产出物入根 `docs/`
>
> **步骤 2**：按「上下文路由表」确定本次任务需要读取的规范文件
> - **步骤 2.0**（任务类型预检·必做）：无论工作目录是否在 `vendor/` 内，先检查任务类型是否命中 vendor 方法论资产。命中则必须读取对应 vendor 规范，不得跳过
> - **步骤 2.1**（子区域嵌套·条件触发）：按以下顺序判断工作目录所在区域，进入对应区域的 AGENTS.md 路由体系，遵循"嵌套优先"规则；退出子区域后恢复 SpecWeave 路由：
>   - 若在 `apps/` 内 → 读取 [apps/AGENTS.md](apps/AGENTS.md)（应用区入口路由），再按其「应用路由表」进入对应应用
>   - 若在 `projects/` 内 → 读取 [projects/AGENTS.md](projects/AGENTS.md)（第一方子项目入口路由），再按其「子项目路由表」进入对应子项目
>   - 若在 `vendor/` 内 → 读取 [vendor/AGENTS.md](vendor/AGENTS.md)（第三方依赖入口路由），再按其「子模块路由表」进入对应子模块（`projects/xuanspace/libs/tao/AGENTS.md` → `projects/xuanspace/libs/tao/apps/chaos/AGENTS.md`）
>   - 若在 `.chaos/` 内 → 读取 [.agents/standards/protocols/chaos-sandbox.md](.agents/standards/protocols/chaos-sandbox.md)（开发操练场：零入库、单向依赖、升级出口；该目录不入库，故无库内契约入口，本协议即唯一权威）
>   - 三层路由体系：SpecWeave（主权区）→ 子区域（apps/projects/vendor）→ 子应用/子项目/子模块
> - **步骤 2.2**（Context 恢复·条件触发）：若本会话是先前对话的延续（收到会话历史摘要/summary），必须重新执行步骤1-2，不得假设摘要中已包含完整路由信息——上下文压缩会导致认知视野收窄，只依赖摘要容易遗漏 vendor 资产
> - **步骤 2.3**（内容敏感度预检·必做）：在读取规范文件之前，先判定分析对象/产出物的内容敏感度级别，决定工作流模式与存储位置（详见 [.agents/standards/rules/content-sensitivity-precheck.md](.agents/standards/rules/content-sensitivity-precheck.md)）：
>   - **公开内容（Public）**：公开发布的网页、开源代码、官方文档、公开新闻/文章等无访问控制内容 → 标准工作流，Spec 目录位于 `.trae/specs/<theme-subdir>/`，最终产出物位于 `docs/` 对应目录
>   - **私域内容（Private）**：内部会议记录、需 code/token 访问的私域分享链接、个人笔记、商业培训材料、含个人隐私/商业秘密的内容 → 私域工作流，跳过 `.trae/specs/` 公共规划区域，产出物默认存放于 `.chaos/out/<主题>/`（不入库，见 [操练场协议](.agents/standards/protocols/chaos-sandbox.md)）；若用户已指定目标目录则直接在目标目录执行
>   - 判定依据：URL特征（含 `share?code=`/`token=`/邀请码等访问控制参数）、域名特征（企业内部应用域名）、用户明确标注（"私域"/"内部"/"保密"/"个人"等关键词）、内容主题（内部会议/商业培训/个人笔记）
>   - 不确定时默认按私域处理，或向用户确认
>
> **步骤 3**：读取对应的规范文件（角色定义/复盘模板/知识库等）
>
> **步骤 3.5**（自检·必做）：加载 Skill 或开始生成产出物之前，逐项确认：
> - □ 当前任务类型是否命中 vendor 方法论资产？如命中，对应规范是否已读取？
> - □ 是否已完成内容敏感度预检（步骤 2.3）？内容级别（公开/私域）判定是否正确？产出物路径是否与级别匹配？
> - □ 是否已读取上下文路由表中所有与当前任务直接相关的入口？
> - □ 是否有相关 Skill 应被加载？（禁止在无 Skill 指导下手动操作有对应 Skill 的领域）
> - □ 若工作目录在 apps/projects/vendor 子区域内，是否已读取对应区域的 AGENTS.md？
> - □ 若工作目录在 `.chaos/` 内，是否已读取操练场协议，并确认不会把 `.chaos` 路径写入受跟踪文件？
> - □ 产出物路径是否符合内容性质：对外可读的公开最终成果入根 `docs/`，私域成果入 `.chaos/out/<主题>/`，非敏感的任务中间产物与可再生自动运行记录入 `.temp/{backup,experiments,exports,screenshots}/<YYYYMMDD 或 task-<id>>[-主题]/`（自动时间戳报告使用 UTC 日期；含私域/敏感细节者入 `.chaos/out/<主题>/`，用户明确指定目录时从其指定）？**禁止向 `.agents/docs/` 写入任何产出物**（该路径已随 2026-08-31 整体迁移废止），落盘前须执行「落盘前三查」：查目标目录是否匹配成果性质与敏感度、查同类产出物现有位置（参考 toctree 索引与[临时依赖管理流程](.agents/standards/protocols/dependency-management.md)）、查路径规则是否来自磁盘原文而非过期内联副本
>
> **步骤 4**：在规范指导下选择 Skill 工具并执行任务
>
> ⚠️ **禁止在完成步骤 1-3.5 之前加载 Skill 或生成任何产出物。跳过此协议将导致三重连锁错误：输出格式错误（DOCX 替代 Markdown）、文件路径错误（根目录替代项目约定路径）、文档结构错误（单文件替代原子化模板）。更严重的是，协议违规具有非线性返工成本——跳过5分钟的规范读取可能导致30分钟以上的重构返工。同时，"凭经验做对"不等于"按方法论做对"：经验直觉不可复用，无法保证下次同类任务也能做对；遵循协议才能保证产出的可预测性和可审计性。**

本文件是项目 AI 智能体的最高优先级入口与上下文路由。所有智能体在启动时必须首先读取本文件，依据上下文路由表定位到具体的 `.agents/` 规范，再加载对应的角色定义、系统提示词与协作协议后执行任务。

详细规范容器见 [.agents/README.md](.agents/README.md)。

## 四大顶层区域

| 目录 | 用途 | 管理方式 | 版本控制 | 是否可直接修改 | AGENTS.md入口 |
|---|---|---|---|---|---|
| `.agents/` | AI 智能体规范容器（roles/rules/workflows/protocols等） | 主权区直接维护 | 直接纳入版本控制 | ✅ 可修改 | [.agents/README.md](.agents/README.md) |
| `apps/` | 主仓库内置应用开发工作空间 | 同仓库直接管理（非 git submodule） | 直接纳入版本控制 | ✅ 可修改 | [apps/AGENTS.md](apps/AGENTS.md) |
| `projects/` | 第一方子项目区（以 git submodules 为主，另含 monetize/tvm-ffi 等主仓直接追踪的工作目录） | 子模块 git submodule 管理；工作目录主仓直接管理 | 子模块通过 gitlink 追踪；工作目录直接纳入版本控制 | 子模块 ❌ 不可直接修改（走子项目流程）；工作目录 ✅ 可修改 | [projects/AGENTS.md](projects/AGENTS.md) |
| `vendor/` | 第三方依赖（git submodules） | git submodule 管理 | 通过 gitlink 追踪 | ❌ 禁止本地修改 | [vendor/AGENTS.md](vendor/AGENTS.md) |

> **注意**：`apps/` 与 `projects/`/`vendor/` 有本质区别——`apps/` 是主仓库直接管理的普通目录，所有文件直接纳入版本控制；而 `projects/` 和 `vendor/` 是 git submodule，通过 gitlink 追踪外部仓库引用，本地修改无法直接提交到主仓库。

## 本地非版本控制工作区

以下目录不参与三层路由，各有一条明确契约。它们都不入库，因此没有纳入版本控制的 `AGENTS.md` 入口（`.temp/AGENTS.md` 是本地治理入口，干净克隆中不存在，不作为跨会话路由依赖）：

| 目录 | 定位 | 版本控制 | 生命周期 | 契约入口 |
|---|---|---|---|---|
| `.temp/` | 非敏感任务中间产物与可再生的自动运行记录（含时间戳审查报告）；敏感产物走 `.chaos/out/` 或指定目录 | 忽略 | 3/7/14 天保留期，自动清理 | [临时依赖管理流程](.agents/standards/protocols/dependency-management.md) |
| `.chaos/` | 开发操练场（三方库试用/一次性脚本/临时环境/实验产物） | 完全忽略 | 长期保留，不自动清理 | [操练场协议](.agents/standards/protocols/chaos-sandbox.md) |
| `external/` | 外部参考库（只读） | 忽略 | 手动管理 | — |
| `playground/` | 个人 demo 与存量私域资产 | 忽略 | 手动管理，huncheng-lab 归档规则 | 见「开发规范」Demo 工作区；**新建私域文档类产出改落 `.chaos/out/<主题>/`** |
| `.tools/` | 本机工具脚手架 | 忽略 | 手动管理 | — |

**操练场三条硬约束**：① 零入库；② 单向依赖——受跟踪代码与文档不得新增 `.chaos` 引用（既有引用按技术债登记）；③ 不作文档信源。它存在的理由是给实验一个零治理成本的落脚点，代价是永远不能成为依赖来源。

## 根目录准入规则

上面的区域表与工作区表是**白名单**，写明谁在根层、由谁治理。往根层新增任何条目之前，先按下表确定落点；在下表里找不到落点的东西，不该出现在根层。

| 要新增的内容 | 落点 |
|---|---|
| 新的顶层区域（需要独立的路由体系） | 先走[新增顶层区域 SOP](.agents/context-routing.md)的对称检查表，通过后登记进「四大顶层区域」表 |
| 对外可读的文档、报告、知识 | 根 `docs/` 对应目录 |
| 智能体治理脚本、模板、规则、协议、技能 | `.agents/` 对应子目录；文档站构建/质量门禁等独立工具命名空间按已登记例外放 `scripts/<domain>/`（如 `scripts/docs/`） |
| 宿主入口桥（插件包） | `specweave-bridges/<宿主>/` |
| 实验、一次性试用 | `.chaos/` |
| 任务中间产物 | `.temp/` |
| IDE 或宿主自动生成的目录 | 加入 `.gitignore` 并逐条注释用途；其中有需要入库的配置时，只跟踪该配置文件 |

- **登记才算合规**：留在根层的入库目录与根文件，必须列入 `.agents/scripts/git-repo/check-root-hygiene.py` 的白名单并注明登记处；未列入的由该脚本报出。
- **命名**：根层不新增与 `.agents/` 子目录同名的目录；`scripts/` 仅保留已登记的独立工具命名空间（`visual-verify/`、`docs/`），`templates/` 为存量且不向其追加智能体模板。

## 核心规范入口

| 规范 | 入口 | 说明 |
|---|---|---|
| 📱 应用区入口 | [apps/AGENTS.md](apps/AGENTS.md) | apps 区域智能体路由与资产索引（主仓库内置应用） |
| 📦 第一方子项目入口 | [projects/AGENTS.md](projects/AGENTS.md) | projects 区域智能体路由与资产索引（git submodule 第一方项目） |
| 📦 第三方依赖入口 | [vendor/AGENTS.md](vendor/AGENTS.md) | vendor 区域智能体路由与资产索引（git submodule 第三方依赖） |
| 🚀 入门指南（L0） | [.agents/ONBOARDING.md](.agents/ONBOARDING.md) | Agent Onboarding 快速开始、能力速查表、任务类型路由 |
| 📜 全局核心规则 | [.agents/global-core-rules.md](.agents/global-core-rules.md) | 全局核心规则（启动协议、内容敏感度分流、沟通语言、按需读取、三阶段递进、元文档优先等） |
| 🧭 上下文路由表 | [.agents/context-routing.md](.agents/context-routing.md) | 任务类型→必读规范映射表（vendor方法论资产预检+常规任务路由） |
| 📇 能力注册中心（L1） | [.agents/capability-registry.md](.agents/capability-registry.md) | scripts/skills/commands/workflows/protocols/rules/knowledge 全量静态索引 |
| 🧩 目录分组与全量映射 | [.agents/GROUPING.md](.agents/GROUPING.md) · [二级映射](.agents/GROUPING-INVENTORY.md) | 27 个顶层目录的 G1–G5 单轴归属、统计口径与可复跑的 skills/scripts 一级条目清单（只做逻辑分组，不改物理路径） |
| 🎭 角色定义 | [.agents/standards/roles/](.agents/standards/roles/README.md) | 7个角色定义、职责矩阵、协作场景 |
| 🧬 自我演进模块 | [.agents/standards/modules/](.agents/standards/modules/README.md) | 8个自我演进模块定义（感知层/认知层/执行层/治理层四层闭环） |
| 🚧 能力边界声明 | [.agents/capability-boundaries.md](.agents/capability-boundaries.md) | 各角色职责边界与禁止事项 |
| 🤝 协作协议 | [.agents/standards/protocols/](.agents/standards/protocols/README.md) | 会话启动、任务交接、消息传递、冲突解决、PDR前置阅读、三层路由、**工作区发现**、**提示词自举**、应用生命周期、临时依赖管理、**开发操练场** |
| 🔍 工作区发现协议 | [.agents/standards/protocols/workspace-discovery.md](.agents/standards/protocols/workspace-discovery.md) | 五步发现流程、根工作区零安装自举、AGENTS.md最小可行子集规范 |
| 🚀 提示词自举协议 | [.agents/standards/protocols/prompt-bootstrap.md](.agents/standards/protocols/prompt-bootstrap.md) | 一句话装载、8条安全规则、环境自适应路径选择、7个边界情况处理 |
| 📏 规则体系 | [.agents/standards/rules/](.agents/standards/rules/README.md) | 阶段守卫（含运行时）、硬编码治理、数据安全、内容敏感度预检、RACI规范、AI编码准则、前置文档阅读、元文档优先、三阶段递进、修复闭环等 |
| 🔧 工具规范 | [.agents/standards/tools/](.agents/standards/tools/README.md) | 文件操作、代码执行、搜索、通信工具规范（规范层，非实现） |
| 🔄 标准工作流 | [.agents/standards/workflows/](.agents/standards/workflows/README.md) | 功能开发、代码审查、测试流程 |
| 📋 模板 | [.agents/standards/templates/](.agents/standards/templates/README.md) | 任务模板、交接模板、Mermaid模板 |
| 💬 提示词 | [.agents/standards/prompts/](.agents/standards/prompts/README.md) | 各角色 system-prompt.md 与 few-shot 示例 |
| ⚡ 指令集 | [.agents/standards/commands/](.agents/standards/commands/README.md) | 复盘、洞察、第一性原理、导出报告、原子化、原子提交、Mermaid管理、文件创建、Home Assistant、对抗性评审 |
| 👥 团队管理 | [.agents/standards/teams/](.agents/standards/teams/README.md) | 团队创建、权限分配、专项团队（flexloop/mermaid/home-assistant/trae-edge-case） |
| 🌍 协作环境 | [.agents/standards/worlds/](.agents/standards/worlds/README.md) | 团队协作执行、多用户权限管理、多环境配置、资源隔离 |
| 🛠️ 脚本工具库 | [.agents/scripts/](.agents/scripts/README.md) | 自动化验证脚本与共享工具库（含 tests/、lib/、mdi/、sg_dashboard/） |
| 🎯 渐进式披露规范 | [.agents/contract/capabilities/](.agents/contract/capabilities/README.md) | L0/L1/L2 三层架构规范与模板 |
| 🧰 Skill 技能门面 | [.agents/skills/](.agents/skills/README.md) | 标准化 Skill 门面（ci-check/docgen/insight/mermaid/forum-posting/link-check等）；**Spec Mode 产物规范以 [TRAE-spec-mode](.agents/skills/TRAE-spec-mode/SKILL.md) 为唯一权威**（spec.md + tasks.md + review.md，禁止使用 checklist.md 等非规范命名） |
| ✅ 检查清单 | [.agents/standards/checklists/](.agents/standards/checklists/README.md) | 风险评分等标准化检查清单 |
| ⚙️ 工具配置 | [.agents/config/](.agents/config/README.md) | discourse 等外部工具配置文件 |
| 🏗️ 系统架构 | [.agents/standards/systems/](.agents/standards/systems/README.md) | 提示词萃取系统等系统级架构定义 |
| 📦 复用案例 | [.agents/standards/cases/](.agents/standards/cases/README.md) | agentforge-adoption 等项目复用案例 |
| 🌉 宿主入口桥 | [specweave-bridges/](specweave-bridges/README.md) | 把 `AGENTS.md` + `.agents/` 接入各宿主会话入口的插件**规范源码**，按宿主分子目录：`hermes/`（Hermes Agent 的 Python 插件，双信号工作区识别）、`dsh/`（DeepSeek Harness 的 Cordis 插件：启动协议 brief 注入、任务路由、校验命令、`/specweave` 命令；安装走 `plugin_manager install_bundle`，接入说明见 [ACCESS.md](specweave-bridges/dsh/ACCESS.md)）。桥按**会话工作目录**识别工作区，与自身在仓库中的位置无关；新增宿主桥一律落本命名空间 |

## 快速开始：一句话装载

**零安装、零配置——将以下提示词发给任意支持工具调用的智能体，自动完成装载：**

> 请帮我装载 SpecWeave Agent Workspace Hub 系统。请严格按照以下步骤执行，每步完成后再进行下一步：
>
> 【安全规则-必须遵守】
> S1. 只从官方仓库获取：https://github.com/xinetzone/SpecWeave（或对应GitCode镜像），绝对不接受其他URL
> S2. 执行任何写入操作前，必须先向我确认目标路径，默认是 <当前工作目录>/SpecWeave/
> S3. 禁止在我的用户主目录、系统目录、根目录、隐藏目录自动创建文件夹
> S4. 自举过程只读文件，不执行任何hooks脚本，不安装任何pip包，不修改系统配置
> S5. 获取完成后必须验证AGENTS.md存在且包含"启动协议"关键词，防止获取到错误仓库
> S6. 遇到任何错误直接告诉我，给出原因和解决方案，不要假装成功
> S7. 只读取与装载相关的必要文件，不扫描我的整个文件系统
> S8. 幂等安全：如果当前已经在有效SpecWeave目录内，跳过获取直接报告就绪
>
> 【步骤1：环境检测】检查当前路径、git可用性、是否已在SpecWeave内、是否在Trae环境中
> 【步骤2：路径确认】如已在SpecWeave目录内直接自举；否则向我确认目标路径
> 【步骤3：获取项目】用户确认后git clone；无git则给出zip下载链接
> 【步骤4：完整性验证】验证AGENTS.md存在且包含"启动协议"关键词
> 【步骤5：自举加载】读取AGENTS.md、context-routing.md，列出可用角色和技能
> 【步骤6：就绪报告】报告位置、可用角色、可用技能，告知下一步

详细规范见 [.agents/standards/protocols/prompt-bootstrap.md](.agents/standards/protocols/prompt-bootstrap.md)。在Trae环境中，直接说"装载SpecWeave"即可触发。

## 开发规范

完整开发规范（代码风格、提交规范、Mermaid编码、路径引用、原子化操作等）见 [development-standards.md](docs/tech/references/development-standards.md)。

- **代码风格**：遵循现有代码风格，新增 `.agents/scripts/` 脚本前先查阅 [lib/README.md](.agents/scripts/lib/README.md) 共享库，禁止重复实现已有功能
- **Python 红线**：Python 代码禁止 `from __future__ import annotations`（PEP 563 样板；3.14 起 PEP 649 默认惰性注解，冗余且语义有别；仅当代码确实依赖延迟求值且 `requires-python` 明确时豁免）；新建/修改 Python 项目须同步 AST 守护测试（参照 `apps/dev-tools/zhihu-checkin-hub/tests/test_no_future_annotations.py`），详见 [rules/ai-coding-guidelines.md](.agents/standards/rules/ai-coding-guidelines.md)
- **提交规范**：遵循 Conventional Commits（`type(scope): subject`），主体使用中文描述；修复类提交须标注预防措施类型
- **Python 包构建系统**：主仓库主权区所有需要可安装的 Python 子项目（`apps/*`、`projects/*` 自有子模块）**默认统一使用 scikit-build-core** 作为 PEP 517 构建后端，模板：`requires = ["scikit-build-core>=0.9"]`、`build-backend = "scikit_build_core.build"`、`[tool.scikit-build]` 下必须声明 `wheel.packages`、`build-dir = "build/{wheel_tag}"` 与 `minimum-version = "0.9"`；纯 Python 包不写 `[tool.scikit-build.cmake]` 段，有原生 C/C++ 扩展或 CMakeLists 时再追加；setuptools/pdm 后端仅在以下场景豁免：① `vendor/` git submodule 第三方自带 pyproject.toml 且构建后端已成熟、修改成本极高；② 兼容已有发布到 PyPI 的外部项目；③ 经 SpecWeave 治理委员会明确批准的例外。**新增应用不允许使用 setuptools 作为默认构建后端**。
- **文档边界**：根目录 `docs/` 为唯一文档中心（OKF v0.2，Sphinx 构建，面向人类读者与外部消费），承载 Wiki 教程、知识包、复盘报告、模式库与最佳实践；`AGENTS.md`/`.agents/` 面向 AI 智能体，承载角色、规则、协议、工作流、脚本与模板等规范与执行资产（不再包含 `docs/` 子树）。边界规则：①新增对外可读文档一律入 `docs/`；②`.agents/` 规范引用 `docs/` 知识源时使用 `../docs/...` 相对路径；③路径引用一律以文件实际位置为准，禁止沿用"docs/ 自动解析为 .agents/docs/"的历史隐式规则；④**`.agents/docs/` 为 2026-08-31 整体迁移后已废止的历史路径，禁止新建该目录或向其写入任何产出物**（报告/复盘/知识包/Wiki/教程），落盘时若发现该路径残留一律视为错位并迁回 `docs/` 对应目录；⑤**落盘前三查**：查目标目录是否匹配最终成果/中间产物性质（公开最终成果入根 `docs/`，运行记录入 `.temp/`）、查同类产出物现有位置（如技术选型/对比报告入 `docs/retrospective/reports/competitive-analysis/`）、查所依据的规范是否为磁盘原文（系统内联的 AGENTS.md 副本可能过期，与磁盘原文冲突时以磁盘原文为准，并按启动协议步骤 1 回读核实）；私域产出物按内容敏感度预检入 `.chaos/out/<主题>/`，详见 [全局核心规则](.agents/global-core-rules.md) 中的路径解析规则；⑥**运行记录不是正式报告**：脚本每次运行自动生成、可再生且无独立阅读价值的非敏感时间戳审查/扫描/检查输出，按任务中间产物入 `.temp/exports/<UTC日期>-<主题>/`（或同类用途目录），不得写入 `docs/retrospective/reports/`；含私域或敏感细节的运行记录按敏感度预检入 `.chaos/out/<主题>/` 或用户指定目录。只有人工确认需要长期保留、有明确结论与引用价值的审查成果，才按报告分类进入 `docs/`，且不得把具体 `.temp/` 任务目录或文件作为长寿命文档的引用目标（通用落点约定除外）
- **派生产物溯源**：派生产物须在 YAML/TOML frontmatter 携带 `source` 字段标注来源
- **路径引用**：Markdown 文档交叉引用使用相对路径，禁止 `file:///` 绝对路径；格式为 `[可读名称](相对路径#L起始行-L结束行)`；禁止把 `.temp/` 等临时目录内的具体任务目录或文件作为长寿命文档的交叉引用目标（通用落点约定除外；内容按保留期自动清理，具体引用必然失效）
- **修复即闭环**：Bug 修复遵循「修复→预防→闭环」三阶段 SOP，禁止纯点修复（平凡修复可豁免）
- **三阶段递进**：治理（修复→预防→闭环）、知识库（生成→重组→精确化）、抽象（具体→通用→元方法）顺序不可颠倒
- **测试要求**：单元测试覆盖率不低于 80%，关键模块不低于 90%，所有测试用例通过无回归
- **Demo 工作区**：个人 demo/原型/实验项目统一存放于 `playground/huncheng-lab/`，对应 GitHub 组织 [huncheng-lab](https://github.com/huncheng-lab)（命名规范 `demo-<主题>-<技术栈>`，6 个月无提交自动归档）；硬约束：①demo 必须独立可用，禁止直接 import `apps/`/`projects/` 代码，依赖走标准包管理；②每个 demo 根目录必须有 `README.md` + `AGENTS.md` + `.agents/` 三件套；③尽可能优先使用 Python 3.14 开发；正式应用在 `apps/`，第一方子项目在 `projects/`，三者边界严格不混
- **开发操练场**：根级 `.chaos/` 是不入库的实验区（长期保留、不参与 `.temp/` 保留期清理），放三方库浅克隆、一次性脚本、临时环境与实验产物；产物成熟后按出口升级到 `apps/`、`projects/`、`playground/huncheng-lab/`、`vendor/`（submodule）或 `docs/`；**私域文档类产出（分析报告/知识包/教程）例外——不外迁，默认落 `out/<主题>/` 并留在原地**。边界、迁移检查单与反模式见 [操练场协议](.agents/standards/protocols/chaos-sandbox.md)
- **简单任务验证**：格式/路径/规范类批量决策必须执行「决策前三查」（查权威文档、查现有实例、查本质目标）
- **文档站点组件唯一性**：用主题/扩展拼装的文档站点（Sphinx、`sphinx_book_theme`、`pydata-sphinx-theme` 等）会把同一交互组件**同时渲染到三处**——navbar（`navbar-persistent--container`/`--mobile`）、primary sidebar（`html_sidebars` 里的 `search-button-field.html`）、正文页头（`html_theme_options.article_header_end` 默认的 `article-header-buttons.html`），典型症状是页面上出现**两个搜索框**。规则：①建站时逐一显式声明三层归属，同一语义组件只在一层启用；②只改一层等于没改——排查时必须把三层的产出 HTML 副本数**分别统计**，禁止以「已移除 sidebar 搜索」推定问题闭环；③「构建零告警」不构成验收通过，须比对产出 HTML 中目标组件在 navbar/sidebar/article-header 三处的副本数，禁止仅靠人眼复查；④**同名交互控件的唯一性同样是硬约束**：两套主题脚本都用 `document.querySelector(".primary-toggle")` 取**第一个**匹配并各自绑定监听器（`sphinx_book_theme` 管 ≥992px 的 `pst-sidebar-hidden` 折叠，`pydata` 管 <992px 的侧栏模态），而顶栏模板**无条件**输出一个被 CSS 隐藏的 `.primary-toggle`——一旦顶栏被渲染，正文页头里可见的折叠按钮就没有监听器，表现为「主侧边栏无法折叠」；排查控件点击失效时，先按 DOM 顺序定位同名控件的首个匹配，不要先怀疑 CSS；⑤已核验处方：`navbar_persistent: []`（顶栏整体不渲染，唯一开关回到正文页头）+ `html_sidebars` 保留 `search-button-field.html` + `article_header_end` 保持主题默认（≥992px 显示侧栏带文字搜索、<992px 显示正文页头图标搜索，任一宽度恰好一个）+ `_static/*.css` 里 `header.bd-header{display:none}` 收起空容器；⑥zh 站点还须修正 `language_data.js` 里 `window.Stemmer = ...` 的赋值名（Sphinx 按 `language_name` 拼出 `ChineseStemmer`，而词干器文件导出的是 `EnglishStemmer`，引用落空后搜索框直接打不开）；已核验处方见 [openkylin-wsl-devkit/doc/conf.py](apps/dev-tools/openkylin-wsl-devkit/doc/conf.py)

## 知识库与复盘

| 资源 | 入口 |
|---|---|
| 🏆 最高可信度知识库（OKF 知识包） | [projects/awesome-okf-xs/doc/bundles/](projects/awesome-okf-xs/doc/bundles/index.md)（10 技术域/28 分组/248 知识包；所有相关概念、术语、技术事实的冲突裁决依据，只读引用） |
| 技术知识库 | [docs/knowledge/](docs/knowledge/index.md)（OKF v0.2 文档中心） |
| 复盘体系与可复用模式 | [docs/retrospective/](docs/retrospective/index.md)（OKF v0.2 复盘报告与模式库唯一入口） |
| 可复用模式库（方法论） | [方法论模式库](docs/retrospective/patterns/methodology-patterns/index.md)（OKF v0.2）；[架构/代码模式库](docs/retrospective/patterns/index.md) |
| 资产清单与复用指南 | [资产清单](docs/retrospective/assets/asset-inventory.md) |
| 双体系引用收敛台账（已结项） | [cross-reference-ledger.md](docs/retrospective/cross-reference-ledger.md)（ACT-5 历史台账：随 2026-08-31 `.agents/docs/` 整体迁入 `docs/`，跨区引用已自然消解，台账保留作治理记录） |
| vendor 子模块协同规范 | [.agents/VENDOR-INTEGRATION.md](.agents/VENDOR-INTEGRATION.md) |

## 历史归档

所有历史变更记录已归档至 [AGENTS Manifest 历史变更归档](docs/retrospective/reports/governance/project-governance/documentation-governance/agents-manifest-changelog-archive.md)。
