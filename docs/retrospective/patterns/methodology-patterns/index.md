# 方法论模式库索引

> 本目录存放经过七概念方法论编排（R→I→E→V）萃取的可复用方法论模式。每个模式均通过G1-G4质量门与V对抗审查。

## 模式清单

| 模式ID | 模式名称 | 成熟度 | 验证次数 | 复用次数 | 触发场景 |
|--------|---------|--------|---------|---------|---------|
| ai-revenue-three-layer-decomposition | [AI 收入三层拆解法](research-knowledge/ai-revenue-three-layer-decomposition.md) | L1-draft | 1 | 0 | 评估 AI 市场或公司 AI 业务，需要判断规模口径、收入层级与可持续性时：拆口径三段（总支出/可争夺收入/可触达收入）→定价值链层级（算力/模型/应用）→查计费模式/集中度/持续性→缺项即降级为方向性判断。案例：AI 变现全景调研（F-001~F-100，51 条来源） |
| bp-dual-layer | [双层分析报告结构](concepts/dual-layer-analysis-report.md) | L2-validated | 3 | 15 | 需要对网页/文章/技术内容进行"既理解内容又提炼洞察"的双目标分析时 |
| bp-subagent-std | [子代理分析任务标准化指令](concepts/subagent-standardized-instruction.md) | L2-validated | 3 | 3 | 需要委派子代理执行复杂多步骤分析任务时 |
| bp-content-funnel | [内容漏斗分析模式](concepts/content-funnel-analysis.md) | L1-draft | 1 | 1 | 需要对技术文章/行业报告进行递进式深度分析时 |
| bp-integration-over-invention | [整合优于发明模式](concepts/integration-over-invention.md) | L1-draft | 1 | 1 | 存在多个互补开源工具但组合使用门槛高时 |
| bp-offline-first-architecture | [离线优先架构模式](concepts/offline-first-architecture.md) | L1-draft | 1 | 1 | 系统需要在离线状态下保证完整功能可用时 |
| bp-lowering-barriers-creates-markets | [降低门槛即创造市场模式](concepts/lowering-barriers-creates-markets.md) | L1-draft | 1 | 1 | 技术方案成熟但安装配置复杂度阻碍大规模采用时 |
| bp-knowledge-compilation | [知识编译模式](concepts/knowledge-compilation.md) | L1-draft | 2 | 1 | 高频深度使用的结构化知识源（技术书籍/手册/规范）需要比RAG更高的token效率时。[案例：七概念方法论编译](../../../../.agents/skills/seven-concepts-cmd/references/compiled-methodology.md)（10个源文件→365行~4800token自包含Skill） |
| bp-dual-engine-uncertainty-certainty | [不确定性探索+确定性校验双引擎架构](concepts/dual-engine-uncertainty-certainty.md) | L2-validated | 2 | 1 | 高风险AI应用场景（改错即故障）中，AI正确率不足但存在确定性程序校验通道时 |
| bp-evaluation-driven-self-evolution | [评测驱动的自进化闭环](concepts/evaluation-driven-self-evolution.md) | L2-validated | 2 | 1 | AI系统需要持续优化而非一次性交付，且输出可明确判定对错时 |
| bp-responsibility-transfer-governance | [责任转移治理模式](concepts/responsibility-transfer-governance.md) | L2-validated | 2 | 1 | 业务方因风险收益不对等缺乏治理动力，平台方能构建可靠自动化系统兜底时 |
| bp-error-blacklist-monotonic-evolution | [错误黑名单单调进化模式](concepts/error-blacklist-monotonic-evolution.md) | L2-validated | 2 | 1 | 系统需持续提升可靠性，且"重犯已知错误"是主要故障来源时 |
| bp-cross-framework-atomic-analysis | [跨框架原子化设计分析模式](concepts/cross-framework-atomic-analysis.md) | L1-draft | 1 | 0 | AI Agent 库需引入跨框架设计方法论（如原子化设计）并回写到具体 Agent 时 |
| bp-layered-chained-spec | [分层链式规格模式](concepts/layered-chained-spec.md) | L1.5 | 1 | 0 | AI编程/多代理协作中需将vibe coding转化为"按图施工"工程流程时。案例：GitHub Spec Kit六命令+SpecWeave三件套双案例萃取 |
| bp-plugin-bridge-standard-integration | [插件桥接规范集成法](governance-strategy/plugin-bridge-standard-integration.md) | L1-draft | 1 | 1 | 需要把一套工作区规范（AGENTS协议/路由/Skill）接入已运行的Agent平台，且目录感知地自动生效时。案例：Hermes接入SpecWeave规范 |
| bp-automation-idempotent-four-elements | [自动化幂等四要素](tools-automation/automation-idempotent-four-elements.md) | L1-draft | 1 | 1 | 编写部署/启用/验证类操作脚本（安装器/环境引导/CI初始化）需保证幂等可重跑时。案例：specweave-bridge install.py |
| bp-three-layer-repair-closure | [三层修复闭环](concepts/three-layer-repair-closure.md) | L1-draft | 1 | 1 | 反复复发型故障需根治而非治标时。案例：Windows截图工具10天3次复发双源头根因（治标→断源→兜底→沉淀） |
| bp-preflight-integrity-gate | [前置完整性门禁](preflight-integrity-gate.md) | L1-draft | 2 | 0 | 本地容错工具（编辑器/浏览器）掩盖的数据损坏（编码截断/非法字节/格式错误）需在 CI 依赖安装与构建之前主动曝光（shift-left）时。案例：awesome-okf-xs 12个UTF-8损坏文档于Sphinx构建阶段暴露 |
| bp-silent-failure-surface-audit | [静默失效面盘点](silent-failure-surface-audit.md) | L1-draft | 1 | 0 | 产出链路含多个串行转换阶段、质量门只校验上游输入数据时，需盘点转换阶段的静默失效面并补介质级检测。案例：程序化渲染视频的分镜层四道门全过，成片验收仍发现排版截断/体积异常/响度不达标 |
| bp-destructive-probe-gate | [破坏性探针双向验证门禁](destructive-probe-gate.md) | L1-draft | 2 | 0 | 为 CI 新增校验性 gate 脚本（格式/编码/lint/门禁）时，需双向验证"异常输入拦得住、正常输入放得行"，防止 gate 逻辑缺陷形同虚设。案例：check-utf8.py 截断中文字节探针双向闭环 |
| bp-batch-spec-anchor-gate | [批量锚点三闸](tools-automation/batch-spec-anchor-gate.md) | L1-draft | 1 | 0 | 批量产出同构单元（多集分镜／多页规格／多包文档／多平台变体）需让一致性锚点与自建校验器真有约束力时：三闸一停手——锚点口径闸（只锁跨单元必须逐字一致的项，单元内变量进结构字段，并做反向验证）→ 校验器覆盖闸（自建必须能复现上游每一条告警，否则判覆盖不足）→ 自动填充复核闸（默认值不是判断）→ 补丁停手闸（同一约束被补丁改超过 2 次即整文件重写）；数值配平用带下限约束的求解器且断言前置到写入之前。案例：帛书《老子》十二讲 EP01–EP06 批量分镜（26 镜 × 6 集，EP01 四种版式统一写「三栏并置」致 26 镜 0 漂移全绿；EP04 走 14 次构建调用 vs EP05 走 1 次） |
| bp-chain-self-evidencing | [链路自证](tools-automation/chain-self-evidencing.md) | L1-draft | 1 | 0 | 接手声称「已完成/已训练」的样例或交接项目时：三件套取证（权重/训练入口/评估产物）→缺口与分层定界→契约先行（meta/预处理/类别映射）→真产物闭环→证据入档；含 6 条反模式与 5 条检验标准。案例：qc-cascade-pytorch 补训练链（28 事实/5 洞察） |
| bp-doc-criteria-carrier | [判据载体分诊](tools-automation/doc-criteria-carrier.md) | L1-draft | 1 | 0 | 手册/README/SOP 里「必须看到 X 才做 Y」「不要在 Z 时做 W」这类祈使判据，需判定该留在文档还是搬进代码时：四问分诊（输入可观测→执行路径会撞见→违规产物被下游消费→错配代价可逆）→ 三种处置（搬进代码并标注已强制／改写为需人工确认／留文档补机器可查痕迹）。案例：短故事课程包 frames.py 抽帧前置门（手册已写「必须看到 -> OK 才抽帧」而脚本只判文件存在，缺陷存活跨越一次完整补采流程） |
| bp-history-based-doc-repair | [历史基线文档修复法](history-based-doc-repair.md) | L1-draft | 1 | 0 | Markdown/YAML 等文本文件出现编码损坏（UTF-8 截断/U+FFFD/非法字节）且损坏前存在完好 git 历史版本时。案例：awesome-okf-xs 12个损坏文档以历史提交基线无损重建 |
| pattern-failure-annotation-config | [故障注释固化](retrospective-knowledge/failure-annotation-config.md) | L2-validated | 2 | 0 | 构建/工具链配置因外部组件组合行为反复出错时，将故障因果链就地固化于防御性配置值旁的注释与钩子 docstring。案例：awesome-okf-xs/doc/conf.py 14提交9fix 全量固化（正例）+ 主仓库钩子复制未带修复形成活跃滞后缺口（反例） |
| bp-nav-co-registration | [生成-登记同步法](concepts/nav-co-registration.md) | L1.5 | 2 | 1 | 批量生成结构化内容（知识包/Wiki/报告）需通过导航层（toctree/索引表/注册表）被消费时。案例：docs全量审计2,245处导航债务+OKF v0.2转换双案例（同谱系，待跨项目正向验证升级L2）+ 私域工作区分类表/主题索引/成员清单三类登记面漂移（2026-11-11，同谱系复用，新增反模式AP-5兜底句） |
| bp-tech-article-to-wiki-batch | [技术文章Wiki化批量生成模式](concepts/tech-article-to-wiki-batch-generation.md) | L2-validated | 6 | 6 | 将长技术文章/教程（800行以上、多章节需独立引用）转化为原子化Wiki结构时：Spec约束下子代理批量生成原子文件、自动化工具链修复元数据/索引、链接检查为必经门禁（8步标准化流程；短篇<500行用单文件轻量变体）。案例：Harness Engineering Wiki 2小时10原子文件 |
| batch-docs-to-okf-bundle-conversion | [批量Markdown文档到OKF Bundle转换模式](concepts/batch-docs-to-okf-bundle-conversion.md) | stable | — | — | 大量散乱Markdown文档（20+）需批量转换为结构化OKF v0.2 Bundle时：R→I→E→V→C五阶段分批工作流，覆盖frontmatter统一补全、index导航建立、跨文档链接修复与正文保真验证 |
| bp-classical-commentary-dual-layer-bundle | [古典文本-现代阐释双层Bundle构建模式](concepts/classical-commentary-dual-layer-bundle.md) | L1-draft | 1 | 0 | 同一主题存在古典原文+现代阐释双层结构时，需构建两个独立OKF Bundle并通过F编号隔离避免交叉冲突。案例：《了凡四训》+《了凡生意经》双层Bundle |
| capability-precondition-pairing | [能力前提配对搬运](tools-automation/capability-precondition-pairing.md) | L1-draft | 1 | 0 | 搬运/复制某项能力资产（二进制/工具/服务）时，其运行前提（宿主侧启动器路径、环境变量、外部回调二进制）未随资产一并搬运，导致目标环境报裸错误而非可执行指引时。案例：jupyter-podman-rootless 镜像 toolbox 缺 `TOOLBOX_PATH` 与 `flatpak-spawn` 前提 |
| validation-probe-semantics-convergence | [验证探针语义收敛](tools-automation/validation-probe-semantics-convergence.md) | L1-draft | 1 | 0 | 构建/CI/健康检查中的验证探针因短路型 flag + 输出重定向 + `&&` 链而恒真，且声明（available/可用）超出自证范围（存在性/活性）时。案例：jupyter-podman-rootless 镜像工具箱探针假阳性（Containerfile:191/725，`toolbox --help >/dev/null 2>&1` 恒真） |
| pattern-summary-over-transcription | [摘要替代转录](summary-over-transcription.md) | L2-validated | 2 | 0 | 扫描版版权书籍（纯图像或图像+噪声OCR混合型）转教程/知识包时：route 决策前置、多模态通读、深度摘要+原创改写替代逐字转录。案例1《管道的故事》、案例2《魔力》（混合型PDF+练习册体裁） |
| pattern-compliance-contracting | [合规契约化](compliance-contracting.md) | L2-validated | 2 | 0 | 版权引用/数据脱敏等合规红线需经他人审查时：态度式约束翻译为可度量契约（数字/正则/清单+计数口径），三段式声明、按契约打勾；含"作者主张—客观事实"分层第二契约轴。案例1《管道的故事》、案例2《魔力》 |
| bp-doc-automation-pipeline | [文档自动化生成与验证流水线模式](concepts/doc-automation-pipeline.md)（简称：文档流水线模式） | L1-draft | 1 | 0 | 文档规模扩大后（经验阈值约 500 条目，非测量值），以统一元数据规范+自动化脚本（模板生成/链接验证/索引生成）+质量门禁构成生成-验证流水线，突破人工维护索引的规模瓶颈；含多生产者契约漂移等 5 条反模式。案例：SpecWeave 智能文档系统 1288 条目 |
| net-value-four-questions | [净时薪四问](governance-strategy/net-value-four-questions.md) | L1-draft | 1 | 0 | 在多个外部机会/平台之间做取舍（副业平台、外包供应商、SaaS 工具、开源依赖），且决策依据主要来自对方宣传口径或当期数据时：先用"净时薪—无补贴模型—替代成本—提现闭环—合规三查"五步做三缺口收敛（计量/时点/退出），再进入加权比较。案例：2026 中国副业平台全面调研（73 条事实） |
| content-sensitivity-routing | [公私域内容分离路由](governance-strategy/content-sensitivity-routing.md) | L1-draft | 1 | 0 | 任何同时承载公开与私域内容的工作区/文档中心长期演进时：任务启动即按内容敏感度分流（公开→docs/ 标准工作流，私域→playground/ 简化工作流），私域转公开走显式脱敏提取，落盘前三查防路径残留。案例：SpecWeave 全仓 100 天演进（2026-08-31 docs/ 唯一文档中心确立），规则落地于 .agents/rules/content-sensitivity-precheck.md |
| bp-weight-aligned-prep | [权重对位备赛法](product-growth/weight-aligned-preparation.md) | L1 | 1 | 0 | 评审标准（维度+权重）完全公开、以"材料包+演示"交付的竞赛/黑客松/政府专项申报/基金答辩：把评分表当公开契约，先判评分模型并清零准入门槛，再按边际得分率与权重对位组织证据物和工时，含评分表版本管理与临赛降级路径。案例：2026上海开源软件应用创新大赛（创新30/落地30/治理20/长期20，F-004~F-065） |
| minimal-sufficient-scaffold | [最小充分脚手架选型法](governance-strategy/minimal-sufficient-scaffold-selection.md) | L1-draft | 3（外部） | 0 | agent 框架/SDK/harness 选库与在用栈复查：功能清单趋同、star 失真、0.x 频变的高速迭代赛道，按"任务分级→最小执行环→同任务小赛（TTFA/LOC/治理缺口）→生命体征检查→最薄栈+治理三件套→锁版本→折旧复查"七步选型与维护。案例：AI Harness Python 包全景调研（mini-swe-agent 131 行/65% 对 SWE-agent 4161 行/67%、七框架实测、AutoGPT 退潮三外部案例；v1.1 增补部件折旧与 eval 对照），待本项目实战验证升 L2 |
| scenario-interval-selection | [场景区间选型法](governance-strategy/scenario-interval-selection.md) | L1-draft | 1 | 0 | 同治理体系内两个相邻根社区/基础软件分支（同源、特性表重叠、名称易混但按工作负载分工）选型：不按知名度与总量横评，按"工作负载形态→商业下游与合规→生命周期→生态技能存量→硬件适配"五问固定顺序归区，再以目标环境最小实测收口，生产承诺只给商业下游。案例：openEuler vs openKylin 后端/桌面双根社区（47 条双侧事实、8 条 V 意见），待第二个非同谱系场景验证升 L1 |
| reverse-order-doc-learning | [逆序文档学习法](research-knowledge/reverse-order-doc-learning.md) | L1-draft | 1 | 0 | 百篇级、多人贡献、时效不均的社区/Git 文档站学习：不按官方目录顺读，先以版本控制接口逆向建图（文件树量化分布、骨架扫描、提交记录定年），再按学习者问题域（选型→安装→使用→开发→贡献）重组路径，三方交叉验证、冲突显式标注。案例：openKylin 文档平台 237 篇逆向导读（44 事实/4 洞察、首页与新手入口最旧），待第二个非同谱系文档站验证升 L1.5 |
| docs-as-product | [文档即产品经营法](governance-strategy/docs-as-product.md) | L1-draft | 1 | 0 | 文档已成为对外交付面（用户按文档接入、集成方按文档判兼容、AI 检索按文档作答）且读者异质（终端用户/集成方/内部工程师/机器消费者）时：以"读者契约→最小公理集合→Diátaxis 四型原子分区→质量门内建 CI→预览发布节奏→M1–M5 指标回灌"六步把文档当产品持续经营。案例：QwenWork Canvas《文档即产品》主张页 V6 发布态（22 事实/4 洞察），待第二个非同谱系场景验证升 L1.5 |
| migration-triggered-convention-alignment | [迁移窗口的结构约定对齐法（迁入即治理）](governance-strategy/migration-triggered-convention-alignment.md) | L1 | 1 | 0 | 外部单体或新包迁入已存在公共约定的统一仓库（monorepo）、迁入动作一次性暴露被迁包隐性私有约定时：在同一迁移窗口内完成私有约定→公共约束对齐（构建后端与参数/语言版本/版本来源/目录文档形态），以未解释偏离数替代功能提交计数，并将可机械判定项纳入自动核验。案例：xuan-compose 迁入玄境 monorepo（2026-08-26 后 38 次增量；同期上游怪癖分级并入 behavior-characterization-freeze），待跨项目验证升 L2 |
| unified-contract-tool-orchestration-layer | [统一契约工具编排层](product-growth/unified-contract-tool-orchestration-layer.md) | L1-draft | 1 | 0 | 一个消费者需统一使用多个异构外部工具（AI agent/上层服务），且工具为用户自备不可改造时：不逐工具接入，而是在消费者与工具间插入统一契约适配层——每个工具经 Provider 适配器接入，把"工具结果+元数据+运行时观测"规整为契约化工具与证据，能力以契约为单一事实源、CLI/前端只是契约投影，本地优先有界证据。案例：REA rea-agents v6.4.0 统一 MCP 契约编排（66 条源码事实） |
| wsl-network-share-drvfs-mount | [WSL 网络共享 drvfs 挂载三段验证与幂等持久化法](tools-automation/wsl-network-share-drvfs-mount.md) | L1-draft | 1 | 0 | 在 WSL 中挂载 Windows 盘或 SMB 共享时：先在 Windows 侧只读探测既有认证会话（盘符映射/凭据）再以 drvfs 复用，按「挂载表→目录非空→业务用户写探针」三层证据验收，持久化走「备份→grep 幂等守卫→nofail fstab→terminate 冷启动实证」。案例：\\10.16.11.3\ai 经 S: 映射挂入 openKylin-3.0（2026-10-13） |
| community-metric-triple-check | [社区指标三查法（口径-时点-独立性）](governance-strategy/community-metric-triple-check.md) | L1-draft | 1 | 0 | 引用开源社区/厂商生态规模指标（用户数/开发者数/成员单位/SIG/部署量）撰写评估或尽调时：按「查口径→查时点→查独立性」三查强制核验，再以「冲突并陈不裁决、引用降级标口径」两道收口对齐结论强度与证据等级；含 6 条反模式与三问检验标准。案例：openKylin 全面评估（145 条事实、12 项冲突/12 项缺口），待非同谱系第二案例验证升 L1.5 |
| gap-two-round-verification | [缺口双轮核验法（公开信源轮+零变更功能轮）](research-knowledge/gap-two-round-verification.md) | L1-draft | 1 | 0 | 评估/尽调报告交付时仍挂「未获取/待验证」缺口清单，或完整复现用户路径成本过高（GB 级镜像/账号/GUI）时：第一轮公开信源轮（换环境复述+服务端配置/目录枚举/包元数据等供给侧观测点优先+负证据强制留痕），第二轮零变更功能轮（模拟安装/下载解包/strings 静态取证/免安装冒烟/总线只读探测），结论锚定 L0~L3 四档证据等级，三道收口（评分解耦/未验证留痕/前后对账）；含 7 条反模式与 6 条检验标准。案例：openKylin 评估 Q-1~Q-8 双轮核验（61 条 VF 事实），待非同谱系第二案例验证升 L1.5 |
| citation-evidence-reconciliation | [引文回证对账](ai-collaboration/citation-evidence-reconciliation.md) | L1-draft | 1 | 0 | 成稿含成批带出处直接引用且原始证据可第三方独立打开时：判定口径先脚本化冻结，机械枚举全部引号样式（含覆盖率交叉核验）后按漏斗分流回证（存在性/逐字性/跨度），核验与修复分波分代理，收口毛=净+排除复算闭环；含非引号事实抽样回证位与复查触发器。单案例萃取（扫描版权书转多代理Wiki生产线，证据留私域溯源），待非同谱系第二案例升L1.5 |
| cross-period-metric-scope-alignment | [跨期指标口径对齐先行](governance-strategy/cross-period-metric-scope-alignment.md) | L1 | 1 | 0 | 对同一对象做第二次及以后的度量对比，且两次观测之间存在结构治理动作（目录迁移/资产归并/分类重构）时 |
| two-round-source-strategy | [双轮信源·漂移检出法](ai-collaboration/two-round-source-strategy.md) | L2 | 2 | 1 | 为同时有源码与官方手册的系统产出可溯源教程，且手册的人读层可能过期时（XERJ 两轮检出 6 处漂移，其中 1 处为分析器清单实质错误） |
| hermetic-isolated-verification | [隔离验证法](ai-collaboration/hermetic-isolated-verification.md) | L2 | 2 | 2 | 验证大树里的局部变更，整树验证慢到会被跳过或被并行会话写入打断时（XERJ 束 31 文件 0 warning，替代 10 分钟以上且会被竞态打断的整树构建） |
| shared-index-count-coupling | [共享索引计数耦合与同批判决](governance-strategy/shared-index-count-coupling.md) | L2 | 3 | 3 | 共享索引的计数由目录树派生、且多会话并行写同一仓库时，新增条目必然要改共享索引多处（awesome-okf-xs 子模块三次提交） |
| governance-engine-dual-loop | [治理×引擎双件闭环](governance-strategy/governance-engine-dual-loop.md) | L1.5 | 3 | 1 | 规则密集型资产（约定文件/检测器/门禁/装载管道）需持续优化与自进化时：拆「守护件（合规路由+回归矩阵+误报防护）×引擎件（R→I→E→V 分析决策）」，引擎产出经守护验证后原子写回，双件各自演进。案例：agent-workspace-conventions×七概念组合、技能自动装载器、awesome-okf-xs UTF-8 治理 |
| symbol-vs-variable-decomposition | [符号之争与变量之争分离法](research-knowledge/symbol-vs-variable-decomposition.md) | L1-draft | 1 | 0 | 议题被渲染成「是否应当承认/允许某种形式」的二元道德之争、双方长期僵持无新证据进入时：先检验形式特征与目标结果间是否存在单调因果（横截面/纵向/实验三型证据，结论三态判定），若无则判定为符号之争并重述为「哪个变量通过什么机制影响结果」（控制权+退出权+救济可达性），再按功能清单分级为「不触及符号可先行项」与「须触及符号设前置条件项」；含 6 条反模式与 8 条边界前提。案例：一夫多妻议题分析（74 条事实/8 假设证伪/9 要素/6 公理），待非同谱系第二案例验证升 L1.5 |
| decomposable-recognition-ladder | [可分离承认阶梯法](research-knowledge/decomposable-recognition-ladder.md) | L1-draft | 1 | 0 | 「承认某形式」被当作全有全无的开关、且承认具有符号溢出性质（资格外溢至舆论/动员/文化）时：按符号触及度与保护强度双轴把承认拆成 L0–L4 阶梯，使零符号成本的功能保障先行落地、符号型承认置于可被经验证据满足的前置条件之后，并评估无为选项（一阶/二阶后果）；含 7 条反模式与 8 条边界前提。案例：一夫多妻议题分析（L0–L4 五级阶梯 + 无为三方案），待非同谱系第二案例验证升 L1.5 |
| release-eligibility-invariant-gate | [发布资格不变量与发布路径对账](governance-strategy/release-eligibility-invariant-gate.md) | L1 | 1 | 0 | 版本坐标四者（标签/变更记录/声明版本号/分发面实际发布）不闭合、或唯一高标准关卡不在发布触发路径上、且发布由人工事件触发时：先建坐标台账→判可达与谱系→写成可判定的发布资格不变量清单→挂到发布触发路径并消灭人工旁路→不可修复项显式登记→发布后回写再对账。案例：mystx 13 个 tag 分属 6 条谱系且 11 个非 HEAD 祖先、12 个无变更记录条目、最新 tag v0.3.8 未发布到任何分发面、三 workflow 无 pytest 且唯一会失败的 RTD 关卡不在发布路径上（F-008~F-012、F-049、F-054、F-058~F-061、F-071、F-072、F-089、F-092~F-094、F-097） |
| single-authority-declaration-alignment | [单一权威源与多载体声明面对齐](governance-strategy/single-authority-declaration-alignment.md) | L2 | 2 | 2 | 同一事实被 ≥2 个载体手工声明且未指定权威源时：先显式定源，其余载体降级为投影并由机器校验对齐，差异须登记理由而非强制全等，冗余本身不算缺陷。案例：mystx 双轨 dev 组 21 vs 11 分叉等（F-025~F-028、F-031、F-033、F-063、F-064、F-066、F-067）+ xuanspace 十月治理收口（跨项目，L2）+ 多形态交付包跨包定源（2026-11-11，同谱系复用，新增快照自曝落后检验项） |
| evidence-chain-engineering | [证据链工程化](governance-strategy/evidence-chain-engineering.md) | L1 | 1 | 0 | 合规性由过程而非结果证明时（须证明"全程使用某工具""过程真实""未搬运他人成果"）：把条款翻译成可观察的证据动作并嵌入工作流当场生产，版本化命名串成可审计轨迹；含 5 条反模式与 8 条检验标准。案例：工具受限型合规执行包（计划态单案例，49 条事实支撑；validation_count=1 仅表示完成一次方法抽取，不表示结果已验证），待非同谱系第二案例验证升 L1.5 |
| stop-loss-backward-scheduling | [止损前置倒排](governance-strategy/stop-loss-backward-scheduling.md) | L1 | 1 | 0 | 有硬截止日且含不可控外部依赖、结果不确定的任务（比赛/申报/投标/创业里程碑）：从截止日倒排到首日，标出唯一外部依赖节点并在其前留缓冲、演练与硬检查点，明确退出条件与"不参与"合法分支；含 5 条反模式与 9 条检验标准。案例：硬截止型合规执行包（计划态单案例，49 条事实支撑；validation_count=1 仅表示完成一次方法抽取，不表示止损已真实发生），待非同谱系第二案例验证升 L1.5 |
| incremental-single-file-ai-development | [增量单文件 AI 开发](ai-collaboration/incremental-single-file-ai-development.md) | L1 | 1 | 0 | 用 AI 对话式开发单文件交付物（单页应用/小工具/演示原型）且要求功能可验证、可回滚时：按功能区块切轮次、每轮只改一个区块、每轮输出完整文件即存档（体量触顶时降级为最小完整片段）、每轮内嵌验收标准并实际点测、末轮出测试结果表逐条修复；含 6 条反模式与 9 条检验标准。案例：对话式单文件增量开发（计划态单案例，49 条事实支撑；validation_count=1 仅表示完成一次方法抽取，不表示产物结果已获外部验证），待非同谱系第二案例验证升 L1.5 |
| three-object-ledger | [三对象分账法](governance-strategy/three-object-ledger.md) | L1 | 1 | 0 | 一次主题交付实含多个独立交付客体（工具/许可/发表状态等各自独立出错）、却易被当作同一产物应付多入口时：分对象登记 → 判同一性关系 → 逐平台映射路径；含 5 条反模式与检验标准。案例：知乎/WorkBuddy/头条三入口参赛与写作指南知识包（83 条事实族），待非同谱系第二案例验证升 L2 |
| evidence-timing-gate | [证据时序门](governance-strategy/evidence-timing-gate.md) | L1 | 1 | 0 | 存在发布/提交/上线/投稿等一旦发生便无法回撤的对外动作、且依赖外部审核与硬时间窗口时：三线并列倒排、按实际时刻算窗口、任一前提未知即暂停并保留退路；与 stop-loss-backward-scheduling 划界（时间闸 vs 次数预算）。案例：三入口参赛与写作指南知识包（83 条事实族），待非同谱系第二案例验证升 L1.5/L2 |
| verification-scope-bounding | [核验范围限定](governance-strategy/verification-scope-bounding.md) | L1 | 1 | 0 | 需要把检查结果写进结论/报告/对外声明时：结论必写四项（谁检查·查哪份·截至何时·仍不覆盖什么），把「证据有没有」推进到「这份证据能支持多大的话」；含 6 条反模式与检验标准。案例：三入口参赛与写作指南知识包（83 条事实族），待非同谱系第二案例验证升 L1.5 |
| surplus-content-acceptance-gate | [查多了什么](ai-collaboration/surplus-content-acceptance-gate.md) | L1-draft | 1 | 0 | 概率模型一次性产出位图/文档/代码/数据且提示词以正向描述为主时：冻结预期清单→生成前负向约束→双向验收（少了什么/多了什么）→留可校验记录。案例：AI 复古未来主义海报生成（2026-11-06） |
| base-first-minimal-customization | [底座先行最小定制法](governance-strategy/base-first-minimal-customization.md) | L1-draft | 1 | 0 | 目标能力与成熟底座高度重合、需要个性化但不能承担重写成本时：先跑通最小闭环冻结基线，再按「可声明资产→规则/技能→界面→核心操作层」逐层最小改动，每改一处真机验证并登记「改动点—证据—回滚」三元组。案例：手机 Agent 课程知识包 P1（F-018~F-020、F-039、F-091），待第二个不同底座验证升 L1.5 |
| explain-only-reconnaissance | [只讲不改勘察法](ai-collaboration/explain-only-reconnaissance.md) | L1-draft | 1 | 0 | 首次把 AI/新人引入既有代码库且测试保护不足时：先定三问（模块在哪/请求经过哪几步/改某类行为动哪里），提示词末尾写死「先只讲解、不修改任何文件」，用非开发者复述核对理解，最后以版本控制变更列表（含工作目录外）证明零改动。案例：手机 Agent 课程知识包 P2（F-038、F-041、F-074），待三个不同代码库验证升 L1.5 |
| four-element-task-brief | [四要素任务书法](ai-collaboration/four-element-task-brief.md) | L1-draft | 1 | 0 | 委托的任务有外部副作用（下单/支付/发送/删除/改配置）时：把「帮我做某事」改写成做什么、条件（数字或枚举）、停点（不可逆动作之前）、回报（3–5 项验收字段）四要素，再补一行越界红线，发出前四问自查。案例：手机 Agent 课程知识包 P3（F-052、F-054、F-055、F-067、F-072），待三类任务类型验证升 L1.5 |
| split-chain-triage | [分链排障法](tools-automation/split-chain-triage.md) | L1-draft | 1 | 0 | 多组件系统部分可用（有回复但不动/能执行但不理解/执行中途停）且现象不指向明确错误码时：用两条最小指令把故障二分为理解链与执行链，落到四条固定分支，每分支只查三项固定项、一次只改一项，修完双向复跑做交叉回归。案例：手机 Agent 课程知识包 P4（F-049、F-050、F-066、F-074），待两类异构系统验证升 L1.5 |
| four-question-skill-spec | [四问成技法](ai-collaboration/four-question-skill-spec.md) | L1-draft | 1 | 0 | 重复发生的流程要固化为可复用技能、而非每次复制长提示词时：写技能前先答四问（何时开始/怎么做/怎么检查/哪里要确认），补红线后用同一句触发语复测。案例：手机 Agent 课程知识包 P2（F-036、F-037、F-042、F-046），待三类任务验证升 L1.5 |
| evidence-first-repair | [证据先行修复法](tools-automation/evidence-first-repair.md) | L1-draft | 1 | 0 | 多步自动化任务失败且原因不明确、重跑会覆盖现场时：冻结现场→取运行 ID/日志/界面三类证据→先解释失败在第几步→写最小复现→单点最小修改→如实登记状态。案例：手机 Agent 课程知识包 P4（F-063、F-076、F-086），待两类系统验证升 L1.5 |
| single-output-work-slicing | [单产出拆分法](ai-collaboration/single-output-work-slicing.md) | L1-draft | 1 | 0 | 长流程需交给多个执行者且产出之间有依赖时：按「一段一个可验收产出」切段（单一产出/人工确认处切/触发时间不同分开/同产出合并），写六字段交接单，设人工关口，调度者按验收项自核、不过不传。案例：手机 Agent 课程知识包 P5（F-084~F-086、F-092~F-099），待真实多段任务验证升 L1.5 |
| dual-gate-irreversible-action | [双闸门不可逆动作防护](governance-strategy/dual-gate-irreversible-action.md) | L1-draft | 1 | 0 | 自动化系统会执行付款/发送/删除/安装/授权等不可逆动作时：规则层写确认、能力层写「不确认就执行不了」，并以「移除规则层后仍被拦住」的反证测试验收。案例：手机 Agent 课程知识包 P6（F-054、F-060、F-062、F-078、F-081），待反证测试与第二平台验证升 L1.5 |
| screenshot-step-cost-trimming | [截图成本裁剪法](ai-collaboration/screenshot-step-cost-trimming.md) | L1-draft | 1 | 0 | 以整屏截图为输入的多模态 GUI Agent 长任务需要降本时：按「一次搜索/筛选/详情页各一步」估算步数，切为侦察→选定→决策三段分别验收，条件数字化、停点前移，并登记步数与重试费用台账形成基线；裁剪不得以减少验收项为代价。案例：手机 Agent 课程知识包 P5（F-054、F-055、F-064、F-068，费用为讲师口径），待两类 GUI 环境同向数据升 L1.5 |
| cleanup-precondition-decoupling | [回收前置条件解耦法](governance-strategy/cleanup-precondition-decoupling.md) | L1-draft | 1 | 0 | 临时区/资源池的自动回收条件为「前置合规 ∧ 过期」串联判定、而门禁只按「过期」硬阻断时：前置不合规项成为既删不掉也豁免不了的夹缝滞留项，回收器静默空转、门禁被永久锁死；处方是解耦判据、门禁只对可处置项阻断、并为不合规项补合规化/隔离/豁免通道。案例：工作区 `.temp/`（5.74 GB / 191 项，185/186 命名不合规 → `--clean` 零删除 → 门禁 `>30 天` 阻断无关提交，28 条事实 / 4 条洞察 / 5 条 V 意见），待非同谱系第二案例（logrotate / 对象存储生命周期 / K8s GC）验证升 L1.5 |
| extreme-scale-pressure-test | [极值压力测试法](research-knowledge/extreme-scale-pressure-test.md) | L1-draft | 1 | 0 | 常识前提在正常尺度看似自洽、但风险收益对尺度敏感的决策：识别可变尺度变量→构造两极版本（极大/极小）→标记结论翻转点→回正常尺度分拣真约束→转写为防护条款与监控指标；合规红线与物理常量问题不适用。案例：《列子》四寓言结构萃取（F120/F123/F125/F128，单文本单传本链），待非同谱系第二案例验证升 L1.5 |
| three-tier-suspension-argument | [三层悬置论证法](research-knowledge/three-tier-suspension-argument.md) | L1-draft | 1 | 0 | 教学/评审/咨询中证据不足以支撑终解的议题：常识解→反常识解（失效条件）→限度声明（三态口径、证据不足单列）→标注三层有效域防截取→为悬置附补全条件与验证路径；执行层应急指令不适用。案例：《列子》两论证结构萃取（F121/F122/F124，单文本单传本链），待非同谱系第二案例验证升 L1.5 |
| bp-assertion-layer-verification | [断言层核查](assertion-layer-verification.md) | L1-draft | 1 | 0 | 产出物含「已核实/已验证」标记，或出现「无法判断/超出范围」边界陈述时：把陈述分为证据层与断言层 → 断言层标三态 → 「已核实」强制脚本复算、「无法判断」强制证据穷举 → 回写降级 → 断言层清单单独交独立复核。案例：私域图文教程知识包三轮实践（证据层 83 条判读零编造零错字，断言层 2 条被证伪） |
| bp-weak-constraint-geometric-fallback | [弱约束几何兜底](ai-collaboration/weak-constraint-geometric-fallback.md) | L1-draft | 2 | 0 | 生成模型只能保证弱约束、确定性后处理可测量并修正结果时：把不可靠的数量/位置/几何要求转为可观测特征，用裁切、重排、重绘或确定性排版兜底，并显式保留无法修复的边界。案例：AI 周报视频 W50/W50b 两期逐镜生成与合成 |
| bp-fix-scope-misalignment | [修正范围错位](tools-automation/fix-scope-misalignment.md) | L1-draft | 1 | 0 | 修正是改写式（重构/重写/生成新版替换旧版）、缺陷可能成类出现、修正版会被后续当可信基线引用时：缺陷归类并枚举同类实例 → 修正前后比对判据清单（新增判据与丢失判据两张表）→ 规模显著变化时反向查被删代码承担的职责 → 台账双向登记（本次修掉的与修正版仍有的）。案例：一次磁盘占用归因诊断中，修正版补全链接判据但继承同类层级累加缺陷，且比原版短约 59% |
| bp-measurement-window-eligibility | [测量窗口资格门](measurement-window-eligibility.md) | L1-draft | 1 | 0 | 在共享机器/笔记本/云实例上取性能数字，或同一配置两次结论符号相反、出现物理上不该成立的序关系时：采外部占用（<10%）→测跨轮离散（≤15% 才可发布）→查物理不变量→不通过只报「环境不合格」不出数。案例：工业质检级联压测受争用窗口偏高 3.62×/4.42×（F-011~F-018） |
| bp-derivative-count-copy-sync | [派生计数副本同步](derivative-count-copy-sync.md) | L1-draft | 1 | 0 | 同一个统计数字（用例数/条目数/文件数/章数）被抄进多处后实测更新、或上界区间声明随内容增长失效、或派生值依赖的斜率被重新实测时：枚举副本面四列（位置/声明值/权威来源/处置）→ 单点声明优先并把副本清单写进产物 → 按权威→派生→声明顺序改且方向改变处留痕 → 把该漂移类纳入巡检并声明适用域。案例：工业质检知识包 96 条事实与 153 项测试在 3 处手写副本间漂移（索引写 87 条、路由表写 147 项、README 写 11 个测试文件） |

| automated-stats-three-defense-lines | [自动化统计三防线模式：路径校验→环比告警→人工复盘](governance-strategy/automated-stats-three-defense-lines.md) | L1.5 | 2 | 0 | 自动化统计/监控脚本静默失败（退出码 0 但结果归零）时：路径存在性校验→环比异常告警→周度人工复盘三防线，并补「绿灯三态」判据（真过/空转/基线豁免）。案例：2026-07 docs→.agents/docs 迁移、2026-12 .agents→.agents/standards 分层迁移（F-08/F-12/F-16） |
| path-family-convergence | [同族路径收敛](tools-automation/path-family-convergence.md) | L1-draft | 1 | 0 | 目录迁移后同一父路径在清单/调用/归档/示例多处重复、按报错逐处修会在下一个常量再失败时：枚举同族→证伪目标并锁定继任→父路径收敛为局部变量→一次改完→回归断言与大输入性能取数收口。案例：docgen 统计路径族 + 规范语料缓存（24 事实/5 洞察） |
| publication-chain-stage-verification | [发布链四段核验](governance-strategy/publication-chain-stage-verification.md) | L1-draft | 1 | 0 | 文档站/包/镜像等对外发布由「本地→托管→构建平台→站点」四段组成、且存在多远端或仅有配置文件无项目时：逐段取证（HEAD / ls-remote / 构建 headSha / URL 200+新增内容）→定位断裂段→修后重跑整链→写发布台账。案例：GitCode 已推而 GitHub Pages 停在旧 headSha、RTD 返回 Project not found（F-20~F-22） |
| five-gate-launch-acceptance | [五闸上线](governance-strategy/five-gate-launch-acceptance.md) | L1-draft | 1 | 0 | 用生成型搭建平台产出的作品要交给真实使用者、且渠道含审核/备案/资质环节时：五闸（真机基线→对外能力→素材与内容→合规长尾→上线后复测）按「不可控程度与耗时」排序而非开发顺序，合规前置并行推进，修复以「发布后实测」结案。案例：零基础用 Meoo 做微信小程序（F-025/F-046/F-049–F-052/F-054/F-055/F-064/F-065/F-072），待第二个非同谱系案例验证升 L1.5 |
| pattern-one-owner-project-delivery-unit | [「一人一项目」交付单元](ai-collaboration/one-owner-project-delivery-unit.md) | L1-draft | 1 | 0 | 用 AI 搭建平台做定制交付、且瓶颈在「设计排期 + 岗位交接 + 跨人联调」而非编码时：量五段基线（设计/交接/开发/联调/测试）→把「懂业务规则」与「主导实现」合给同一人→补三个替代物（对话+预览、截图参考、预览内自测）→独立测试留作上线闸→单核心模块试点→同口径复盘；不把厂商自述的粗估人月当基准。案例：定制软件服务商 ERP 交付（46 事实/5 洞察/18 项 P0 核验 10✅7⚠️1❌），待第二个非同谱系案例验证升 L1.5 |
| pattern-vendor-case-claim-tiering | [案例成效分层核验](research-knowledge/vendor-case-claim-tiering.md) | L1-draft | 1 | 0 | 读厂商客户案例/白皮书并判断其成效数字能否引用时：页面事实与作者主张分栏编号→平台能力与成效分开印证→成效数字「口径/来源/对齐」三查（缺独立出处则 `flagged`、不接盘）→剥离平台前提提取可迁移做法；含5条反模式与9项检查清单。案例：秒悟 Meoo 软件交付案例（本链路 24 事实/4 洞察；来源包 46 事实/18 项 P0 核验 10✅7⚠️1❌），待第二个非同源厂商案例验证升 L1.5 |
| pattern-host-tiered-whitelist-dist-packaging | [宿主分档白名单发包](tools-automation/host-tiered-whitelist-dist-packaging.md) | L1-draft | 1 | 0 | 需向不会用 Git/GitHub 的最终用户分发研发型单体仓、且宿主形态不止一种时：锁定 `git ls-files` 已提交真源→声明式档位配置按宿主分档（桌面工具包 vs 网页提示词包）→白名单加二进制/私域黑名单裁剪并 `--dry-run` 预览→动态重写离线自洽入口并确定性打包→构建事务内解压验真（SHA256 + 0 断链 + 同源 README）→子模块先推与双远端打 dist-v* tag 发布回读。案例：SpecWeave 非 GitHub 开箱分发包 starter/prompt-pack 与 dist-v2026.12.16 首版发布（24 事实/4 洞察），待第二个独立仓库复测升 L2 |
| pattern-clause-anchored-four-defenses | [条款锚定四防线](ai-collaboration/clause-anchored-four-defenses.md) | L1-draft | 1 | 0 | 高风险领域用 AI 做安全/合规/质检判断、结论需可回指权威条款时：列三痛点（写不规范/依据难查/进度易丢）→按现场切专项模块与判定要点→条款锚定（无条款不出结论、条款号人工回核）→四道防线（置信度可见/一键纠偏/防幻觉开关/人工审核闸前置）→五步留痕（下发→签收→整改→验收→销号）→三类指标复盘（存量/闭环率/复发）；含 7 条反模式、12 项检查清单与 6 条 V 意见。案例：秒悟 Meoo 高铁技师安全巡检（61 事实，含条款编号勘误，L1 待第二现场验证） |
| pattern-generative-art-prompt-contract | [生成艺术提示词契约](ai-collaboration/generative-art-prompt-contract.md) | L1-draft | 1 | 0 | 让 AI 生成可验收的生成艺术动画/交互动效时：三问定输入（词/参考图/参考视频）→开篇三件事（有什么/怎么动/碰一下）→七段骨架→可复现三件套（固定步长+固定种子+?t 定位定格）+参数常量→零 UI 禁令与 ×→✓ 避坑清单→验收断言（按时刻/按阶段，两视口与 DPR）；含 7 条反模式与 6 条 V 意见。案例：秒悟 Meoo 数字艺术动画教程（44 事实，L1 待第二工具/任务验证） |
| pattern-dual-track-activity-submission | [双轨活动投稿（质量轨 × 热度轨）](product-growth/pattern-dual-track-activity-submission.md) | L1-draft | 1 | 0 | 面对同时设「质量评审 + 互动排名」双轨、要求平台内可核验终态（如已发布+已挂载）且带审核前置与重复/同质化限制的活动：条款成表→分轨选主攻→交付物写成平台可核验状态→审核缓冲倒排→按规则口径单点最大化→存续与授权前置；含 8 条反模式与 7 条 V 意见。案例：Meoo 宝藏小工具大赏（54 事实/5 洞察/24 项 P0 核验 10✅14⚠️0❌），待第二个非同谱系双轨活动验证升 L1.5 |
| pattern-content-binding-prompt-template | [内容绑定提示词（固定正文 × 内容文档）](ai-collaboration/pattern-content-binding-prompt-template.md) | L1-draft | 1 | 0 | 同一套结构要服务多个产品/主题且结构已稳定时：冻结稳定层（规格/分镜/视觉/声音/交付/验收）→抽可变
| pattern-package-export-handoff | [打包交接发布（Package-Export Handoff）](tools-automation/package-export-handoff.md) | L1-draft | 1 | 0 | 已有 Web 应用要打成静态包移交给宿主平台（小工具/受限容器）上传送审时：四问形态闸（静态/双端/体积/无外部服务与数据库）→打包位置隔离决策→产物清单（ZIP+可选发布材料）→宿主平台上传/字段/扫码预览/送审→审核通过后挂载与路线时效核验 |层为字段占位符并按上下文分组→写 5 条绑定规则（同名取值/递归展开/全局一致/不泄露/缺失先问）→建并填同名内容文档→双文件交付与验收（搜占位符零残留+字段对账+规格互锁）；含 8 条反模式与 6 条 V 意见。案例：Meoo 官方 Vibe 视频指南站（64 事实/5 洞察/20 项 P0 核验 15✅3⚠️2❌，提示词未实跑），待第二产品复用验证升 L1.5 |
| pattern-four-cards-first-run | [「四卡首跑法」：四步四产出 + 跑三次](ai-collaboration/four-cards-first-run.md) | L1-draft | 1 | 0 | 要让岗位把一件重复工作第一次交给 AI（或设计内部 AI 提效工作坊）时：算三笔账（时间/经验/机会）→写业务问题卡（岗位/输入资料/交付对象/检查点/边界）→按四类活分诊选工具（同名先查归属）→带脱敏资料只跑一条并记检查点表→写复跑行动计划→闸一五维验收（价值/落地/效果/复用/合规）→闸二跑三次（含至少一次非原负责人）；含 7 条反模式、13 项检查清单、7 条预警信号与 4 个跨场景迁移。案例：一场线下 AI 提效工作坊的招募文（50 事实/5 洞察/18 项 P0 核验 8✅8⚠️2❌，`status: flagged` 单源零结果数据），待第二个非同谱系场景验证升 L1.5 |
| pattern-code-rendered-video-route | [代码渲染视频路线](ai-collaboration/code-rendered-video-route.md) | L1-draft | 1 | 0 | 做 AI 视频前先判路线（代码渲染/视频模型/剪映插件/漫剧插件）→ 选栈与备真实素材 → 写时间分段提示词契约（目标/素材/保真/分层/时间轴/禁止项+规格）→ 模型初筛（样片三件事+鹈鹕骑车 SVG 测试）→ 单点迭代（一次改一幕、给秒数）→ 多平台拆版本与可编辑交付；含 5 条反模式与 7 条检验标准。案例：TRAE 官方《CodeToVideo：如何用 TRAE 生成视频》教程（59 事实/25 项 P0 核验 17✅8⚠️0❌），待第二独立团队/产品验证升 L1.5 |

## 成熟度等级说明

| 等级 | 名称 | 标准 |
|------|------|------|
| L1-draft | 假设性模式 | 单案例,待验证 |
| L1.5 | 同谱系双案例 | 同一方法论谱系的两个独立实现互为验证,待第三方独立案例升级L2 |
| L2-validated | 已验证模式 | ≥2独立案例,已在本项目验证 |
| L3-mature | 成熟模式 | 跨项目验证,有明确边界条件 |
| L4-optimized | 优化模式 | 经过对抗审查,工具化/自动化支持 |

### 模板与检查器口径（2026-11-16 统一）

**权威模板**为 `pattern-to-methodology-library`（八段：模式概述 / 触发场景 / 核心做法 / 反模式 / 检验标准 / 迁移示例 / 与现有模式的关系 / 沉淀与校验记录）。检查器 `check_pattern_quality` 对旧模板写法做等价归一，两者不再产生冲突：

| 旧模板章节 | 新模板等价写法 | 检查器行为 |
|---|---|---|
| 适用场景 | 触发场景 | 二者任一即通过 |
| 问题背景 | 模式概述 / 问题现象 | 二者任一即通过 |
| 核心规则 / 核心要素 / 解决方案 / 操作流程 | 核心做法 | 二者任一即通过 |
| 模式类型 | （无） | **可选**，缺省不扣分 |
| 成熟度 | frontmatter `maturity` | **可选**；缺失时由 frontmatter 必填项负责 |

**成熟度写法**：规范形态为 `L1-draft` / `L1.5` / `L2-validated` / `L3-mature` / `L4-optimized`。检查器读取时统一归一为基础等级（`L1` / `L1.5` / `L2` / `L3` / `L4`），因此 `L1-实验性`、`L2 已验证`、`L2（双案例验证）`、`L3 方法论（已完成闭环验证）` 等历史写法同样有效；无等级前缀的描述性词（`draft` / `stable` / `validated` / `established`）只告警，提示改用规范形态。

**创新类归类的扫描范围**：兜底分类只读正文（frontmatter 做等长掩码），元数据中的 `maturity_note` / `source` / `tags` 不得把执行类模式误判为创新类；正文中的同类表述仍照常判定。

## 模式入库流程

1. **R阶段（复盘）**:采集案例事实,≥2个独立案例
2. **I阶段（洞察）**:提炼跨案例共性,形成四元组洞察（现象+根因+影响+建议）
3. **E阶段（萃取）**:按标准模板结构化模式（触发场景+核心做法+反模式+检验标准+迁移示例）
4. **V阶段（对抗审查）**:多视角攻击验证,≥5条审查意见,采纳≥2条修正
5. **入库**:创建模式文档+更新本索引+创建TOML元数据

详见 [萃取指令集](../../../../.agents/standards/commands/extraction.md) 与 [七概念方法论编排指令集](../../../../.agents/standards/commands/seven-concepts.md)。

## 关联资源

- 七概念方法论体系索引（如存在，待创建）
- [网页内容→结构化学习笔记 模式库](../../reports/milestones/milestone/web-content-learning-notes-patterns-20260801.md)
- [萃取指令集](../../../../.agents/standards/commands/extraction.md)
- [七概念方法论编排指令集](../../../../.agents/standards/commands/seven-concepts.md)

```{toctree}
:maxdepth: 2

ai-collaboration/index
concepts/index
creative-design/index
document-architecture/index
governance-strategy/index
product-growth/index
research-knowledge/index
retrospective-knowledge/index
spec-workflow/index
tools-automation/index
CATEGORIES
compliance-contracting
assertion-layer-verification
derivative-count-copy-sync
destructive-probe-gate
history-based-doc-repair
log
measurement-window-eligibility
preflight-integrity-gate
silent-failure-surface-audit
prompt-extraction
summary-over-transcription
```

> AI生成
