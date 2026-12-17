---
id: "specweave-skills-index"
type: "index"
source: "AGENTS.md#能力索引;../capability-registry.md"
x-toml-ref: "../../.meta/toml/.agents/skills/README.toml"
title: ".agents/skills/ 目录索引"
---
# .agents/skills/ 目录索引

本目录存放 SpecWeave 项目中所有 Skill 定义。Skill 分为七类：

- **完整Skill**：包含完整的自动化操作能力（脚本、MCP工具调用等），可独立完成任务
- **工作流门面**：对 `docs/retrospective/patterns/` 方法论模式的触发封装（L1 门面 + L2 模式文档），提供触发词、阶段流程、质量门与安全清单
- **命令集门面**：对 `.agents/commands/` 命令集的轻量封装，提供触发词、决策树、快速开始和安全检查
- **脚本命令门面**：对 `.agents/scripts/` 高频自动化脚本的封装，提供参数说明、dry-run安全机制和错误处理
- **内置镜像 Skill**：Trae IDE 内置技能的镜像入库（原貌保留，frontmatter source 溯源），用于项目自托管与统一发现
- **设计库镜像 Skill**：Trae IDE 内置设计系统库的完整归档（token CSS/组件 JSON/预览 HTML/UI Kit 全量自包含，frontmatter source 溯源），不依赖外部源目录
- **TeleAgent 平台镜像 Skill**：TeleAgent（星辰超级智能体）平台技能镜像入库（原貌保留，frontmatter source 溯源），用于工作区自托管与统一发现

## Skill 列表

### 命令集门面（12个）

| Skill名称 | 类型 | 对应命令集 | 核心触发词 | SKILL.md路径 |
|-----------|------|-----------|-----------|-------------|
| ⭐ seven-concepts-cmd | 命令门面 | 方法论编排（基于七概念） | 方法论编排、用方法论、系统性分析、完整流程、七概念（别名） | [seven-concepts-cmd/SKILL.md](seven-concepts-cmd/SKILL.md) |
| retrospective-cmd | 命令门面 | 复盘 | 复盘、retrospective、回顾、总结经验、项目总结 | [retrospective-cmd/SKILL.md](retrospective-cmd/SKILL.md) |
| insight-cmd | 命令门面 | 洞察 | 洞察、insight、分析问题、诊断问题、找原因、根因分析 | [insight-cmd/SKILL.md](insight-cmd/SKILL.md) |
| extraction-cmd | 命令门面 | 萃取 | 萃取、extraction、模式沉淀、模式入库、可复用模式、沉淀为模式 | [extraction-cmd/SKILL.md](extraction-cmd/SKILL.md) |
| export-report-cmd | 命令门面 | 导出报告 | 导出、export、生成报告、导出报告、输出报告 | [export-report-cmd/SKILL.md](export-report-cmd/SKILL.md) |
| atomization-cmd | 命令门面 | 原子化 | 原子化、atomization、拆分文件、拆分文档、整理文件 | [atomization-cmd/SKILL.md](atomization-cmd/SKILL.md) |
| atomic-commit-cmd | 命令门面 | 原子提交 | 提交、commit、原子提交、提交代码、保存更改 | [atomic-commit-cmd/SKILL.md](atomic-commit-cmd/SKILL.md) |
| mermaid-cmd | 命令门面 | Mermaid图表管理 | mermaid、流程图、时序图、状态图、画个图、图表、架构图、思维导图 | [mermaid-cmd/SKILL.md](mermaid-cmd/SKILL.md) |
| token-optimize-cmd | 命令门面 | Token优化 | Token优化、降本、成本优化、缓存命中率、上下文压缩、Prompt优化、LLM成本 | [token-optimize-cmd/SKILL.md](token-optimize-cmd/SKILL.md) |
| sovereign-rollout-cmd | 命令门面 | 主权区治理资产落盘 | 提案、批准落盘、主权区变更、治理资产落盘、先提案后批准 | [sovereign-rollout-cmd/SKILL.md](sovereign-rollout-cmd/SKILL.md) |
| github-org-bootstrap-cmd | 命令门面 | GitHub 组织命名与初始化 | 创建GitHub组织、建个org、组织名怎么起、demo组织、huncheng-lab | [github-org-bootstrap-cmd/SKILL.md](github-org-bootstrap-cmd/SKILL.md) |
| loop-engineering-cmd | 命令门面（v1.0.0） | 当用户提到'Loop Engineering'、'循环工程'、'自动迭代'、'验证器设计'、'自动优化循环'、'AI循环'、'Loop设计'、'三要素验证'、'适用性判定'、'循环设计检查'、'Loop风险评估'时… | Loop Engineering、循环工程、自动迭代、验证器设计、自动优化循环、AI循环 | [loop-engineering-cmd/SKILL.md](loop-engineering-cmd/SKILL.md) |

### 完整Skill（115个）

| Skill名称 | 类型 | 功能描述 | 核心触发词 | SKILL.md路径 |
|-----------|------|---------|-----------|-------------|
| forum-posting | 完整Skill | Discourse论坛自动化操作（发帖、编辑、回复、清理草稿等），支持双方案（MCP+Playwright脚本） | 发帖、编辑帖子、回复帖子、forum.trae.cn、forum-bot | [forum-posting/SKILL.md](forum-posting/SKILL.md) |
| home-assistant | 完整Skill | Home Assistant智能家居系统集成（设备控制、状态查询、服务调用），REST API交互 | 智能家居、控制设备、查询状态、home assistant、ha_api | [home-assistant/SKILL.md](home-assistant/SKILL.md) |
| git-commit-helper | 完整Skill | Git原子化提交规范执行（三查暂存法→预提交验证→构建提交信息→执行提交→验证结果），含validate_commit.py | 提交、commit、原子提交、代码提交、提交变更、git commit、保存更改 | [git-commit-helper/SKILL.md](git-commit-helper/SKILL.md) |
| trae-computer-use-ptc | 完整Skill | Computer Use Windows 桌面应用 UI 自动化指南（本地 MCP）：list_apps/get_app_state/click/scroll/type_text 等操作，Electron/桌面应用场景，高风险操作前须确认；import-builtin-skills 时既有同名保留未覆盖的本地 v1.2.0 | Computer Use、电脑操作、UI自动化、桌面交互、操作应用 | [trae-computer-use-ptc/SKILL.md](trae-computer-use-ptc/SKILL.md) |
| client-overlay-scaffold | 完整Skill | apps/containers/client/overlays/ 工作负载叠加栈脚手架（v1.3）：形态 A/B 决策树 + 声明式 StackSpec（make_stack_tasks 声明式工厂，栈模块零生命周期代码；supports_offline=True 额外生成 save/load 镜像归档）+ compose extends `_shared/base-rootless.yaml` 基段（三必需/凭证/bridge 单一事实源）；基底含「构建端 jupyter-podman-rootless」与「消费端自引用 jupyter-podman-client」两类别；compose/namespace/.env 三套骨架模板 + 12 件套清单 + 7 接线登记点（含 test_tasks_surface/test_compose_merge 两张黄金表）+ G1~G16 实测踩坑 + 四级验证链；源自 quant/native/monetize 三栈与两轮独立审查（v1.2 补 deploykit 消费端自引用基底与现网基线订正；v1.3 补 supports_offline 能力开关→save/load 镜像归档） | 新增 client 叠加层、工作负载栈、新 compose invoke 命名空间、照 onnx/native/monetize 栈再做一个、overlay 脚手架 | [client-overlay-scaffold/SKILL.md](client-overlay-scaffold/SKILL.md) |
| collect-api-decouple-cmd | 完整Skill | 硬件/设备采集类 API 的"采集-解析分离 + 日志复用"重构执行卡：副作用边界切分（触网/写盘 vs 纯本地计算）、dataclass 阶段契约、`run_<step>=True` 开关逐层贯通、复用分支纯路径推导并规避 rmtree/unlink 清理型工厂、产物缺失同源报错、缩放参数一致性警示；含 I→F→A→V 步骤模板、安全检查清单、Gotchas 与 npuusertools 双案例 | 推理和后处理分开、采集/推理变成可选、已经推理过了复用日志、跳过设备执行、重放日志、只重新算指标 | [collect-api-decouple-cmd/SKILL.md](collect-api-decouple-cmd/SKILL.md) |
| classical-festival-video | 完整Skill | 古典底本节日祝福视频生成（三关键帧→10s竖版视频→随片文案+考据弹药；含情感分寸矩阵、画面禁字约束、预览确认门与物理量验收） | 祝福视频、节日贺卡视频、给 TA 做个视频、用老子/庄子/诗词做底本、中秋/春节/元宵祝福 | [classical-festival-video/SKILL.md](classical-festival-video/SKILL.md) |
| meoo-cli | 完整Skill | 秒悟（Meoo）全栈应用构建与部署（阿里云官方第三方技能，随 CLI 包安装）：static（SPA→CDN）与 server（全栈→容器）双模式，Supabase 数据库/Auth/Storage + Deno 边缘函数 + AI 模型接入；覆盖初始化→云服务→部署全生命周期，含 Mise 发布协议 BLOCKING 门禁与阿里云自托管部署分支 | 秒悟、Meoo、meoo cli、用秒悟建应用、部署到秒悟、部署全栈应用 | [meoo-cli/SKILL.md](meoo-cli/SKILL.md) |
| meoo-skill-publish | 完整Skill（v1.0.0，L1） | 本地 Skill→自包含 ZIP→Meoo 技能市场（meoo.com/skills）发布/版本更新与字节级回验：P1 根级合规打包（YAML 头/name 一致/零包外引用，确定性 ZIP+b64+清单）→ P2 官方 `POST /api/v1/skills/publish`（带 skill_id 即版本更新，tags 取 v2_* key）→ P3 线上版本下载逐文件 SHA256 比对；含 127.0.0.1 中继脚本、浏览器 evaluate 两步法与 7 条 Gotchas；萃取自 104319 v1 耦合版→v2 独立版实战 | 上传技能、发布技能到 Meoo/技能市场、更新技能版本、技能市场上架、meoo.com/skills 发布 | [meoo-skill-publish/SKILL.md](meoo-skill-publish/SKILL.md) |
| skill-mirror-archive | 完整Skill（v1.0.0，L1） | 外部技能镜像归档：把 TeleAgent/Trae IDE 等外部平台技能镜像入库 .agents/skills/（sovereign-rollout 四阶段 + Copy-Item 保真 + frontmatter source 溯源泛化 + 登记面双轨裁剪 + 原子提交）；萃取自 sc-20261021-teleagent-skill-archive 首例 | 归档技能、技能镜像入库、平台技能导入、镜像归档、外部技能入库 | [skill-mirror-archive/SKILL.md](skill-mirror-archive/SKILL.md) |
| aiworks-deploy-cmd | 完整Skill（v1.0.0，L2） | 知乎 AI Works 源码代部署与发布（官方 deploy-helper 五步链：inspect→描述符→validate 先 --plan-only→settle→archive→浏览器上传→构建观察→审核声明→发布→复核）；含错误码 8 修复、React 表单 bug 与 Draft.js 富文本两大 Gotchas 族；萃取自 sc-20261023-zhihu-ai-science-workshop 发布实战 | 上传源码、一键部署、代部署、部署失败、错误码 8、frontend.deploy.json、AI Works、科学季投稿、deploy-helper、静态作品上线 | [aiworks-deploy-cmd/SKILL.md](aiworks-deploy-cmd/SKILL.md) |
| zhihu-article-publish-cmd | 完整Skill（v1.0.0，L2） | 知乎专栏文章发布自动化（Draft.js 唯一持久化输入通道：CDP Input.insertText，bu.type/execCommand/剪贴板均不可用；图片插入四步法：file input id 注入→upload_file→上传状态确认→JS 点击「插入图片」；话题候选四步选择法：JS 文本精确点击+标签行 DOM 验证；发布后文章页回读验证清单）；含 10.1-10.3 Gotchas 族；萃取自 sc-20261023-zhihu-article-publish 发布实战 | 写文章、发布文章、知乎专栏、zhuanlan、填知乎编辑器、插入配图、话题没加上、补话题、创作声明、发布设置、更新文章 | [zhihu-article-publish-cmd/SKILL.md](zhihu-article-publish-cmd/SKILL.md) |
| declared-consistency-fix | 完整Skill（v1.0.0，L1） | 跨文件「声明不一致」修复（许可证/版本号/路径/分类/依赖下限/构建元数据）：git 考古（log --follow/-S）定真源 → 全仓扫描 + 再生产源（模板/生成器/CI 默认/元数据镜像）→ 策略门确认 → 统一修正 → 机械验证 → 两级提交；含只读校验脚本 check_license_consistency.py 与 xuanspace 八文件实战案例 | 统一口径、修正许可证声明、README 与 LICENSE 不一致、版本号对不上、路径引用失效、声明漂移、修完又漂回去 | [declared-consistency-fix/SKILL.md](declared-consistency-fix/SKILL.md) |
| skill-quality-gate-remediation | 完整Skill（v1.0.0，L1） | 技能质量门（check-skill-quality.py）修复闭环：取基线 → 按 error→warn 定位 → 核对 constants.py 判定正则 → 实质性补齐（> **为什么？** 引用块 ≥2、dry-run/预览门、幂等或步骤级验证、`## N. Gotchas` 编号标题、安全检查清单且全文 `- [ ]` ≥5、推荐 frontmatter 四字段）→ 复跑至 34 项全过 → 记录首次失败原因；含 34 项检查映射表与 declared-consistency-fix 65→100 实战案例 | 质量门没过、check-skill-quality 报错、Skill 只有 65 分、评分低于阈值、补 Why 解释、Gotchas 写了不算数、安全检查清单缺失、技能落盘被扣分 | [skill-quality-gate-remediation/SKILL.md](skill-quality-gate-remediation/SKILL.md) |
| native-skill-surface-registration | 完整Skill（v1.0.0，L1） | 原生 Skill 四处全量登记与双门收尾：前置探针（质量基线+幂等重入探测）→ 预览确认门 → README/registry/CHANGELOG/.meta toml 四处登记与计数同轮更新 → 质量门 34 项全过 + 链接门 0 断链双验收 → PowerShell Junction 用户级联接（禁复制、rmdir 清空目录树）→ HEAD 计数漂移顺带修正与记录；含登记面逐字模板与 skill-quality-gate-remediation v1.31 入库案例 | 登记这个 Skill、四处登记、登记面同步、SKILL.toml 镜像、技能入库、双门收尾、联接而非副本、计数漂移修正 | [native-skill-surface-registration/SKILL.md](native-skill-surface-registration/SKILL.md) |
| oversized-tool-output-slicing | 完整Skill（v1.0.0，L2 双场景复发验证） | 超限工具输出切片取证：识别三类信号（MCP `[OUTPUT TRUNCATED ... 25000 token limit]` 落盘、Read `exceeds maximum allowed tokens`、Glob/ripgrep/find 大仓 20s 超时）→ 路径 A 以错误消息给出的落盘绝对路径为唯一事实来源，用捆绑 `extract_tool_result.js`（零依赖，overview/messages/tool/text/grep 五模式）JSON.parse 后定点切片，禁第二次全文 Read（加 limit 仍按全文计量）→ 路径 B `git ls-files \| grep -iE` 走索引替代超时搜索；含参数预算预防、幂等重入表、7 项安全清单与 8 条 Gotchas | 输出被截断、超过 25000 token、落盘文件读不了、tool-results、Read 超限、ripgrep 超时、大仓找不到文件、读长会话记录取证、咋这么慢 | [oversized-tool-output-slicing/SKILL.md](oversized-tool-output-slicing/SKILL.md) |
| skill-recommendation-disk-triage | 完整Skill（v1.0.0，L1） | Skill 推荐指令磁盘取证分诊：收到自动推荐的 Skill 创建/更新/重命名指令时先只读取证再决定真实动作——跨根查重（~/.qoder/skills 与 .agents/skills 两根）→ 登记面 git grep（README/registry/CHANGELOG/toml 四处）→ 双门 --path 实跑（check-skill-quality + check-links --check-frontmatter-paths）→ 捆绑脚本真实落盘产物回归 → create→register+junction/update 改判决策树 + 写盘前确认门 | 这个推荐该新建还是已存在、别覆盖已有同名 Skill、自动推荐 Skill、先核实再动手、create 还是登记、推荐指令分诊、跨根查重 | [skill-recommendation-disk-triage/SKILL.md](skill-recommendation-disk-triage/SKILL.md) |
| registered-skill-frontmatter-completion | 完整Skill（v1.0.0，L1） | 登记后回指补齐：S0 基线取证（镜像 toml、欠账句、全集断链数）→ S1 镜像先行补三级 x-toml-ref（`../../../.meta/...`，禁止 `../../`）→ S2 按链接门 `_extract_paths_from_value` 真实规则改写 source（中文散文禁夹 `/` 与 `.md/.toml/.py` token）→ S3 欠账句改完成记录（四处落点 + CHANGELOG 版本）→ S4 质量门 100/100 + 定点链接门 0 断链 + 全集基线差值 0；含 118 条既有断链归因与 10 条 Gotchas | frontmatter 补齐、补 source、x-toml-ref 写错、链接门报 source 断链、118 条断链、登记后回指、SKILL.toml 镜像指向、登记状态自相矛盾 | [registered-skill-frontmatter-completion/SKILL.md](registered-skill-frontmatter-completion/SKILL.md) |
| skill-registry-count-drift-audit | 完整Skill（v1.0.0，L1） | 登记面分类计数漂移审计：把 .agents/skills/README.md 与 .agents/contract/capability-registry/02-skills.md 每个分类标题声明的（N个）与该节实际表格数据行逐一比对，先自证计数器再下结论，区分表头漂移、多子表求和与跨面缺行三类；含捆绑只读审计脚本 audit_surface_counts.js（自检夹具 + 4 档退出码）与报告模板 | 登记面计数漂移、表头数字和行数不一致、README 与 registry 数量对不上、命令集门面 11/10、审计分类计数、count drift、核对（N个） | [skill-registry-count-drift-audit/SKILL.md](skill-registry-count-drift-audit/SKILL.md) |
| shared-worktree-rebase-write-guard | 完整Skill（v1.0.0，L1） | 共享工作树写入前预检：探测进行中的 rebase/merge/cherry-pick 与冲突信号，区分可安全创建的新目录与必须延后的共享登记面，绝不 abort/continue 他人发起的 rebase；采用「内容+验证+联接先行、登记延后」的部分交付，恢复后重新读取版本号与计数再补登记；含捆绑脚本 check_rebase_guard.js、信号解释矩阵与 10 条 Gotchas | 共享工作区、rebase 进行中、pull --rebase、gitlink 冲突、登记面数字回退、写入前预检、rebase guard、shared worktree、concurrent rebase、defer registration | [shared-worktree-rebase-write-guard/SKILL.md](shared-worktree-rebase-write-guard/SKILL.md) |
| workspace-triplet-scaffold | 完整Skill（v1.0.0，L1） | 工作区三件套补齐与校验：为目录补 README.md + AGENTS.md + .agents/README.md，先判区域（apps/projects/vendor/external/playground/独立仓库）与 gitignore 状态，再对齐既有范本做增补而非覆盖，最后用捆绑 check_triplet.py 校验启动协议关键词、相对链接、嵌套优先声明与提交状态；含不可提交目录判定与 6 条 Gotchas | 加三件套、补 AGENTS 入口、目录治理结构、README+AGENTS、智能体入口、工作区入口、check_triplet | [workspace-triplet-scaffold/SKILL.md](workspace-triplet-scaffold/SKILL.md) |
| session-to-skill | 完整Skill（v1.0.0，L1） | 会话萃取为可复用 Skill 的端到端编排：加载 skill-creator → 以最小预算读取来源会话并用用户原话与工具失败输出取证 → 跨用户级/主权区/仓库三根查重判定 create/update → 提交方案等待确认 → 写入 SKILL.md + references + evals → 机械验证并如实标注未验证项；含超限切片降级路径与三根查重判定表 | 这个会话做成 Skill、按来源会话创建/更新/重命名 Skill、先核实再动手不要臆造未读内容、会话萃取为 Skill | [session-to-skill/SKILL.md](session-to-skill/SKILL.md) |
| shared-branch-merge-push-gate | 完整Skill（v1.0.0，L1） | 共享分支合并与推送门禁：G0 固化授权基线 → G1 现取分歧度 → G2 fetch 取上游真值 → G3 上游改动路径 → G4 本地脏/未跟踪集合 → G5 求交集 → G6 冲突预演与中间态检查；全通过才 merge，按子模块到父仓顺序推送，推送后复验分歧度 0 0；捆绑 merge_gate.py 提供 0/2/3/4/5/6 六档退出码；含索引锁证据保全与 10 条 Gotchas | 合并后推送、同步上游、merge origin/main、落后上游几条怎么办、推送被拒、共享分支合并 | [shared-branch-merge-push-gate/SKILL.md](shared-branch-merge-push-gate/SKILL.md) |
| user-level-skill-junction-delivery | 完整Skill（v1.0.0，L1） | 用户级 Skill 目录联接交付：三条前置（推荐建到用户级 + 主权区已有双门达标副本 + 本轮明确不做四处登记）→ 只读取证四步 → 提案确认门 → PowerShell Junction 交付（禁复制、禁穿透写）→ 经目标路径六项验收（枚举文件、双门复跑、脚本与 evals、git status 哈希前后一致）；含幂等重入表与 12 条 Gotchas | 在用户级新建 Skill、装到 ~/.qoder/skills、建联接不复制、目录联接交付、为什么用户级没有这个技能 | [user-level-skill-junction-delivery/SKILL.md](user-level-skill-junction-delivery/SKILL.md) |
| version-floor-contract-guard | 完整Skill（v1.0.0，L1） | 版本下限契约守卫：把 manifest 声明的最低支持版本变成可执行断言——实测真门槛（隔离安装候选版本、走真实消费路径跑夹具、再验门槛之上一个版本）→ 枚举全部声明面（实例 manifest/模板/脚手架生成器/文档/conda 与环境文件）→ 把断言并入 CI 已调用的校验脚本 → 夹具正负双向验证（精确退出码与报错条数）→ 扫描面审计（按 .gitmodules 判定子模块，源案例 10→12）；含 probe-matrix 与 guard-and-fixtures 两份参考与 12 条 Gotchas；萃取自会话 c9d91a62 | 版本下限失真、声明 0.10 但实测要求 0.11、minimum-version 该写多少、构建后端下限上调、守卫脚本漏扫目录、门槛从没被执行 | [version-floor-contract-guard/SKILL.md](version-floor-contract-guard/SKILL.md) |
| skill-junction-durability-guard | 完整Skill（v1.0.0，L1） | 用户级 Skill 目录联接的持久性守卫：D0/D1/D2/D2i/D3 五级判定（跟踪状态 × 忽略规则 × 联接目标）→ 五步只读取证（`ls-files--error-unmatch` / `status` / `check-ignore` / `grep HEAD` / blob 比对）→ 联接创建与内容提交拆为 A/B/C/D 四项独立授权 → 提交后 blob 与经目标路径双复验；含纯审计模式与 14 条 Gotchas | 联接指向的技能突然没了、目录联接悬空、用户级技能能触发但没入库、建了联接还要不要提交、git clean 会不会删技能、git clean -fdx | [skill-junction-durability-guard/SKILL.md](skill-junction-durability-guard/SKILL.md) |
| user-skill-sovereign-migration | 完整Skill（v1.3.0，L1） | 用户级 Skill 主权区原生迁移：推荐根与项目约定冲突显式确认 → 双根只读预检（实体/联接/半套副本分类，目标存在转 Update）→ 提案批准 → 原生化 frontmatter（`x-toml-ref` 为条件字段）→ 有源保真复制与 SHA256/正文比对、两侧质量门分差归因（源 65/7 warn → 目标 70/6 warn，+5 为新增 `paths`）→ 无源则携带已有设计与本轮批准交接 `skill-creator`；登记、Junction、源清理与各项 Git 操作分别授权；含 20 条 Gotchas 与 20 项安全检查清单 | 迁入 .agents/skills、为什么没放在 .agents/skills、用户级 Skill 入库、原生迁移、移入主权区、把 ~/.qoder/skills 的技能搬进仓库 | [user-skill-sovereign-migration/SKILL.md](user-skill-sovereign-migration/SKILL.md) |
| skill-guidance-correction-propagation | 完整Skill（v1.1.0，L1） | Skill 与文档规则纠错传播：冻结旧断言与新断言 → 用原句与两组同义词扫描正文、引用章节、测试夹具、测试断言与检测逻辑 → 按依赖顺序修补（权威面 → 指针 → 夹具 → 断言 → 检测）→ 覆盖守恒 → 原始退出码复跑门禁 → 既有失败与本次回归分开归因 → 按面汇报；含 3 处 Why、10 条 Gotchas 与 12 项安全检查清单；萃取自会话 a3d000e0 | 这处规则写错了、把相关文档和测试一起改、修完 references 还矛盾、测试数据固化了旧假设、门禁红了但不是本次改的 | [skill-guidance-correction-propagation/SKILL.md](skill-guidance-correction-propagation/SKILL.md) |
| markdown-first-deliverable-drafting | 完整Skill（v1.0.0，L1） | Markdown 优先交付物起草：敏感度预检定落点（私域入 playground/reports/{类型}-{主题}-{日期}/，README 索引 + 每文件 frontmatter type/source 溯源 + 相对互链）→ 低成本 Markdown 草稿 → 草稿确认门（内容与目标格式双确认后才进转换链，禁止预装重型依赖）→ 转换链先探测现成能力再降级（PDF 走仓库脚本 → weasyprint → Playwright msedge 通道免下载）→ 临时依赖隔离在交付目录 support/generated 内并收尾清理；含决策树、7 条 Gotchas 与 9 项安全清单；萃取自会话 af172fa6 | 整理成Word、转成PDF、导出文档、生成报告文件、把方案变成文档、做成文件夹交付 | [markdown-first-deliverable-drafting/SKILL.md](markdown-first-deliverable-drafting/SKILL.md) |
| ci-gate-effectiveness-audit | 完整Skill（v1.1.1，L1） | CI 门禁有效性审计：枚举 continue-on-error、allow_failure 与 shell 短路（or-true / or-exit-0）三类抑制面，先取基线再单点解除抑制，并把失败分为环境伪失败与真实缺陷；含 scan_gate_suppressions.py 与 ACT-001 实测案例 | 门禁形同虚设、步骤存在却不阻断、要删 continue-on-error、linkcheck 超时算不算真断链 | [ci-gate-effectiveness-audit/SKILL.md](ci-gate-effectiveness-audit/SKILL.md) |
| consulting-lead-magnet-discovery | 完整Skill（v1.0.0，L1） | 咨询服务引流品探索：先确认主营咨询服务与目标客群 → 比较引流形态 → 限定人工成本、答疑范围与数据使用边界 → 区分方案细化与商业验证，默认只在对话中输出待验证方案，不自动开发、落盘、发布或提交 | 咨询获客、咨询引流品、低价诊断、轻体检、9.9元产品、企微代运营咨询获客 | [consulting-lead-magnet-discovery/SKILL.md](consulting-lead-magnet-discovery/SKILL.md) |
| git-sandbox-rehearsal | 完整Skill（v1.0.0，L1） | Git 多仓沙箱预演：在真实仓库之外搭一次性沙箱，用嵌套仓、本地裸远端与父仓子模块重放「嵌套仓提交 → 推送 → 父仓 gitlink 前移 → 父仓推送」，再用 rev-list、ls-remote、ls-tree 断言结果；含沙箱手册与实测案例 | 先试跑推送、沙箱预演、git 演练、验证子模块指针、复现远端领先、不要碰真实仓库 | [git-sandbox-rehearsal/SKILL.md](git-sandbox-rehearsal/SKILL.md) |
| repo-native-skill-frontmatter-contract | 完整Skill（v1.0.0，L1） | 仓库原生 Skill frontmatter 键位契约：version、argument-hint、user-invocable、paths 必须写在顶层，缩进到 metadata 下会被质量门行首锚点漏读并静默扣 20 分；quick_validate 对原生键集退出 1 属尺子不同而非技能缺陷 | frontmatter 怎么写、质量门只有 80 分、version 放哪、quick_validate 报 Unexpected key、新建 Skill 头字段 | [repo-native-skill-frontmatter-contract/SKILL.md](repo-native-skill-frontmatter-contract/SKILL.md) |
| skill-migration-quality-delta | 完整Skill（v1.0.0，L1） | Skill 迁移质量差值归因：对源根与目标根各跑一次 check-skill-quality.py --verbose，按检查名求差集并映射到 frontmatter 或正文改动，最后按「本次引入 0 项、已消除 N 项、既有 M 项」三段陈述；含 diff_quality_warnings.py 与 ci-gate 迁移实测案例 | 迁入后掉分、65 变 70、警告是不是迁入引入、要不要回滚、质量门为什么不到 100 | [skill-migration-quality-delta/SKILL.md](skill-migration-quality-delta/SKILL.md) |
| user-level-junction-acceptance | 完整Skill（v1.0.0，L1） | 用户级目录联接三段验收：经联接路径跑 quick_validate 先对既有联接技能取基线，区分仓库原生 frontmatter 既有失败与本次引入 → 共享工作树全局 git status 哈希不等时改路径级 status、mtime 与 diff 逐路径归因 → Windows Python 不接受 Bash 的 /c/ 路径，统一改 C:/ 或 Path.home()；含 A0-A5 步骤与验收报告模板 | 联接建好了怎么验收、quick_validate 报 Unexpected key、git status 哈希变了、evals 解析 FileNotFoundError、经目标路径验证用户级技能 | [user-level-junction-acceptance/SKILL.md](user-level-junction-acceptance/SKILL.md) |
| contest-playbook | 完整Skill（v1.1.1，L1） | 通用参赛作战流程：判型（5 种赛道形态）→ 采集阶梯 L1-L7 → 编号事实六族结构化 → 抽取跨比赛通用机制判定（3 条经双样本检验）→ 资产对位 → 形态决策树 → 双轨倒排与外部依赖阻塞管理 → 合规四层自查；含规则不可得模式、传播三档分支、提交技术风险 12 项与预检门 | 我要参加 XX 比赛、帮我分析这个比赛规则、做个参赛方案、比赛怎么打、参赛材料清单、提交作品有哪些坑 | [contest-playbook/SKILL.md](contest-playbook/SKILL.md) |
| embedded-page-submit-cmd | 完整Skill（v1.1.1，L1） | 内嵌智能页代提交通道：通道权限模型判定（3 条 API 权限通道 + 1 上下文通道 + 1 交互兜底）→ 宿主 HTTP 面逆向（asar 定位/chunk 裁决/baseUrl 穷举/host 跨域）→ PropertyValue oneof 形状契约 → 三道写入闸门（用户明示确认 / 红线字段禁代填 / 幂等查重）→ 写后回读复核；含只读探针与带闸门提交脚本 | 帮我提交、代填并提交、帮我在活动页报名、这个表单替我填、permission denied、12607、写入被拒 | [embedded-page-submit-cmd/SKILL.md](embedded-page-submit-cmd/SKILL.md) |
| wechat-multi-platform-verify-cmd | 完整Skill（v1.0.0，L1） | 公众号文章多平台事实核验与发布证据包：S0 主张抽取 → S1 四级信源分层选源 → S2 逐平台取证（官方页直取/搜索快照/浏览器三通道）→ S3 主张×来源比对台账 → S4 冲突裁决与同源转载检测 → S5 证据包交付；输出 article.md + verify-<平台>.md + verify-ledger.md 三件套，含四态结论、价格口径门、邀测状态门与 10 条 Gotchas；萃取自 2026-10-23 公众号「千问Go! 我的应用」核验实战 | 核验这篇文章、多平台核验、事实核查、发布前核验、verify 台账、核验报告、证据包、这篇文章靠谱吗、投稿前查一遍 | [wechat-multi-platform-verify-cmd/SKILL.md](wechat-multi-platform-verify-cmd/SKILL.md) |
| public-value-audit | 完整Skill（v1.1.1，L1） | 公开值取值域审计：三张清单（公开面 / 标识列 / 值域构造方）交叉定位泄露面 → 收口三件套（服务端拼装目标值 + 列级授权 + 客户端白名单逐列对齐）→ 7 条可回归不变量（I1~I7，可挂 CI）；含扫描器 / 断言器 / 自检三脚本与三态对照夹具（pre-fix / p115-only / post-fix）；v1.1.0 经 4 视角对抗审查（50 条意见）修订——修复表名归一化与列名解析两处「不变量恒不触发」缺陷、新增 p115 夹具、「入参是否承载标识」判定分流、覆盖率守卫（扫不到≠没问题） | 这个字段会不会泄露用户、公开列安全吗、cover_path 会不会暴露创建者、帮我审一下权限面、值域怎么收口 | [public-value-audit/SKILL.md](public-value-audit/SKILL.md) |
| platform-review-precheck | 完整Skill（v1.0.0，L1） | 平台提审合规预检：静态提取代码实际调用的隐私接口 → 映射官方「处理的信息」类型 → 与《用户隐私保护指引》逐项对账（D1 声明覆盖调用 / D2 无死项 / D3 授权兜底 / D4 声明文件存在）；含扫描器 / 对账器 / 自检三脚本与前后对照夹具；萃取自 2026-10-26 提审被拒实战 | 提审被拒、审核不通过、代码发布审核没过、隐私保护指引怎么填、涉及收集照片手机号位置信息、提交审核被拦 | [platform-review-precheck/SKILL.md](platform-review-precheck/SKILL.md) |
| knowledge-bundle-naming-audit | 完整Skill（v1.0.0，L1） | 只读知识包命名审计：盘点并全文读取 bundle → 映射实际主题与读者任务 → 候选名三项检查（范围承诺、中英一致、误导含义）→ 独立反向审查 → 输出中文标题、英文目录名与范围或日期限定；结论标记待确认，不重命名、不改文件、不提交 | 知识包改名、bundle 名字不准、目录名与内容不符、标题范围过宽、中英命名不一致、命名审计 | [knowledge-bundle-naming-audit/SKILL.md](knowledge-bundle-naming-audit/SKILL.md) |
| specweave-slash-alias-resolution | 完整Skill（v1.0.0，L1） | Slash 别名解析：把 `/七概念` 等中文斜杠别名解析为 `.agents/commands` 指令正文、Skill 门面与两处登记行，四步有界检索后按「有门面/仅指令/未找到」三分支动作，避免仅凭运行时技能列表误判不存在；含超时 grep 降级与输出契约 | 斜杠别名、/七概念、别名解析、技能不存在、未在可用列表、指令集入口、slash alias | [specweave-slash-alias-resolution/SKILL.md](specweave-slash-alias-resolution/SKILL.md) |
| bundled-script-exit-code-ambiguity | 完整Skill（v1.0.0，L1） | 自带脚本退出码歧义判别：区分「契约检出的退出 1」与「未捕获异常返回的退出 1」（Python 未捕获异常固定退出 1，恰是校验脚本最常用的检出码），用退出码 + 语义标记 + 预期命中数三断言把「PASS 但其实是崩了」与真检出分开；含契约清单化预检、歧义码对照、修复模式与复跑证据要求 | 退出码对了但行为不对、Traceback 也是退出 1、目录路径报 IsADirectoryError、夹具只看退出码、PASS 但其实是崩了、异常冒充契约码 | [bundled-script-exit-code-ambiguity/SKILL.md](bundled-script-exit-code-ambiguity/SKILL.md) |
| stale-read-edit-reconciliation | 完整Skill（v1.0.0，L1） | 读后写前漂移恢复：既有文件读完后、写入前被并发会话改写时，先重读现盘，按标题级差集把已获批方案裁成只补缺失项，版本号从现盘顺延，写入后复跑门禁并回报并发事实；含漂移探针脚本、恢复六步与停手条件 | 读完后文件被改了、Edit 报 0 occurrences、版本号被前移、用户级路径变成联接、另一会话动了同一文件、按已确认方案写入却写入失败 | [stale-read-edit-reconciliation/SKILL.md](stale-read-edit-reconciliation/SKILL.md) |
| windows-deletion-blast-radius-attribution | 完整Skill（v1.0.0，L1） | Windows 误删影响面定性：根级清单差异、权限与报错证据、服务写入判别、按 SID 查回收站四步交叉印证，输出「已确认删除 / 已确认完好 / 未验证」三段结论与可恢复性判定；含删除前置断言与安全拦截处置 | 到底删了什么、核对某目录是不是真没了、误删范围有多大、回收站能不能恢复、rm -rf 打到盘根了 | [windows-deletion-blast-radius-attribution/SKILL.md](windows-deletion-blast-radius-attribution/SKILL.md) |
| question-scope-rewrite | 完整Skill（v1.0.0，L1） | 提问作用域重写：把不可完成的终极命题（「X 是什么」「我们的战略是什么」）改写成「在我当前条件下可以怎样多一点 X」，并落成一个一周内可完成的交付物。四步流程（判型→剥离资格/终局/许可前提→换动词+加限定+降单位→定交付物）+ 四条假重写判据（口号化/逃避化/未降单位/单次使用）+ 8 项安全清单 + 7 条 Gotchas + 产品定位跨域算例；验收标准是「能被一个会说『这不行』的人反驳」 | 这个问题太大了、想不清楚大方向、人生的意义是什么、我该找什么工作、我们的定位是什么、帮我把问题拆小、用第一性原理界定问题 | [question-scope-rewrite/SKILL.md](question-scope-rewrite/SKILL.md) |
| elicit-prompt-design | 完整Skill（v1.0.0，L1） | 采集式提示词设计：把「一次性倒完问题→敷衍作答→立刻总结」改造成采集与合成分离的多轮访谈。七层结构（角色带禁令 / 可判定禁令 / 单轮一问节奏 / 分阶段采集且主问题 ≤9 / 合成三道闸门 / 交付物段落骨架 / 三条失败兜底）+ 判据与采集动作二分 + 七层自检表 + 10 项安全清单 + 8 条 Gotchas；含「被访者有权力差时流程失效」的伦理前置判据 | AI 访谈我、访谈客户/用户、一次把所有问题倒完、聊三轮变鸡汤、写教练型提示词、做自我盘点 | [elicit-prompt-design/SKILL.md](elicit-prompt-design/SKILL.md) |
| windows-temp-fixture-teardown-safety | 完整Skill（v1.0.0，L1） | Windows 临时夹具建测清安全约束：单个 Python 进程内 `tempfile.mkdtemp` 建、断言、`shutil.rmtree` 清理，禁止把 cygpath/sed/变量替换得到的路径交给 `rm -rf`，删除前打印并断言解析后的绝对路径前缀与层级深度；含五条硬规则、标准模板与坏味道扫描 | 建临时夹具、跑受控删除验证、清理探针目录、清理命令里出现变量拼接路径 | [windows-temp-fixture-teardown-safety/SKILL.md](windows-temp-fixture-teardown-safety/SKILL.md) |
| qibu-story-cmd | 完整Skill（v1.0.0，L1） | 七步故事法骨架校验：填七格（目标/阻碍/努力/结果/意外/转弯/结局）→ 三次删步测试 → 判意外极性定付费墙 → 可选插低谷接强度曲线；区分 AI 模板六步（交付流程）与七步（因果结构），并给出与爽点 / 付费漏斗 / 信息差的边界 | 七步故事法、靶心人公式、故事骨架、因果链、删步测试、意外极性、付费墙切在哪、后面为什么强行、六步模板和七步是不是一回事 | [qibu-story-cmd/SKILL.md](qibu-story-cmd/SKILL.md) |
| okf-bundle-to-pdf | 完整Skill（v1.0.0，L1） | OKF bundle（分层索引 + 正文）→ 单文件、带双层目录 PDF 导出：七步链路（递归枚举剔除嵌套 index → 相对链接降级 → h1/h2 锚点注入 → Pandoc --toc 合并 → Mermaid 运行时渲染 → CDP generateDocumentOutline 打印 → 程序化产物断言）；含 `--dry-run` 预览门、`--channel auto` 浏览器降级（chromium→系统 Edge）、6 条错误码与 7 条 Gotchas；萃取自老子文化生态圈 bundle（23 个 .md / 12 图）188 页 / 264 条大纲实测 | bundle 转 PDF、知识包导出 PDF、多文档合并成一个 pdf、PDF 没有目录/书签、md 合集导出 pdf、OKF PDF 导出、要书签大纲和目录页 | [okf-bundle-to-pdf/SKILL.md](okf-bundle-to-pdf/SKILL.md) |
| ai-app-cloud-readiness | 完整Skill（v1.0.0，L1） | AI 生成应用的**后端面**就绪自测六层：三问定后端（持久化/身份差异/无人值守）→ 六类能力反查（数据库/认证/存储/云函数/定时/实时）→ 三个坑（登录≠授权、密钥不进前端、保存≠刷新）→ 运行时三跳（关掉工作台还能跑的判定）→ 共享影响面（角色矩阵+字段影响表）→ 双环境与发布前三查；配 24 条可打勾清单与分组放行规则（B 权限组不可豁免）；两条通用安全判据对齐 OWASP 独立信源，平台实现细节全剔除；与 ai-builder-launch-gate（交付面）、platform-review-precheck（提审面）显式分界 | 要不要开数据库、加登录就安全了吗、关掉电脑还能用吗、多个入口共用数据、密钥放哪、上传的文件第二天还在吗、后端就绪、云服务自检 | [ai-app-cloud-readiness/SKILL.md](ai-app-cloud-readiness/SKILL.md) |
| support-ticket-triage | 完整Skill（v1.0.0，L1） | 支持工单分诊与提问构造：判渠道与命名（跨渠道误用先排除）→ 判信息缺口型（路径/规则/证据三型，决定备什么料）→ 按型备料（证据四级分级 L1-L4 + 四要素模板 + 截图脱敏）→ 查官方阈值（公告给场景、官方文档给阈值；四条升级判据 + 三条不该升级）→ 交接复核（工单摘要四问）；含执行纪律 4 条、AI 客服选型四问、8 条 Gotchas、9 项安全检查清单；硬约束：不把产品边界当故障、不把无 SLA 通道当实时通道、不把枚举式回答当诊断；纯文档 SOP，writes-state: false；萃取自知识包 miaowu-ai-support（sc-20261215-miaowu-ai-support）；L1 单案例待验证 | 报错了不知道找谁、帮我提工单、工单怎么写、客服答非所问、AI客服没用、要等多久算异常、额度变少正常吗、是平台问题还是我代码问题、转人工、工单摘要 | [support-ticket-triage/SKILL.md](support-ticket-triage/SKILL.md) |
| generation-surplus-content-gate | 完整Skill | 生成型产物「多了什么」验收门（中文名「查多了什么」）：五步链 + 零依赖验收记录校验器，位图/文档/代码/数据通用；萃取自 2026-11-06 海报生成复盘 | 生成图片多了字、有水印、AI自己加了标题、交付前检查多余内容、负向约束怎么写、挂的技能跟任务不匹配 | [generation-surplus-content-gate/SKILL.md](generation-surplus-content-gate/SKILL.md) |
| zero-intrusion-handoff | 完整Skill | 零侵入交付留痕：全新目录落点 → 只新建不改写 → 枚举规范应做的登记动作并写成包内待补文本（含决定人与时限）→ 结构不变式机械自查 → 假绿双判识别「0 对象 PASS」与跨目录路径告警 | 不要动我的文件、不要移动、不要重命名、别碰我的文件、零侵入、只新建、继续推进、把刚才的东西存下来 | [zero-intrusion-handoff/SKILL.md](zero-intrusion-handoff/SKILL.md) |
| skill-registration-writer | 完整Skill（v1.0.1） | 把 Skill 四处登记面的写入动作封装为可复跑的执行器：复用只读判定器的漂移事实，按 --assign 为漏登记技能显式指定分类后插入 README 与 registry 表行并同步（N个）计数… | 写入登记面、补表行、同步分类计数、生成 SKILL.toml 镜像、--assign 指定分类、--note 写版本条目 | [skill-registration-writer/SKILL.md](skill-registration-writer/SKILL.md) |
| alipay-aipay | 完整Skill | 支付宝 AI 付站点官方 Skill | AI支付、接支付宝、接个支付、开发支付、402收款、按量付费 | [alipay-aipay/SKILL.md](alipay-aipay/SKILL.md) |
| docx-template-report | 完整Skill（v1.3.4） | 当用户提到'模板驱动报告'、'生成报告'、'批量报告'、'报告生成'、'模板填充'、'生成docx'、'导出Word报告'、'周报'、'月报'、'报告模板'、'docxtpl'时，必须使用此技能 | 模板驱动报告、生成报告、批量报告、报告生成、模板填充、生成docx | [docx-template-report/SKILL.md](docx-template-report/SKILL.md) |
| vendor-snapshot-parity | 完整Skill（v1.0.0） | 把第三方单体（装饰器/单例构造的 CLI parser、配置结构等）迁出又要证明与上游逐字段对等时使用 | 证明和上游一致 | [vendor-snapshot-parity/SKILL.md](vendor-snapshot-parity/SKILL.md) |
| zhihu | 完整Skill | 使用知乎开放平台搜索知乎和全网内容、获取热榜、调用知乎直答，读取当前用户自己的知乎创作、关注与收藏，列出、检索和上传知识库，或查询开放 API 剩余额度 | zhihu | [zhihu/SKILL.md](zhihu/SKILL.md) |
| ci-run-failure-triage | 完整Skill（v1.0.0，L1） | 远程 CI 失败取证与转绿闭环：gh 取失败 job 与失败日志 → 落盘日志定点 grep 出红项原文 → 本地复现同一门禁 → 六类分诊（真失败·内容类 / 真失败·门禁缺陷 / 伪失败·环境差异 / 伪失败·测试选择器 / 存量红 / 抑制型门禁）→ 只修内容不削弱门禁 → 推送后按新 run 的 job conclusion 验收；含取证命令手册与 awesome-okf 规模数字漂移转绿案例 | CI 挂了、流水线红了、Actions 失败、帮我把 CI 跑绿、这个 job 为什么失败、提交后 CI 挂了、本地绿了远端还红 | [ci-run-failure-triage/SKILL.md](ci-run-failure-triage/SKILL.md) |
| howto-course-writing | 完整Skill（v1.0.0，L1） | 零基础实操课与上手文档写作法：六组件（收获前置 / 一步一验收 / 一喻到底 / 三图配置 / 行动块 / 边界前置）+ 三类画板语法 + 九段骨架 + 交付前 12 问；含五组 Before/After 改写对照与六块画板可复用蓝图 | 写课程、课程讲稿、新手教程、上手文档、新人 SOP、培训材料、读者照着做跑不通、教程没人看完、把稿子改成课一样 | [howto-course-writing/SKILL.md](howto-course-writing/SKILL.md) |
| lark-doc-to-okf-wiki | 完整Skill（v1.1.0，L1） | 飞书文档 + 画板/截图/视频 → OKF v0.2 知识包：敏感度分流 → 信源形态判定 → docs +fetch 取正文与评论 → whiteboard raw/preview 双源判读 / 截图逐张判读 / 视频抽帧与字幕判读 → F 编号事实台账 → 七件套结构 → 链接与计数双门；含命令手册、节点判读、截图取证、视频补采与结构模板 | 飞书文档转知识包、larkoffice 或 feishu docx、OKF wiki、拆解文档写作法、学习它的画板、no code blocks found、正文没字段清单、教程截图逐张读、视频教程抽帧 | [lark-doc-to-okf-wiki/SKILL.md](lark-doc-to-okf-wiki/SKILL.md) |
| stale-path-remediation | 完整Skill（v1.0.0，L1） | 迁移后失效路径处置五步闭环：S1 定位失效路径（grep 全部消费方）→ S2 证明目标消失（Test-Path/Glob 零命中+git log）→ S3 找权威继任者（守 submodule 只读边界）→ S4 自定位最小修复（Path(__file__) 回溯/委托 shim/退役守卫 exit 2 三处方）→ S5 实跑取证（真实执行+临时夹具+测试回归）；含 F1~F4 四形态判型、7 条反模式、8 条 Gotchas；萃取自 check_mermaid 委托化、count_wikis 退役守卫、frontmatter source 断链三案例 | 路径失效、硬编码目录不存在、No such file、计数为0、扫描0个文件、source 断链、迁移残留引用、机器绝对路径 | [stale-path-remediation/SKILL.md](stale-path-remediation/SKILL.md) |
| graph-shot-to-onnx | 完整Skill（v1.1.2，L1） | 模型图截图/SVG 逆向重建为可运行 PyTorch 骨架或**直接发射真 .onnx**（结构克隆，无需 torch）：S0 字高判级（L1 位图/L2 可读位图/L3 矢量/L4 原件）→ S1 三遍法拓扑测绘（骨架→motif→算子名）→ S2 block 级 graph-shot-spec 规格 → S3 骨架档 `.py` / 克隆档 L1′ `.onnx` → S4 只比列数/分叉/汇合/节点数的结构对账；含纯标准库 `spec_lint.py`（环/单源单汇/节点数容差/L1 禁 verified）与 `spec_to_torch.py`（幂等重写、汇聚通道投影），及仅依赖 onnx+numpy 的 `spec_to_onnx.py`（V1–V4 四级验收：checker / shape inference / ORT 真跑 / 节点数对账，权重确定性可复现，`--profile compat/latest` 两档 onnx 版本 17/IR10 ↔ 最新），10 条 Gotchas；萃取自 199×1920 ONNX 截图 L1 判读实战 | 解读这张模型图、图转 onnx、按图复现网络、Netron 截图、计算图结构、残差/FPN 判读、看图还原模型、生成等价骨架 | [graph-shot-to-onnx/SKILL.md](graph-shot-to-onnx/SKILL.md) |
| scoped-submodule-commit | 完整Skill（v1.0.0，L1） | 真实嵌套子模块的作用域钉死 gitlink 提交与分层推送：只读预检（暂存区/钩子链/远端可达性）→ 点名暂存 + ls-files 干净 SHA 核对 → commit -F 路径钉死 → 钩子分诊（文档化单检查开关，禁 --no-verify）→ 最内层先推、rev-list N 0 与 merge-base 双门 → ls-remote/ls-tree 逐字节验收；含 13 项安全清单、13 条 Gotchas 与幂等重入表；萃取自 mystx→xuanspace→SpecWeave 三层链实测，修复 3 技能 9 处悬空引用 | 子模块指针提交、gitlink 前移、嵌套子模块推送、更新 submodule 指针、分层推送顺序、detached HEAD 子模块 | [scoped-submodule-commit/SKILL.md](scoped-submodule-commit/SKILL.md) |
| scoped-commit-shared-worktree | 完整Skill（v1.0.0，L1） | 共享工作树的作用域提交与守恒验证：S1 基线快照（status/diff/stash/未跟踪清单）→ S2 归属判定（MINE/OTHERS 集合）→ S3 点名暂存并机械比对索引 → S4 commit -F 路径钉死 → S5 四项守恒验证（提交只碰 MINE、他人状态码逐字符一致、stash 条数不变、他人 diff 哈希不变）；含 12 项安全清单、10 条 Gotchas、幂等重入表；萃取自 7 个既有技能 14 处悬空引用的补建 | 共享工作树、混杂工作区提交、只提交我的改动、暂存隔离、别把别人的改动带进去、提交后别人的改动还在吗 | [scoped-commit-shared-worktree/SKILL.md](scoped-commit-shared-worktree/SKILL.md) |
| readonly-submodule-audit-to-commit | 完整Skill（v1.0.0，L1） | 子模块只读审计与提交判定：S1 枚举（.gitmodules / 160000 / status）→ S2 六态判定（未初始化/干净/内容脏/指针移动/detached/锁）→ S3 指针增量审计（双向 merge-base 判方向 + fetch 后 branch -r --contains 判远端可达）→ S4 判定矩阵与审计台账 → S5 授权后移交 scoped-submodule-commit；含只读白名单与 11 条禁止清单，全程零写入 | 子模块只读审计、gitlink 漂移、子模块状态体检、指针指向哪、能不能提交这个指针、submodule status 的加号/减号 | [readonly-submodule-audit-to-commit/SKILL.md](readonly-submodule-audit-to-commit/SKILL.md) |
| cross-period-retro-drift | 完整Skill（v1.0.0，L1） | 跨期复盘漂移对标：冻结上一轮编号事实台账为可复算基线 → 同口径重采集 → 逐条五态判定（已闭环/未闭环/反向漂移/未复测/已消解）→ 反向漂移可验证归因 + 未复测项可复测化建议 → 漂移对标表（行数==基线项数机械核验）；纯只读零写入，修复动作移交 declared-consistency-fix 等；萃取自 playground 工作区第二轮复盘实战 | 第二轮复盘、复测、跨期对标、漂移、上次提的问题解决了吗、复审同一工作区、上轮台账 | [cross-period-retro-drift/SKILL.md](cross-period-retro-drift/SKILL.md) |
| lost-daoist-text-jiji | 完整Skill（v1.0.0，L1） | 亡佚道书辑佚五步工作流：S0 书目著录链定位（两转录互校）→ S1 存亡时点缺席反推（推定≠确考，全目核对禁用搜索框断案）→ S2 六类检索面排查（广记/云笈七签/道藏/类书/清代辑佚书目/书目库）→ S3 书名级征引三条硬标准做确指佚文与史源候选分治 → S4 五段式报告＋预览门＋计数机械同步；阴性结果（确指佚文 0 条）按合格成果交付，含 7 反模式与 8 条 Gotchas；萃取自 sc-20261201-xu-xun《许逊修行传》辑佚实战 | 辑佚、亡佚、亡书、散佚、失传的书、佚文、史源候选、艺文志著录但无传本、重建失传书 | [lost-daoist-text-jiji/SKILL.md](lost-daoist-text-jiji/SKILL.md) |
| xiaoeknow-course-transcript | 完整Skill（v1.0.0，L1） | 小鹅通付费课程转写工作流：合规前提门 → S0 匿名/登录两层信源边界探测 → S1 身份态验证（读昵称/已购计数，端口通标题对都不算）→ S2 课节枚举 → S3 CDP 抓详情接口响应 → S4 音轨地址 dry-run + HEAD 预检（`is_drm=1` 与独立 `video_audio_url` 并存属正常）→ S5 下载 + ASR → S6 按模态分记覆盖声明；零依赖 CDP 客户端 + 音轨地址提取脚本；仅限本人已购课程个人学习，不解密不分发；10 Gotchas、8 错误处理、10 项安全清单、3 失败案例 | 小鹅通、xiaoeknow、课程音频、课程转写、付费课程逐字稿、视频转文字、课程回放学习、学习这门课、把课转成文字、course transcript | [xiaoeknow-course-transcript/SKILL.md](xiaoeknow-course-transcript/SKILL.md) |
| docs-ia-regroup-cmd | 完整Skill（v1.0.0，L1） | 文档中心信息架构体检与低风险重组：scan（体量/索引/元数据覆盖率）→ diagnose（导航可达率/并行分类/运行产物/严格孤儿）→ plan（孤儿产物→archives/runs 映射与父索引改动清单）；只读扫描器零依赖，执行只允许零入站孤儿目录归档与同名分类合并，断链检查为必经门；含 8 项安全清单与 6 条 Gotchas | 文档库体检、docs 分组重组、信息架构、IA 审计、导航可达率、孤儿页面、运行产物隔离、分类去重、bug-fix 和 bugfix | [docs-ia-regroup-cmd/SKILL.md](docs-ia-regroup-cmd/SKILL.md) |
| retro-to-assets-cmd | 完整Skill（v1.1.0，L1） | 固定链路 R→I→K→P→M 编排：全面复盘（G1 事实台账）→ 洞察（G2 四元组）→ 萃取可复用 Skill（新建 Skill 包 + 四处登记 + 机械双门）→ 导出报告（同族计数机械比对）→ 沉淀模式（G3 模式入库）；委托 retrospective-cmd/insight-cmd/skill-creator/export-report-cmd/extraction-cmd 五段既有能力，只固化顺序、段间契约、门禁与敏感度落点分流；含 11 项安全清单与 9 条 Gotchas | 固定链路、R→I→K→P→M、一条龙复盘、全流程复盘、复盘到底、把经验变成可复用资产、复盘做成 Skill 再出报告、沉淀闭环 | [retro-to-assets-cmd/SKILL.md](retro-to-assets-cmd/SKILL.md) |
| edge-vision-four-gates | 完整Skill（v1.2.0，L1） | 边缘视觉质检 MVP 四道决策闸：单阶段基线先行（一个 YOLO 先分完类，级联是例外）→ 级联成立性（`R_det×R_cls|det` 召回税 + a/b/c/d 归因矩阵 + detector-in-the-loop ROI 配比）→ 分段量化（检测段 int8 静态 3.5~4.8×，分类段动态量化倒挂 5.8×；NMS 前必须阈值预筛；含 CPU int8 / GPU 单图 / GPU 批处理三档设备选型实测）→ 分辨率可表示性（`1.5×8×max_side/imgsz`，绝对线 ≥98% + 相对线 ≤2% 双线同过）；含 6 条实测反模式与 3 条跨域迁移（VAD+ASR / 版面+OCR / 召回+精排）；配套可跑工具 `apps/samples/qc-cascade-pytorch/` 与 10 章调研包 |
| bench-claim-discipline | 完整Skill（v1.4.0，L1） | 性能结论的实测口径纪律：窗口资格判定（外部占用<10%、离散≤15%、物理不变量成立，不过则不出数）→ 钉死对比轴（同模型同输入，换模型不算硬件对比）→ 形状扫描（batch×dtype×内存格式，必须给翻转点）→ 重复取中位/最小并报波动（同量级交替、跨量级分组）→ 指标效度自检（测不出就写「无法测量」而非 0）→ 结论写成条件式
| doc-criteria-to-code | 完整Skill（v1.0.0，L1） | 文档判据载体分诊：手册/README/SOP 里「必须看到 X 才做 Y」「不要在 Z 时做 W」这类祈使判据，判定该留在文档还是搬进代码。四问分诊（输入可观测→执行路径会撞见→违规产物被下游消费→错配代价可逆）→ 三种处置（搬进代码并标注已强制／改写为需人工确认／留文档并补机器可查痕迹）；搬进代码四条硬要求（门先于副作用／拒绝留痕不改产物／逃生门非零退出码／文档同步改写）；10 项安全清单、5 条错误处理、7 条 Gotchas、3 失败案例；纯文档 SOP 无 scripts；L1 单案例待验证 | 手册写了但没执行、文档里的规则没人遵守、这条判据能不能自动检查、把规范变成代码、判据该不该机械化、文档规范落地、为什么按手册做了还是出错、把这条规则写进脚本 | [doc-criteria-to-code/SKILL.md](doc-criteria-to-code/SKILL.md) |
| zhihu-course-frame-wiki | 完整Skill（v1.0.0，L1） | 知乎知学堂类付费视频课程逐帧学习工作流：合规前提门（本人已购／个人学习／不解密／不分发／逐字稿不落盘）→ S0 登录态与权限验证 → S1 课程目录枚举（存原始快照作补采基线）→ S2 逐节采集播放地址（取不到时回读页面地址区分「未就绪」与「导航失败」）→ S3 下载字节校验→ S4 均匀抽帧拼图（打实测帧数、缓存判据为帧数达标、清单未通过拒绝抽帧）→ S5 分层读图与转写（完整档／轻量档／结构档）→ S6 原创改写笔记（去品牌化＋边界标记）→ S7 OKF 知识包与自建双解析验收；13 条 Gotchas、8 条错误处理、14 项安全清单、3 失败案例；纯文档 SOP 无 scripts；L1 单案例待验证 | 知乎课程、知学堂、课程逐帧学习、抽帧读图、把课程做成 wiki、课程转知识包、全面学习这门课、课程笔记、training-video、live-student | [zhihu-course-frame-wiki/SKILL.md](zhihu-course-frame-wiki/SKILL.md) |
| batch-spec-anchor-gate | 完整Skill（v1.0.0，L1） | 批量产出同构单元（多集分镜／多页规格／多包文档）时的一致性锚点与自建校验器设计：三闸一停手——锚点口径闸（只锁跨单元必须逐字一致的项，单元内变量进结构字段，并做反向验证）→ 校验器覆盖闸（自建必须能复现上游每一条告警，否则判覆盖不足）→ 自动填充复核闸（默认值不是判断）→ 补丁停手闸（同一约束被补丁改超过 2 次即整文件重写）；数值配平用带上下限约束的求解器且断言前置到写入之前；含决策树、6 步执行、8 项安全清单与 9 条 Gotchas；萃取自 sc-20261210-boshu-storyboard-batch（6 集 × 26 镜分镜批量产出，洞察 I-1／I-2／I-3）；L1 单案例待验证 | 批量产出分镜、多集分镜、每集结构一样、一致性锚点、锚点漂移、校验器全绿但不对、自动填充、打补丁越改越乱、时长配不平、批量生成 JSON | [batch-spec-anchor-gate/SKILL.md](batch-spec-anchor-gate/SKILL.md) |
| disk-usage-attribution-audit | 完整Skill（v1.0.0，L1） | 磁盘占用归因审计：把占用拆成「静态存量」与「近期增量」两本互不混淆的账——S0 判口径边界（深度／隐藏项／未跟踪／权限／链接）→ S1 扫存量（跳 reparse point 并单独登记目标）→ S2 判真新增（用 ctime 不用 mtime）→ S3 判真重复（inode+nlink 初筛 → 全量 SHA256 定案）→ S4 出两本账与未测得缺口台账 → S5 落盘预览；另设验证支线 V0→V3 核验复用来的扫描产物（判扫描器版本／差值反推幻影量／判数字语义／判未测得）；默认只读不改文件，不含删除、迁移、压缩等处置；9 条 Gotchas、17 项安全清单；纯文档 SOP 无 scripts；L1 单案例待验证 | 磁盘满了、空间不够、C盘爆红、硬盘满了、空间下降、谁占了空间、大文件、重复文件、清理磁盘、磁盘占用分析、为什么这么满、pagefile、vhdx太大、回收站、磁盘体检、空间去哪了 | [disk-usage-attribution-audit/SKILL.md](disk-usage-attribution-audit/SKILL.md) |
| criteria-trust-check | 完整Skill（v1.0.0） | 当准备采信一个判据/基线/校验结果去做结论前，必须使用此技能——触发词：'这个判据可信吗'、'基线哪来的'、'校验器的绿是真的吗'、'要不要信这个测试结果'、'检查一下参照物'、'这批数据能当基准吗'、'验证一下这个标… | 这个判据可信吗、基线哪来的、校验器的绿是真的吗、要不要信这个测试结果、检查一下参照物、这批数据能当基准吗 | [criteria-trust-check/SKILL.md](criteria-trust-check/SKILL.md) |
| ai-video-shot-pipeline | 完整Skill（v1.0.0，L1） | AI 文生视频逐镜生成再本地合成：分镜提示词→单镜试产与批量生成→裁切/冻尾对齐→口播/BGM 混音→画面数量、时序、响度、字幕与转写验收；强调生成成功不等于成片合格，含负向画面约束、ffmpeg 与 TTS 故障边界 | 用 AI 生成视频、逐镜生成片段、把分镜生成视频、AI 视频加字幕配音、文生视频合成 MP4、视频响度不够、字幕与画面不一致 | [ai-video-shot-pipeline/SKILL.md](ai-video-shot-pipeline/SKILL.md) |
| warm-editorial-card-mosaic | 完整Skill（v1.0.0，L1 候选） | 暖米白留边、中央卡片阵列和短句排版；提供横竖版起始参数、最小展示尺寸检查及两个原创用例，尚未做成图视觉验收 | 暖底多卡拼贴、人物名录海报、活动阵容图、节目单拼贴 | [warm-editorial-card-mosaic/SKILL.md](warm-editorial-card-mosaic/SKILL.md) |
| absurd-goal-optimization | 完整Skill（v1.1.0，L1） | 妄想目标抬层优化：把「快 20%」改写成旧路径不可达的量级目标（100 倍／砍一半／成本降 90%），逼出架构级方案，再用独立验证把幻觉挡在执行之前。五步流程（写简报四件套 → 探索/验证/实现三分离 → 严控探索不改代码 → 先读原始数据+四档判定+收益口径三拆 → 回传收敛并先扣物理下限）、三项适用判据（有证据／能验证／有权改）、八条反模式与五条 Gotchas；纯文档 SOP 无 scripts；萃取自 hundred-x-prompt 知识包；L1 单案例待验证 | 优化100倍、让提示词有点妄想、砍掉一半代码库、Token成本降90%、流程缩短到1/10、不可能的目标、百倍优化、独立验证、收益口径 | [absurd-goal-optimization/SKILL.md](absurd-goal-optimization/SKILL.md) |
| procedural-explainer-video | 完整Skill（v1.0.0） | 程序化解说视频生产链路：把已校勘的解说词/知识包，用 HTML/CSS/SVG 画面 + Edge TTS 配音 + ffmpeg，做成带字幕的 16:9 解说视频 | 做解说视频、把文章/知识包做成带配音的视频、本地生成视频、不用 AI 视频模型做视频、视频加字幕配音、做知识科普视频 | [procedural-explainer-video/SKILL.md](procedural-explainer-video/SKILL.md) |
| procedural-video-delivery-gate | 完整Skill（v1.1.0，L1） | 程序化渲染成片的交付验收门禁：码率、响度、采样率、抽帧排版四类静默失效检测；渲染成功 ≠ 成片合格 | 渲染成片、出 MP4、把分镜渲染成视频、检查视频能不能发、视频验收、视频体积太大、视频声音太小、响度不够、视频没声音、字幕和画面不一致、画面文字被截断、抽帧检查视频 | [procedural-video-delivery-gate/SKILL.md](procedural-video-delivery-gate/SKILL.md) |
| gate-false-signal-triage | 完整Skill（v1.2.0，L1） | 门禁假信号分诊：报红支线五步（判目录入库性质→独立复算告警真伪→分三类归因→判该修哪一侧→出结论与停手条件）、报绿支线五步（数 SKIP→核子脚本真实文件名→判脚本根目录假设→核状态时序→手动补跑）、污染归因支线四步；默认只读 | 门禁报红、校验器误报、假信号、这些红是真的吗、要不要把这些警告修掉、门禁全绿了吗、审查全 PASS、这个绿灯可信吗、TSSD 是不是抄了我的方案、模型输出是独立创意吗 | [gate-false-signal-triage/SKILL.md](gate-false-signal-triage/SKILL.md) |
| personal-path-productization | 完整Skill（v1.0.0，L1） | 个人路径产品化：把已走通的路径做成可交付产品的五步流程（路径盘点 → 三组翻译 purpose→brand／path→product／priorities→content → 公开表达 → 最小交付 → 90 天在职验证）；含决策树、30 分钟路径盘点表、7 天首周发布清单、最小交付形态表、90 天验证表、7 条 Gotchas 与 7 项安全检查清单；硬约束：不以辞职开局、不承诺收入、引用未核验成功数字须标注；萃取自 Dan Koe 知识包（sc-20261215-dan-koe-one-person-business-wiki）；L1 单信源待验证 | 一人公司、个人定位、最赚钱的赛道是你自己、把自己产品化、不知道卖什么、个人品牌定位、副业做什么、怎么开始做个人产品、path to product、personal niche | [personal-path-productization/SKILL.md](personal-path-productization/SKILL.md) |
| publish-driven-daily-loop | 完整Skill（v1.0.0，L1） | 发布驱动日循环：把「每天发一点、用反馈改一点」落成可跑的日循环（需求三条件筛 → 对标四层拆 → 只补一格技能 → 最小发布 → 反馈三档记账 → 单变量复盘）；含决策树、6 小时/90 分钟双时间盒、三层指标、止损线、六条反模式与 7 项安全检查清单；硬约束：不复述收益承诺、不把「有人骂」当成功、不搬运他人隐私、需资质领域不走半成品先发；萃取自知识包 `six-hour-loop-wiki`（sc-20261215-six-hour-loop-wiki）；L1 单源待验证 | 发布驱动、日循环、每天6小时、搞钱闭环、最小发布、最小可行作品、评论区找需求、对标拆解、反馈闭环、日更没效果、发了没人看、副业怎么起步、一人公司怎么开始 | [publish-driven-daily-loop/SKILL.md](publish-driven-daily-loop/SKILL.md) |
| teaching-game-design-gate | 完整Skill（v1.0.0，L1） | 教学游戏设计与验收门：决策句判定（写不出就退回讲解形态）→ 玩法/画风/题材三轴解耦 → 八维设计评审（第 4 维「知识必要性」一票否决）→ 四条否决项（走流程式教学/免费提示/选择题换皮/不可判定玩法）→ 六类验收检查（含反事实实验与门禁自证必败样本）；纯文档 SOP，无 scripts；萃取自 Game-Anything 知识包；L1 单案例待验证 | 知识点怎么变成玩法、游戏化教学、教学游戏怎么验收、别做成选择题、趣味性怎么判定、上线前检查什么、这个知识点能不能做成游戏 | [teaching-game-design-gate/SKILL.md](teaching-game-design-gate/SKILL.md) |
| human-agent-shared-env | 完整Skill（v1.0.0，L1） | 人机共用训练环境：状态/动作/终止/种子四件套契约 → 双通道（渲染 + JSON Lines/环回 HTTP，共用同一 `reset/step`）→ 训练与留出集分离 → 四档基线（random/greedy/tabular Q/PPO）→ 结果三坐标（版本+种子+任务集）与 20–80% 难度带；纯文档 SOP，无 scripts；萃取自 Game-Anything 知识包；L1 单案例待验证 | 把游戏变成 RL 环境、agent 训练和人工测试同源、人机同规则、Gymnasium 封装、留出关卡怎么评测、基线跑不过随机、训练曲线能说明什么 | [human-agent-shared-env/SKILL.md](human-agent-shared-env/SKILL.md) |
| urgency-order-funnel | 完整Skill（v1.0.0，L1） | 急单漏斗：把「日赚 X」还原成可验证的接单流程——搜急（时间词三筛）→ 定量（触达×回复×成交×客单，第一轮留空客单价）→ 定价（四行报价 + 0.8/1.0/1.3 三档阶梯）→ 定界（本人到场/书面委托/持证经营三问）→ 结算（定金→凭证→信息即删）；含 5 反模式、5 失效条件、8 项安全检查；硬约束：不沿用未标来源的百分比、不承诺收入、无委托无资质不接单 | 急单、接单赚钱、24小时赚1万、加急报价、跑腿代办、报高反而靠谱、副业接单、漏斗转化 | [urgency-order-funnel/SKILL.md](urgency-order-funnel/SKILL.md) |
| pricing-claim-calibration | 完整Skill（v1.0.0，L1） | 定价主张校准：把「愿意多付 X%」类说法降级为假设——拆口径（敏感度/信号/溢价）→ 找反证与同域量级（已知参照 +5.2%）→ 换算带条件的量级带（不产出裸百分比）→ 三档阶梯自测定档；含 5 档判定速查、7 条 Gotchas、8 项安全检查；硬约束：「出处」栏禁止留空，无出处即写「无」并弃用 | 定价主张、愿意多付、溢价多少、价格敏感度下降、加急费定多少、涨价反而好卖、定价证据、百分比没出处 | [pricing-claim-calibration/SKILL.md](pricing-claim-calibration/SKILL.md) |
| skill-restraint-authoring | 完整Skill（v1.0.0，L1） | 克制式 Skill 写法（四模式 写/审/压/测）：触发与拒绝域写进 description → 常驻层只留路由 → 会过期事实外链官方文档 → 版本与失效护栏 → 反反射清单与交付前自检 → 同任务有/无对照验收；含六步模板、7 条反模式、7 条 Gotchas、7 项安全检查清单；纯文档 SOP，writes-state: false，不安装 Skill、不改宿主配置 | 写个Skill、Skill怎么写、审这个Skill、Skill太长、常驻token太大、Skill总是触发不对、怎么让Agent用最新API、Skill评测、有/无对照、SKILL.md怎么设计 | [skill-restraint-authoring/SKILL.md](skill-restraint-authoring/SKILL.md) |
| action-first-triage | 完整Skill（v1.0.0，L1） | 行动优先分诊：三问定性（产出动作数/今天可做/能否撤回）→ 可逆性三分类（可逆立刻做/不可逆先取证/信息不足做小实验）→ 当日可完成的最小动作模板 → 复诊表；含决策树、7 条 Gotchas、7 项安全检查清单与 5 类错误处理；硬约束：不对不可逆决策说「先干起来」、不承诺结果、不编造用户经历；萃取自知识包 `action-first-wiki`（sc-20261215-action-first-wiki）；L1 单信源待验证 | 想太多、内耗、纠结、迟迟不行动、准备型拖延、要不要开始、一动手就犹豫、我是在深度思考还是在拖延 | [action-first-triage/SKILL.md](action-first-triage/SKILL.md) |
| single-leverage-task | 完整Skill（v1.0.0，L1） | 单点复利任务：三条选点判据（可累积/可交付/可计数）→ 单点任务卡（一件事+一个交付物+一个固定时段+一个过程指标）→ 砍单（本周不做清单）→ 90 天三次复盘、每次只调一个变量；含决策树、7 条 Gotchas、7 项安全检查清单与 5 类错误处理；硬约束：不承诺收入或涨粉、不主张少干、不评价工时长；萃取自知识包 `action-first-wiki`；L1 单信源待验证 | 每天两小时、只做一件事、单点突破、高价值小事、极简工作模式、多项目并行、瞎忙没产出、砍掉不重要的事、90 天验证 | [single-leverage-task/SKILL.md](single-leverage-task/SKILL.md) |
| domain-data-ai-arbitrage | 完整Skill（v1.0.0，L1） | 领域数据套利：把行业真实数据与经验接上通用 AI 做成客户愿付费的交付——能力商品化体检 → 数据四道条件（专有/结构化/合法可用/绑定付费）→ 三层阶梯定位（理解/重建/生产）→ 七天小试点（10 客户访谈 + 最小交付）→ 单客户小账与四问检验；含决策树、30 分钟数据资产盘点表、三层定位表、七天验证手册、6 条反模式、7 条 Gotchas 与 7 项安全检查清单；硬约束：不承诺收入、不把演示当能力基线、强监管先确认资质、客户数据先授权脱敏；萃取自知识包 `ai-physical-world-monetization-wiki`（sc-20261215-ai-physical-world-monetization-wiki）；L1 单源待验证 | 领域数据变现、行业数据怎么变现、实体老板 AI 机会、AI 赚钱方向、物理世界推理、我的行业怎么用 AI、传统行业 AI 改造、AI 替代我的生意、数据护城河、GPT-6.3 之后的机会 | [domain-data-ai-arbitrage/SKILL.md](domain-data-ai-arbitrage/SKILL.md) |
| ai-builder-launch-gate | 完整Skill（v1.1.0，L1） | AI 搭建应用上线闸门：把「AI 已做出东西」推进到「别人真能用」——真机基线（三态环境）→ 对外能力（分享/登录/写回）→ 素材与内容（手机有声、逐句时间轴、内容试做）→ 合规长尾（备案五环节并行）→ 上线后复测（发布后实测结案）；含五闸判据表、24 项可勾选清单、微信小程序发布链渠道卡（四步 + 权限四面 + 三个错误码 85094/61040/61039）、决策树、检验标准 7 条、5 条反模式、12 条 Gotchas、8 项安全检查清单与 5 类错误处理；硬约束：不承诺审核通过、不替用户判断平台资质、不把预览通过当验收、不把过审当上线、不把未验证根因写成结论；v1.0.0 萃取自秒悟 Meoo 微信小程序案例束（sc-20261215-meoo-miniprogram-launch-wiki），v1.1.0 渠道卡以发布指南知识包为事实底座；L1 单案例待验证 | AI 做的小程序怎么上线、上线前检查什么、分享按钮灰色、备案要多久、真机预览正常正式版不对、审核通过了但别人搜不到、正式发布按钮在哪、85094、隐私保护指引改不了、换主体会不会丢数据、上线后改 bug、零基础给同事用、上线闸门、AI builder 交付 | [ai-builder-launch-gate/SKILL.md](ai-builder-launch-gate/SKILL.md) |
| dual-channel-miniprogram-parity | 完整Skill（v1.0.0，L1） | 双渠道复刻核验：同一作品从第一渠道复刻到第二渠道（微信↔支付宝/抖音）时的四账分账（代码共享，账号/备案/审核各自独立）→ 最慢那本定排期 → 跨端验收五项 → 18 项上线清单 → 收口口径；含决策树、6 条反模式、6 条 Gotchas 与 10 项安全检查清单；硬约束：不承诺审核通过、不把构建成功当已上线、不把第一端备案套到第二端、不把厂商稿件当操作手册；萃取自秒悟 Meoo 双端小程序知识包（sc-20261215-meoo-dual-miniprogram）；L1 单案例待验证 | 双端、双渠道、支付宝小程序、微信转支付宝、一份代码两端发布、再上一个平台、第二渠道、同一作品多端、双端上线、两端备案 | [dual-channel-miniprogram-parity/SKILL.md](dual-channel-miniprogram-parity/SKILL.md) |
| ai-delivery-team-slimming | 完整Skill（v1.0.0，L1） | AI 交付团队瘦身：把「按工种分段转述」改成「一人一项目负责制」的六步流程——量五段基线 → 并职责（懂业务者主导实现）→ 补三个替代物（对话+预览、截图参考、预览内自测）→ 留上线闸（独立测试集中上线前）→ 单核心模块试点 → 同口径复盘；含四项适用前提、五条反模式、十条 Gotchas、七类错误处理与十五项安全检查；硬约束：不把厂商自述的「120→8 人月」当行业基准或 ROI 承诺、不取消测试、不忽视合规岗位分离、不把平台能力当成效证明；纯文档 SOP，L1 单案例待验证 | 小团队怎么用 AI 缩短交付周期、人月能不能降下来、多岗转述太慢、一个人接复杂系统、一人一项目、测试集中到上线前、要不要去掉专职设计师 | [ai-delivery-team-slimming/SKILL.md](ai-delivery-team-slimming/SKILL.md) |
| vendor-case-claim-audit | 完整Skill（v1.0.0，L1） | 厂商案例成效数字审计与迁移提取：读厂商客户案例/白皮书时的五步流程——锁页面事实 → 作者主张逐条编号分层 → 平台能力与成效分开印证 → 成效数字口径/来源/对齐三查（缺独立出处则 `flagged`、不接盘）→ 剥离平台前提提取可迁移做法；含结论四级、5 条反模式、8 条 Gotchas、7 类错误处理与 13 项安全检查；硬约束：不把厂商自述数字当独立证实、不拿能力文档当成效证明、不删改限定语、不编造数字；萃取自秒悟 Meoo 软件交付案例（46 事实 / 18 项 P0 核验 10✅7⚠️1❌ / `status: flagged`）；纯文档 SOP，L1 单案例待验证 | 成效数字可信吗、120 人月到 8 人月能不能当基准、厂商白皮书 ROI 怎么核、读客户案例要剥离什么、案例做法能不能照搬、营销数字能不能引用 | [vendor-case-claim-audit/SKILL.md](vendor-case-claim-audit/SKILL.md) |
| non-github-dist-packaging | 完整Skill（v1.0.0，L1） | 非 GitHub 分发包构建与自动发布：按 AI 宿主形态分档（`starter` 桌面 AI 工具标准包 ~1 MB + `prompt-pack` 网页聊天框提示词合集 ~45 KB）→ 基于 `git ls-files` 白名单与二进制/私域黑名单预览（`--dry-run`）→ 动态重写离线自洽入口并确定性打包 → 临时目录解压全量验真（SHA256 + 0 断链 + 同源 `README.md`）→ 共享分支子模块先推与双远端打 `dist-v*` tag 发布回读；封装 `build-dist-package.py` + `dist-profiles.toml` + `dist-release.yml` + 20 项单测；萃取自 `sc-20261216-non-github-dist-retro`（L1 单案例待验证） | 给不会用 GitHub 的人分发项目、离线打包脚本、打包成 ZIP 给小白用、网页 AI 提示词包、starter 包、prompt-pack、打分发 tag 发 Release、发版包为什么太大 | [non-github-dist-packaging/SKILL.md](non-github-dist-packaging/SKILL.md) |
| ai-field-inspection-closed-loop | 完整Skill（v1.0.0，L1） | 现场巡检 AI 闭环：把微信群式隐患反馈改造成可追踪闭环的六步流程——列三痛点（写不规范/依据难查/进度易丢）→ 切专项模块与判定要点 → 条款锚定（无条款不出结论、条款号人工回核）→ 四道防线（置信度可见/一键纠偏/防幻觉开关/人工审核闸前置）→ 五步留痕（下发→签收→整改→验收→销号）→ 三类指标复盘（存量/闭环率/复发）；含适用性四问、5 条反模式、9 条 Gotchas、7 类错误处理与 22 项安全检查清单；硬约束：不把单例置信度当准确率、不把厂商自述的试用数字当行业基准、不让 AI 直接下发整改单、不照搬 21 个专项模块、不把 7.7% 闭环率当失败证据；纯文档 SOP，L1 单案例待验证 | 群里发照片反馈隐患怎么闭环、巡检记录写不规范、AI 识别隐患防它乱编规范、法规条款挂到 AI 结论、整改销号台账、一线员工自己搭巡检小程序、7.7% 闭环率是不是没用 | [ai-field-inspection-closed-loop/SKILL.md](ai-field-inspection-closed-loop/SKILL.md) |
| vibe-video-prompt-design | 完整Skill（v1.0.0，L1） | Vibe 视频提示词设计：把知识点做成 AI 代码动画短片的六步流程——定形态与规格 → 选输入档位（主题/参考/素材）→ 组装五段分镜契约提示词（角色与目标/规格与交付/视觉与镜头/分镜时间轴/工程与验收）→ 绑定模板变量 {{字段}}（缺失先问/不泄露占位符/只换内容）→ 局部迭代 → 八项验收与成本/授权收口；含决策树、5 条反模式、10 条 Gotchas、7 类错误处理与 14 项安全检查清单；硬约束：不把示例成本 0.66 元/秒当基准、不把提示词交付要求当平台承诺、不转贴带 auth_key 的链接、不把「极致模式」写成官方功能、不把已截止活动当现行活动、不编造未实跑效果；纯文档 SOP，L1 单案例待验证 | 把知识点做成视频、AI 做知识短片、知识类 Vibe 视频、分镜提示词怎么写、AI 生成科普动画、产品演示短片批量换产品、片头片尾 Logo 落版、AI 视频怎么验收、0.66 元每秒能不能当预算 | [vibe-video-prompt-design/SKILL.md](vibe-video-prompt-design/SKILL.md) |
| ai-workflow-first-run | 完整Skill（v1.0.0，L1） | AI 工作流首跑：把一件重复工作第一次交给 AI 的四步两闸流程——算三笔账（时间/经验/机会）→ 写业务问题卡（岗位/输入/交付对象/检查点/边界）→ 按四类活分诊选工具（同名先查归属）→ 带脱敏资料首跑并记检查点 → 复跑行动计划；闸一五维验收（价值/落地/效果/复用/合规）、闸二跑三次才算数（含至少一次非原负责人复跑）；含决策树、4 条适用前提、5 条反模式、10 条 Gotchas、9 类错误处理与 15 项安全检查；硬约束：不先选工具再找活、不用未授权或未脱敏资料、不把单次现场成功当方法成立、不在检查点缺失时让流程上线、不把活动招募承诺当效果证明；纯文档 SOP，L1 单案例待验证 | 买了 AI 工具没人用、培训听完回工位还是老办法、怎么把重复工作第一次交给 AI、内部 AI 提效工作坊怎么设计、业务问题卡怎么写、复跑行动计划怎么写、跑通一次算不算落地、五维验收怎么打分、跑三次才算数 | [ai-workflow-first-run/SKILL.md](ai-workflow-first-run/SKILL.md) |
| online-exhibition-design | 完整Skill（v1.0.0，L1） | 线上展厅交互设计：把地方文化/非遗/校史素材做成可逛可听可互动网页的六步流程——定主题与受众/设备 → 素材职责盘点（全景/局部图/短视频/录音各管什么）→ 三层导览（路线/内容/进度）→ 选 1 个主交互构件（场景导航/流程模拟/趣味测试/可拆声部）→ 排后续入口（认知→测试→行动）→ 试玩与 12 项验收；含决策树、5 条反模式、10 条 Gotchas、8 类错误处理与 14 项安全检查；硬约束：不把源文 36 人/26 件等单源数字当基准、不把已 404 的云上茶席描述写成实测、不把未授权音频/照片当素材、不把「可听」做成加背景音乐、不编造访问量/转化/教学效果、不把已截止抽奖当现行活动；纯文档 SOP（无 scripts），L1 单案例待验证 | 把地方文化/非遗/校史做成线上展厅、照片文字录音做成可逛能互动的网页、线上展厅怎么设计交互、让展览可听可互动、信息可视化作业/课赛结合、交互式展项怎么排、声部怎么拆 | [online-exhibition-design/SKILL.md](online-exhibition-design/SKILL.md) |
| book-to-interactive-reading | 完整Skill（v1.0.0，L1） | 图书转互动阅读：把静态图书做成「可听可看可玩」数字阅读的七步流程——定书型与最小内容单元（绘本按页、名著按章）→ 列素材清单（绘本每页无声视频+独立童声旁白 / 名著章节正文+配图+朗读）→ 同源挂三层（听读/知识卡/小游戏回指原书页）→ 生成素材并登记到内容 ID → 预览前完整性检查出缺项清单 → 预览三查（画面↔台词、旁白可播、题目有据）→ 固定体验壳只换内容；含适用性四问、5 条反模式、8 条 Gotchas、7 类错误处理与 20 项安全检查清单；硬约束：不把 PDF 直接转翻页网页、不挂脱节外挂小游戏、不跳过缺项检查直接预览、不每本重做界面、不引用无出处的效果/成本/耗时；纯文档 SOP，L1 单案例待验证 | 绘本做成互动阅读网站、PDF 图书变成有声绘本、听故事+知识卡+小游戏、同类图书复用阅读模板、旁白和画面对不上、图书数字样书制作、预览发现某页没声音 | [book-to-interactive-reading/SKILL.md](book-to-interactive-reading/SKILL.md) |
| launch-announcement-triage | 完整Skill（v1.0.0，L1） | 厂商发布公告分层核验（发布公告三验）：把一篇短公告转成可核验入口教程的五步流程——锁源与体量 → 逐图读图（模型清单/档位标签/默认参数/示例对话）→ 验更新日志 → 验产品页三查（模型页/入口页/定价页）→ 验缺口与时效并分层引用；含结论四级、5 条反模式、8 条 Gotchas、7 类错误处理与 13 项安全检查清单；硬约束：不把公告宣称当规格承诺、不用档位标签或旧模型价格反推价格、活动过期必标已过期、量化上限按「双文档一致/单文档」分层、官方印证≠第三方实测；萃取自秒悟 Meoo 接入 HappyWan 公告（27 事实 / 19 项 P0 核验 11✅6⚠️2❌ / `status: flagged`）；纯文档 SOP，L1 单案例待验证 | 这篇新模型/新功能公告能信吗、新功能到底上了没、最长45秒/最多70个参考能不能引用、公告配图模型档位是什么意思、现在价格多少、转发抽奖还能参加吗、厂商发布公告怎么核、模型页没收录算上线了吗 | [launch-announcement-triage/SKILL.md](launch-announcement-triage/SKILL.md) |
| generative-art-prompt-design | 完整Skill（v1.0.0，L1） | 生成艺术动画提示词契约：让 AI 用代码做出可验收的数字艺术动画的六步流程——三问定输入（提示词/参考图/参考视频）→ 开篇三件事（有什么/怎么动/碰一下）→ 填七段骨架（目标运行/视觉图层/系统相变/时序物理/元素事件/交互例外/工程验收）→ 锁可复现三件套（固定步长/固定种子/?t 定位定格）与参数常量 → 立零 UI 禁令与 ×→✓ 避坑清单 → 写可执行验收断言（按时刻/按阶段，两视口与 DPR）；含适用性四问、5 条反模式、8 条 Gotchas、8 类错误处理与 18 项安全检查清单；硬约束：不把源文当实测、不把「极致模式」当官方功能、不把「数字艺术动画=p5.js 动画」当定义、不把提示词要求当平台承诺、不复制源文图片与未授权参考素材、不引用已过期活动、不把单件作品参数当通用配置；萃取自 miaowu-digital-art-guide（44 事实 / 18 项 P0 核验 14✅4⚠️0❌ / `status: draft`）；纯文档 SOP，L1 单案例待验证 | 做一个数字艺术动画、用提示词让 AI 做生成艺术、p5.js 动画提示词怎么写、给参考图让 AI 做动效、把参考视频复刻成网页动画、生成艺术作品怎么验收、纯视觉零 UI 的作品怎么写 | [generative-art-prompt-design/SKILL.md](generative-art-prompt-design/SKILL.md) |
| xiaohongshu-minitool-publish | 完整Skill（v1.0.0，L1） | 小红书小工具发布与活动参赛：在 Meoo 做「小红书小工具」→ 绑定小红书账号并完善发布信息（14字/图标1:1/封面3:4/权限）→ 扫码真机预览 → 送审并跟审核五态 → 审核通过后发笔记真实挂载 → 按当前活动条款核对有效参赛、时间倒排与授权边界；含样本条款速查、7 条反模式、10 条 Gotchas、8 类错误处理与 15 项安全检查；硬约束：不把送审当已发布、不把截图/正文链接当挂载、不把转发抽奖当参赛、不承诺获奖或收益、不照搬过期话题与截止日、不忽视投稿即授权二次传播；萃取自 miaowu-treasure-tool-awards（54 事实 / 24 项 P0 核验 10✅14⚠️0❌ / `status: stable`）；纯文档 SOP，L1 单案例待验证 | 小红书小工具怎么发布、Meoo 小工具绑定小红书账号、审核未通过怎么办、Meoo 宝藏小工具大赏怎么参加、话题标签和@Meoo、笔记怎么挂载小工具、双奖项能不能同时拿、换名换封面算不算新工具 | [xiaohongshu-minitool-publish/SKILL.md](xiaohongshu-minitool-publish/SKILL.md) |
| xiaohongshu-minitool-capability-gate | 完整Skill（v1.0.0，L1） | 小红书小工具宿主能力闸：动手前核对五道运行边界——运行形态（受限沙箱纯 Web 应用）→ 资源打包（禁外网/CDN，资源全入包）→ 宿主能力（window.xhs.miniTool / window.xhs.AI 清单、客户端最低版本、权限、逐级判空）→ AI 配额与审核（内测每人每天 100 次、仅非流式、AI_QUOTA_EXCEEDED / AI_CONTENT_BLOCKED）→ 生命周期（模型/接口下线公告与更新重发）；含 5 条反模式、10 条 Gotchas、8 类错误处理与 15 项安全检查；硬约束：不凭提示词判可行性、不假设完整浏览器/Node、不依赖外链或未列出 API、不把内测配额当承诺；宿主边界取自小红书小工具开发者文档（取证 2026-12-16）；纯文档 SOP，L1 单案例待验证 | 小红书小工具是纯 Web 吗、小工具能不能请求外网、window.xhs 有哪些能力、小工具 AI 每天能调几次、模型下线怎么更新、小工具能不能做 | [xiaohongshu-minitool-capability-gate/SKILL.md](xiaohongshu-minitool-capability-gate/SKILL.md) |
| remix-video-prompt-design | 完整Skill（v1.0.0，L1） | 二创短视频提示词设计：把自家 IP 二创热门视频做成「参考四件套有分工、动作有时间轴、变形有负面清单」的提示词契约——定范式与规格（跟跳/换装 vs 动作模仿/转场）→ 备参考（角色图/参考视频/背景图/音轨）→ 写五段骨架（角色与目标/参考绑定/外观与四防/分时段脚本/光影声音与规格）→ 标签化绑定参考 → 单变量叠加迭代 → 验收、成本与授权收口；含决策树、5 条反模式、10 条 Gotchas、7 类错误处理与 14 项安全检查；硬约束：不把「爆火」当效果承诺、不编造单条成本/成功率、不照抄错别字与同段冲突条款、不把过期活动当现行、不把提示词要求当平台承诺、只用自有或已授权素材；纯文档 SOP，L1 单案例待验证 | 用 IP 二创热门短视频、动作跟跳怎么做、卡点换装提示词、动作模仿转场视频、参考图+参考视频生成、全能参考怎么写提示词、角色总变形穿模、分时段提示词怎么写 | [remix-video-prompt-design/SKILL.md](remix-video-prompt-design/SKILL.md) |
| web-app-package-handoff | 完整Skill（v1.0.0） | 当用户要把已有的 Web 应用/原型打包成静态 ZIP 交给宿主平台（小红书小工具、小程序 H5 壳、插件市场等）上传送审… | web-app-package-handoff | [web-app-package-handoff/SKILL.md](web-app-package-handoff/SKILL.md) |
| content-binding-prompt-template | 完整Skill（v1.0.0，L1） | 内容绑定提示词模板：把一份长提示词拆成「稳定规格层 + 可变内容层」的六步流程——判适用（复用≥2 且结构稳定）→ 冻结稳定层（规格/分镜/视觉与声音/交付/验收）→ 抽可变层为 {{字段名}} 并按 6 组归类 → 写 5 条绑定规则（同名取值/递归展开/全局一致/不泄露/缺失先问）→ 建并填同名内容文档 → 双文件交付与验收（搜 {{ 零残留、规格未改写、字段对账、授权与版本）；含决策树、6 条检验标准、5 条反模式、8 条 Gotchas、7 类错误处理与 14 项安全检查清单；硬约束：不把规格写进字段层、不让占位符泄露、缺失/循环引用先问不猜测、不把提示词要求写成平台承诺、素材须有权使用、未实跑不保证效果；萃取自 OKF 知识包 miaowu-vibe-video-playbook（64 条事实 / 20 项 P0 核验 15✅3⚠️2❌，flagged）；纯文档 SOP，L1 单案例待验证 | 同一套提示词批量换产品、模板字段怎么绑定、{{字段名}} 泄露、固定提示词与内容文档、内容绑定模板 | [content-binding-prompt-template/SKILL.md](content-binding-prompt-template/SKILL.md) |
| local-first-context-vault | 完整Skill（v1.0.0，L1） | 本地优先上下文基座搭建：把「让所有 AI 懂我」拆成七步可验收流程——定真源与形态（本地纯 Markdown 单真源 + 下三层先行）→ 七个一级空间与读写边界 → 三类资产与六类同构卡片 → 归属四分法/逐字原话锁/隐私三级三把锁 → G1–G8 门禁与 2 分钟人审闸 → 跨宿主调用契约（启动顺序 + 3 行全局路由 + 引用回执）→ 三阶喂料 + A/B 六维验收 + 每周体检；含决策树、7 条检验标准、5 条反模式、10 条 Gotchas、8 类错误处理与 15 项安全检查；硬约束：不把作者自述成效当基准、不把路线图自动采集当开箱功能、不以提示词自觉代替字段与门禁、不绕过人审直写核心区、不把他人的观点写进核心认知；萃取自 OKF 知识包 brainos-second-brain（57 事实 / 20 项 P0 核验 9✅10⚠️1❌ / flagged）；纯文档 SOP，L1 单案例待验证 | 搭第二大脑、个人上下文基座、AI 总忘事、换 AI 就失忆、知识库越存越乱、AI 把别人观点写成我的、AI 摘要冒充原话、多个 AI 共享背景口径、旧笔记迁移新库 | [local-first-context-vault/SKILL.md](local-first-context-vault/SKILL.md) |
| service-order-digitization | 完整Skill（v1.0.0，L1） | 服务接单线上化：把靠微信群/邮件/表格接单的服务业务搬上线——六步流程：选一张真实订单画清规则 → 客户/审核后台/执行人三端同单 → 变更在订单内确认并自动生成范围确认单 → 公开脱敏案例库信任前置 → 改字段真实订单三端对账 + 开发/预发布/正式三环境 → 先跑通接单派单主链再按访问数据补字段与引导；含决策树、7 条检验标准、5 条反模式、10 条 Gotchas、8 类错误处理与 15 项安全检查；硬约束：不把厂商客户案例当效果证明、不把源文单源业务数字当行业基准、不承诺线上化必然省时、公开案例先脱敏、金额/合同类变更需人工审批；萃取自 OKF 知识包 miaowu-piaomiao-test-platform-case（43 事实 / 18 项 P0 核验 5✅12⚠️1❌ / flagged）；纯文档 SOP，L1 单案例待验证 | 微信群接单太乱、客户需求说不清楚、订单流程搬到线上、把接单搬上线、三端角色订单平台、测试范围确认单、改字段回归、服务接单线上化、用 Meoo 搭订单平台、客户下单到交付全流程线上化 | [service-order-digitization/SKILL.md](service-order-digitization/SKILL.md) |
| code-to-video-route-gate | 完整Skill（v1.0.0，L1） | 代码渲染视频路线判定：做 AI 视频前先判路线（代码渲染 / 视频模型 / 剪映插件 / 漫剧插件），再写可验收的时间分段提示词契约——六步流程：三问定路线 → 选渲染栈与备真实页面/截图/录屏 → 填六件套（目标一句话/真实素材/品牌保真/分层控制/时间轴/禁止项+交付规格）→ 模型初筛（公开样片三件事 + 鹈鹕骑车 SVG 5 秒循环测试）→ 单点迭代（一次只改一幕/给秒数/写禁止；HTML/CSS/SVG 优先、Shader 只做局部）→ 多平台拆版本与可编辑交付（独立命名/独立轨道/竖屏重新取景 + 授权积分确认）；含决策树、7 条检验标准、5 条反模式、8 条 Gotchas、8 类错误处理与 15 项安全检查；硬约束：不把厂商官方教程当效果保证、不把插件功能清单当现状事实（源文单源）、不引用未核验热度数字、未实跑不宣称效果、先确认授权与积分再生成；萃取自 OKF 知识包 trae-code-to-video（59 事实 / 25 项 P0 核验 17✅8⚠️0❌ / draft）；纯文档 SOP，L1 单案例待验证 | Code-to-Video、代码生成视频、用 TRAE 生成视频、产品介绍片、30 秒产品视频、Remotion、HyperFrames、鹈鹕骑车测试、一素材多平台竖屏、剪映插件、漫剧创作工具 | [code-to-video-route-gate/SKILL.md](code-to-video-route-gate/SKILL.md) |

### 工作流门面（21个）

| Skill名称 | 类型 | 功能描述 | 核心触发词 | SKILL.md路径 |
|-----------|------|---------|-----------|-------------|
| source-code-to-okf-wiki | 工作流门面 | 源码阅读→OKF Wiki 生成（R→I→E→V→C 五阶段，信源先行、分批生成、Grep级API验证，杜绝虚构API） | 源码学习、读源码、源码阅读、生成Wiki、OKF Wiki、源码转文档、深度学一个库 | [source-code-to-okf-wiki/SKILL.md](source-code-to-okf-wiki/SKILL.md) |
| blog-article-to-okf-wiki | 工作流门面 | 博文/资讯文章→OKF 知识包转化（七阶段：敏感度预检→骨架两问→归属决策树→F编号事实+P0核验勘误四清单→三层拆分→信源先生成→对抗审查），13篇实战验证 | 博文转化、公众号文章、微信文章、转知识包、OKF bundle、OKF wiki、文章转文档、资讯转知识库 | [blog-article-to-okf-wiki/SKILL.md](blog-article-to-okf-wiki/SKILL.md) |
| scanned-book-to-okf-wiki | 工作流门面（v2.0.0，L2 双案例验证） | 扫描版版权书籍→OKF Wiki 教程转化（六工序：route决策前置→文本层可信度判定（覆盖纯图像与扫描图+噪声OCR混合型）+逐章通读页码映射→深度摘要→原创改写（含主张分层）→合规声明契约化（含计数口径）→V审查实证对账（含中间摘要回图核验））；案例1财商寓言、案例2《魔力》练习册 | 扫描版书籍转教程、书转Wiki、摘要替代转录、扫描版版权材料、书转知识包、混合型PDF | [scanned-book-to-okf-wiki/SKILL.md](scanned-book-to-okf-wiki/SKILL.md) |
| ⭐ role-model-methodology | 工作流门面（v1.1.0） | 榜样人物方法论萃取与正面解读（四级事实分层 A权威/B百科/C转述/D推断 → 三框架诊断 → 证据桥接审查（时间线核对 + ★~★★★★★五档强度）→ 六步解读法 → 23条交付门禁）；含伦理四条约束（创伤不是教材/他人不是论据/隐私不评判/幸存者偏差前置）；案例：2026-10-03 三人榜样知识包（陶行知/游本昌/胡歌，61文档/254条四级事实/3框架） | 榜样学习、人物解读、正面解读师、名人方法论、人物关联洞察、榜样学习路径、终身学习者、怎么学名人、人物知识包、向谁学习、以某人为榜样 | [role-model-methodology/SKILL.md](role-model-methodology/SKILL.md) |
| mindfulness-positivity | 工作流门面（v1.0.0） | 正念 vs 正面（积极心态）概念辨析与整合：四场景决策树（概念问答/内容产出/自我调节方案/知识包沉淀）+ 七维度辨析框架 + 「先接纳后重构」四步整合法 + 心理健康安全边界（不诊断/不替代治疗/危机转介/证据分级）；L2 知识底座 sc-20261003-mindfulness-positivity（22事实/3洞察/1模式） | 正念、正面、积极心态、正能量、mindfulness、positive thinking、习得性乐观、有毒正能量、toxic positivity、先接纳后重构、正念和积极有什么区别 | [mindfulness-positivity/SKILL.md](mindfulness-positivity/SKILL.md) |
| dao-san-triads | 工作流门面（v1.0.0） | 「三」之本体论与三元组诊断：六类「三」解释谱系（和气/天地人/一+天地/模式/三合生物/本体显现）+ **第五义「三=关系位」统一模型** + 奥古斯丁三分法与最强反驳 + 时态检验诊断法 + 两组行动三元组四元关联 + **七条可当场判定的生存指南**（≤1200字）+ 「三之位」可迁移模式（5反模式/3问检验/L1-draft）+ 《老子》版本纪律（甲乙本/今本/楚简本不得混称）；L2 知识底座 sc-20261003-dao-san-yuan（50事实/4洞察/1模式/9条审查） | 三生万物、道生一、二生三、三之位、三元组、过去现在未来、时间三分、奥古斯丁三分法、一分为三、真问题真需求真目标、品质技能身份、生存指南、行动准则、极简原则、二选一怎么办、自我诊断、古典哲学概念 | [dao-san-triads/SKILL.md](dao-san-triads/SKILL.md) |
| persona-brand-positioning | 工作流门面（v1.0.0） | 人格化品牌定位诊断：画层级图（品牌→子模块→子频道，避免子模块被当成品类招牌）→ 理解命名哲学三层（哲学/美学/人格）→ 补桥不改名（靠简介与页面内容承接搜索权重）→ 三环闭环按人→学→钱顺序建；含 6 条反模式、9 项安全检查清单、6 条无报错码隐性陷阱（Gotchas）、预览确认与幂等复用机制；L2 知识底座 sc-20261026-daode-masterxiong（26事实/3洞察/1模式/9行动项） | 品牌定位诊断、优化小程序简介、品牌名怎么取、人格化IP、搜索权重、简介怎么写、品牌名要不要加品类词、子站命名 | [persona-brand-positioning/SKILL.md](persona-brand-positioning/SKILL.md) |
| private-encrypted-pdf-to-okf-wiki | 工作流门面（v1.0.0，L1） | 加密私域 PDF→OKF 知识包（七工序：S0 凭据隔离→S1 解密与文本层可信度判定→S2 结构决策（少页材料按概念维度拆分）→S3 主张五类分层→S4 原创改写与数学反解→S5 口径先行计数与声明契约化→S6 V审查与机械对账）；含 G1-G4 质量门、8 条 Gotchas、9 项安全清单与与 scanned-book-to-okf-wiki 的分工边界；L2 底座为同主题里程碑复盘报告 | 加密PDF转Wiki、密码PDF转知识包、私域材料转教程、课程讲义转OKF、内部培训材料转Wiki、加密文档转知识包 | [private-encrypted-pdf-to-okf-wiki/SKILL.md](private-encrypted-pdf-to-okf-wiki/SKILL.md) |
| life-dimensions | 工作流门面（v1.0.0） | 生命概念分析门面：当用户询问「什么是生命」「生命是什么」「生命维度」「生命定义」「生命到底算什么」「生命的意义」… | 什么是生命、生命是什么、生命维度、生命定义、生命到底算什么、生命的意义 | [life-dimensions/SKILL.md](life-dimensions/SKILL.md) |
| wechat-public-okf | 工作流门面 | 将微信公众号、技术博客或公开资讯文章转化为可溯源的 OKF Wiki 教程 | wechat-public-okf | [wechat-public-okf/SKILL.md](wechat-public-okf/SKILL.md) |
| agent-task-handoff | 工作流门面（v1.3.0） | AI 委托编排（五模式串链：P1 底座先行定路线 → P2 只讲不改建地图 → P3 四要素任务书 → P5 截图成本裁剪 → P4 分链排障；另含 E1~E4 补充卡：四问成技/证据先行/单产出拆分/双闸门；洞察→判据映射、任务书模板、步数台账、排障工作表、8 条 Gotchas；L1 门面 + L2 九篇模式文档） | 交给 AI 做、写个任务书、有外部副作用的委托、Agent 说做了却没生效、越跑越贵、第一次让 AI 读陌生项目、多 Agent 拆分、不可逆动作确认 | [agent-task-handoff/SKILL.md](agent-task-handoff/SKILL.md) |
| sandbox-contract-surface-design | 工作流门面（v1.0.0） | 为自带 SDK 的沙箱/插件宿主/代码执行器设计并评审契约面：隔离单位锚定、跨进程协议形状冻结、能力协商与 generation 抬代、不可信侧单一导出子树、凭据注入、兼容方向逐条枚举 | 设计沙箱产品、多语言 SDK 协议怎么版本化、协议形状冻结、generation 抬代、快照测试保形状、凭据不能进沙箱 | [sandbox-contract-surface-design/SKILL.md](sandbox-contract-surface-design/SKILL.md) |
| training-chain-backfill | 工作流门面（v1.0.0） | 推理样例补训练链：三件套审计（权重/训练入口/评估产物）→ 分层定界（决策层去 torch）→ 数据层（YOLO 检测集 + detector-in-the-loop ROI 分类集）→ 权重包契约（meta 记录 arch/backend/preprocess）→ 两段训练 → 真权重评估（一对一匹配 + 成本矩阵联合标定 + 归因）；含 11 项安全清单与 10 条 Gotchas；L1 单案例待验证 | 补齐训练链路、没有训练脚本、提供已训练模型、权重导出、detector-in-the-loop 分类训练、级联真权重评估 | [training-chain-backfill/SKILL.md](training-chain-backfill/SKILL.md) |
| atomic-commit-mixed-file-split | 工作流门面（v1.0.0） | 混合关注点单文件原子拆分：用工作树终态加确定性替换构造只含单一关注点的中间态，逐次验证 diff 后分别提交，替代交互式 add -p；再按嵌套仓到父仓顺序推送，用 ls-remote 与 ls-tree 校验远端提交与 gitlink | 一个文件里混了两类改动、拆成两个原子提交、git add -p 不好用、拆提交、分层推送、远端指针校验 | [atomic-commit-mixed-file-split/SKILL.md](atomic-commit-mixed-file-split/SKILL.md) |
| chat-session-evidence-audit | 工作流门面（v1.5.0） | 会话取证审计：只读解析来源会话定位 messages/tools，区分历史授权与当前权限，按时序核对推荐前提与 Skill/工具属性断言，分别记录方案提出、要求细化、明确确认、产物交付与效果验证，标注窗口与截断边界 | 读取来源会话、核实推荐依据、会话取证、别臆造未读内容、推荐是否过时、read_chat_session 输出截断 | [chat-session-evidence-audit/SKILL.md](chat-session-evidence-audit/SKILL.md) |
| shared-index-atomic-extension | 工作流门面（v1.0.0） | 共享索引下的原子化增量拓展与门禁自洽：动笔前枚举全部索引投影面，用现跑脚本而非摘要取计数，把新文档登记进最近一级 toctree，提交前跑门禁并处理并行会话抢占 | 给这个知识包加一篇文档、新增一章后要不要改索引、toctree 里要不要登记、总索引计数对不上、提交前门禁红了、并行会话把我的索引改了 | [shared-index-atomic-extension/SKILL.md](shared-index-atomic-extension/SKILL.md) |
| skill-package-verification-gates | 工作流门面（v1.0.0） | Skill 包验收链：质量门 100/100、链接门显式加 --check-frontmatter-paths、检查 UTF-8/BOM 与 __pycache__、解析 evals JSON；登记面被占用时只交付包体 | Skill 写完了可以交付吗、质量门 95 分、链接门过了吗、登记延后、验证 Skill 包、验收这个 Skill | [skill-package-verification-gates/SKILL.md](skill-package-verification-gates/SKILL.md) |
| skill-quality-baseline-check | 工作流门面（v1.0.0） | Skill 质量基线取证：写入前用质量门做只读基线、拆解失分构成并预测写入后分数，写入后再以满分阈值复验；只做基线与取证，不负责返工与登记 | 更新 Skill、核对格式与质量分、85 或 95 分怎么构成、quick_validate 还是 check-skill-quality、准备宣称已通过质量门 | [skill-quality-baseline-check/SKILL.md](skill-quality-baseline-check/SKILL.md) |
| skill-target-root-switch-replan | 工作流门面（v1.1.0） | Skill 目标根切换重规划：在新根跨根查重、重读该根 frontmatter 与登记约定、按四项契约差异重算字段与门禁口径、列出被作废的已批准条目、核对旧根未被写入，并在新根重跑格式/链接/质量门 | 要写入 .agents/skills、迁入 .agents/skills、改到主权区、目标目录换成、不要写用户级目录、方案批了但目录变了、哪些已批准条目作废 | [skill-target-root-switch-replan/SKILL.md](skill-target-root-switch-replan/SKILL.md) |
| ambition-ladder-scoping | 工作流门面（v1.0.0，L1） | 野心阶梯定级与约束分流：倍数探针（2×/5×/10×/100×）→ 四层墙断裂点判定（工具/协作/验证/决策）→ 约束三分类（真约束/继承约束/验证缺口）→ 交接四件套（目标/护栏/完成定义/验收）；含 8 项安全清单与 9 条 Gotchas | 我们卡在哪、为什么 AI 用了却没快多少、排期怎么砍一半、估算除以30、目标该定多大、该不该跳级、瓶颈是验证还是决策 | [ambition-ladder-scoping/SKILL.md](ambition-ladder-scoping/SKILL.md) |
| agent-delivery-stop-loss | 工作流门面（v1.0.0，L1） | Agent 交付验证与止损：四层验证审计（自动拒绝/安全暴露/真实信号/规格先行）→ 三信号基线（回滚率/拍板耗时/按时止损率）→ 止损四件套（指标前置/终止日/影响面开关/署名）→ 越权墙分层 → `IMPOSSIBLE.md` 四条运维规则；含 8 项安全清单与 10 条 Gotchas | AI 产的东西不敢上线、回滚率是多少、该不该继续加零、功能砍不掉、没人审得过来、怎么给实验设止损、不可能清单 | [agent-delivery-stop-loss/SKILL.md](agent-delivery-stop-loss/SKILL.md) |

### Trae 内置工作流 Skill（2个，来自 external/doutops）

| Skill名称 | 类型 | 功能描述 | 核心触发词 | SKILL.md路径 |
|-----------|------|---------|-----------|-------------|
| TRAE-plan-mode | 内置工作流 | 有界仓库变更的规划-批准-执行工作流（单一实施计划+一次批准门，批准前禁写），计划落盘 `.trae/documents/` | 规划、实施计划、plan mode、计划批准、先规划后执行、有界变更 | [TRAE-plan-mode/SKILL.md](TRAE-plan-mode/SKILL.md) |
| TRAE-spec-mode | 内置工作流 | 复杂变更端到端规范工作流（Specify→Plan→Approve→Implement→Review 五阶段，spec/tasks/review 三产物落盘 `.trae/specs/`，rule/rubric 验收词汇+独立 Review 门，支持中断恢复） | 规范模式、spec mode、需求澄清、验收标准、任务队列、独立审查、恢复中断工作流 | [TRAE-spec-mode/SKILL.md](TRAE-spec-mode/SKILL.md) |

> 两者互为选型路由：有界变更→plan，复杂/高影响/跨会话→spec。派生自 Trae 内置 doutops skill（`external/` 非 git 目录），已适配为中文五要素版，source 字段记录原始路径；Trae 同步覆盖后以本仓库版本为准。

### 内置镜像 Skill（21个，来自 Trae IDE builtin 镜像）

Trae IDE 内置通用技能镜像入库（扁平去重取最全版，2026-09-03 导入）。来源目录 external/dao/xinzo/.trae-cn/builtin/{work,global,design,code}，每个 SKILL.md 的 frontmatter `source` 字段标注原始路径；镜像保留技能包原貌（含 LICENSE/scripts/assets），不随 Trae 同步改写。导入清单见 .trae/specs/workspace-governance/import-builtin-skills/migration-manifest.md。

skill-creator 为 2026-10-24 刷新整合版（正文取 builtin scope 默认版，eval 工具链与 bundled 资源取用户级全量技能包）；其余内置镜像技能保持原貌。

**work 家族：办公文档（8个）**

| 技能名 | 来源家族 | 功能描述 | SKILL.md路径 |
|--------|---------|---------|-------------|
| doc-writing-guide | work（办公文档） | 文档/内容写作主技能（PRD、技术提案、研究报告、竞品分析、手册等），管理意图解读、体裁格式选择、写作风格校准、内容结构编排与子场景路由 | [SKILL.md](doc-writing-guide/SKILL.md) |
| docx | work（办公文档） | .docx 专业文档创建/编辑/分析：修订追踪（tracked changes）、批注、格式保留与文本提取 | [SKILL.md](docx/SKILL.md) |
| html-deck | work（办公文档） | 从零创建动画丰富的 HTML 演示文稿（自包含单 HTML 文件、多端像素级一致）；用户说 PPT/ppt 时路由至 pptx，交付物恒为 HTML | [SKILL.md](html-deck/SKILL.md) |
| html-report | work（办公文档） | 创建除幻灯片外的任意自包含 HTML 交付物：研究报告、白皮书、PRD、仪表盘、作品集、简历、邮件模板、数据可视化等，零外部依赖 | [SKILL.md](html-report/SKILL.md) |
| pdf | work（办公文档） | PDF 综合处理工具包：提取文本与表格、创建新 PDF、合并/拆分文档、表单处理，支撑规模化程序化处理与分析 | [SKILL.md](pdf/SKILL.md) |
| pptx | work（办公文档） | .pptx 演示文稿创建、编辑与分析：新建、内容修改、版式调整、批注与演讲者备注等 | [SKILL.md](pptx/SKILL.md) |
| research-guide | work（办公文档） | 研究/分析场景主技能：检索查证、技术/产品对比、竞品分析、研究报告撰写，提供信源分级、交叉验证方法论、搜索范式与子场景路由 | [SKILL.md](research-guide/SKILL.md) |
| xlsx | work（办公文档） | 电子表格为主输入/输出时的技能：读写/编辑/修复 .xlsx/.xlsm/.csv/.tsv、新建表格、格式转换、清洗杂乱数据；交付物必须为表格文件 | [SKILL.md](xlsx/SKILL.md) |

**global 家族：通用（6个）**

| 技能名 | 来源家族 | 功能描述 | SKILL.md路径 |
|--------|---------|---------|-------------|
| digital-avatar-creator | global（通用） | 创建数字分身（Avatar）技能的强制工具：生成以自主 SubAgent 运行、按专长独立处理用户请求的虚拟角色/助手 | [SKILL.md](digital-avatar-creator/SKILL.md) |
| dynamic-ui | global（通用） | 在文字回答旁内联展示可视化内容（图表、架构图、交互 demo、对比分析），仅当紧凑可视化使回答更清晰时使用；不用于网站/应用/报告/看板/幻灯片 | [SKILL.md](dynamic-ui/SKILL.md) |
| TRAE-browseruse | global（通用） | 浏览器自动化指南：浏览网站、访问 URL、抓取网页内容、测试前端 UI 及多步交互（点击、验证元素、填写表单） | [SKILL.md](TRAE-browseruse/SKILL.md) |
| TRAE-browseruse-external | global（通用） | 在用户本机 Chrome（外部浏览器）中自动化任务（经 TRAE Chrome 扩展路由 native 模式），响应「用我的浏览器打开」类请求 | [SKILL.md](TRAE-browseruse-external/SKILL.md) |
| TRAE-code-mode-orchestrator | global（通用） | Code Mode（Exec）使用模式：并行扇出、JS 变换流水线、条件分支、循环直到条件、多源聚合等单脚本多工具编排场景 | [SKILL.md](TRAE-code-mode-orchestrator/SKILL.md) |
| TRAE-computer-use | global（通用） | 通过 Computer Use 控制本地应用 UI：读取屏幕并点击、输入、滚动、拖拽、按键、设置值，高风险操作前需用户确认 | [SKILL.md](TRAE-computer-use/SKILL.md) |

**design 家族：设计（4个）**

| 技能名 | 来源家族 | 功能描述 | SKILL.md路径 |
|--------|---------|---------|-------------|
| design-library-creator | design（设计） | 创建/扩展/精炼专业设计库与设计系统（结构化 token 架构、主题创建）；仅显式提及设计系统术语或提供 design-spec bundle 时触发，素材/页面类意图路由至 solo-design | [SKILL.md](design-library-creator/SKILL.md) |
| solo-design | design（设计） | 设计网站页面、UI 界面、原型、页面级视觉系统及既有 .design 项目改版；位图编辑/海报生成/设计库分别路由至三姊妹技能 | [SKILL.md](solo-design/SKILL.md) |
| solo-graphic-generation | design（设计） | 位图优先静态视觉资产生成（海报、横幅、KV、封面、插画、产品图、图片批次，无需 HTML）；生成前须确认输出尺寸 | [SKILL.md](solo-graphic-generation/SKILL.md) |
| solo-image-edit | design（设计） | 以图生图（image-to-image）编辑既有位图，所有保留结果写回所属 .design 画布 | [SKILL.md](solo-image-edit/SKILL.md) |

**code 家族：基建（2个）**

| 技能名 | 来源家族 | 功能描述 | SKILL.md路径 |
|--------|---------|---------|-------------|
| feedback | code（基建） | 仅用于显式 TRAE 反馈提交意图（/feedback 或宿主注入 Use Skill: feedback），将反馈转化为最小 feedback JSON；仅提及 feedback/bug 不触发 | [SKILL.md](feedback/SKILL.md) |
| TRAE-product-knowledge | code（基建） | TRAE 品牌与官方产品知识问答：产品差异、TraeCode/TraeWork/CLI/Plugin 入口、能力、MCP、Skills、官方文档链接；不用于普通编码问题 | [SKILL.md](TRAE-product-knowledge/SKILL.md) |

**trae 家族：默认（1个）**

| 技能名 | 来源家族 | 功能描述 | SKILL.md路径 |
|--------|---------|---------|-------------|
| skill-creator | trae（默认） | 技能创建/更新/安装向导：Trae 项目级与全局技能目录落位、frontmatter 与正文结构规范、校验与反模式清单；附 eval 工具链与基准测试（评估循环、描述触发词优化、报告生成） | [SKILL.md](skill-creator/SKILL.md) |

### Trae 内置镜像补充索引（85个）

> 批量镜像自 Trae IDE builtin，按「镜像轨 = README 索引行 + source 溯源」登记（不进 registry、不建 TOML 镜像）。本表由 frontmatter 生成，新增镜像时同步追加一行并更新计数。

| Skill名称 | 类型 | 功能描述 | 核心触发词 | SKILL.md路径 |
|-----------|------|---------|-----------|-------------|
| TRAE-code-review | 镜像 | 仅当用户明确要求对 MR/PR、commit、分支或代码差异执行通用代码审查时使用。审查质量、正确性、可维护性、性能和最佳实践，并返回结构化问题。不得用于仅… | （见 SKILL.md description） | [TRAE-code-review/SKILL.md](TRAE-code-review/SKILL.md) |
| TRAE-debugger | 镜像 | 用于调试需要收集运行时证据的复杂问题。它会启动一个调试服务器通过 HTTP 收集日志，然后遵循科学的调试流程（假设 → 插桩 → 复现 → 分析 → 修复 … | （见 SKILL.md description） | [TRAE-debugger/SKILL.md](TRAE-debugger/SKILL.md) |
| TRAE-generate-mini-app | 镜像 | 仅当用户明确要求创建、生成、开发或修改小程序（如微信、支付宝、抖音小程序或 Taro 跨端小程序）时，才生成或修改基于 Taro 的可运行代码。不得用于未明… | （见 SKILL.md description） | [TRAE-generate-mini-app/SKILL.md](TRAE-generate-mini-app/SKILL.md) |
| TRAE-security-review | 镜像 | 用于代码安全扫描，或用户要求对 MR/PR、commit、分支、代码差异或未提交变更执行安全审查、漏洞扫描或安全审计时使用。只报告可证实可利用且由本次变更引… | （见 SKILL.md description） | [TRAE-security-review/SKILL.md](TRAE-security-review/SKILL.md) |
| agent-browser | 镜像 | Browser automation CLI for AI agents. Use when the user needs to interact with… | open a website、fill out a form、click a button、take a screenshot、, | [agent-browser/SKILL.md](agent-browser/SKILL.md) |
| aily-pdm | 镜像 | PDM（Python Development Master）专业技能助手，提供完整的Python包管理和项目管理指导。 当用户询问以下内容时使用此技能： -… | （见 SKILL.md description） | [aily-pdm/SKILL.md](aily-pdm/SKILL.md) |
| algorithmic-art | 镜像 | Creating algorithmic art using p5.js with seeded randomness and interactive pa… | （见 SKILL.md description） | [algorithmic-art/SKILL.md](algorithmic-art/SKILL.md) |
| alipay-payment-integration | 镜像 | >- | （见 SKILL.md description） | [alipay-payment-integration/SKILL.md](alipay-payment-integration/SKILL.md) |
| asr | 镜像 | Transcribe audio files to text using local speech recognition. Triggers on: "转… | 转录、transcribe、语音转文字、ASR、识别音频、把这段音频转成文字 | [asr/SKILL.md](asr/SKILL.md) |
| brainstorming | 镜像 | You MUST use this before any creative work - creating features, building compo… | （见 SKILL.md description） | [brainstorming/SKILL.md](brainstorming/SKILL.md) |
| brand-guidelines | 镜像 | Applies Anthropic's official brand colors and typography to any sort of artifa… | （见 SKILL.md description） | [brand-guidelines/SKILL.md](brand-guidelines/SKILL.md) |
| byted-bp-cdn-pagesdeploy | 镜像 | One-click deployment of static websites to BytePlus Edge Pages platform, suppo… | （见 SKILL.md description） | [byted-bp-cdn-pagesdeploy/SKILL.md](byted-bp-cdn-pagesdeploy/SKILL.md) |
| byted-mediakit-shared | 镜像 | 1. mediakit-cli: supports a variety of operations such as audio/video processi… | （见 SKILL.md description） | [byted-mediakit-shared/SKILL.md](byted-mediakit-shared/SKILL.md) |
| byted-seedance-video-generate | 镜像 | Generate videos using Seedance models. Invoke when user wants to create videos… | （见 SKILL.md description） | [byted-seedance-video-generate/SKILL.md](byted-seedance-video-generate/SKILL.md) |
| byted-seedream-image-generate | 镜像 | Generate high-quality images from text prompts using Volcano Engine Seedream m… | （见 SKILL.md description） | [byted-seedream-image-generate/SKILL.md](byted-seedream-image-generate/SKILL.md) |
| canvas-design | 镜像 | Create beautiful visual art in .png and .pdf documents using design philosophy… | （见 SKILL.md description） | [canvas-design/SKILL.md](canvas-design/SKILL.md) |
| chart-visualization | 镜像 | This skill should be used when the user wants to visualize data. It intelligen… | （见 SKILL.md description） | [chart-visualization/SKILL.md](chart-visualization/SKILL.md) |
| composition-patterns | 镜像 |  | （见 SKILL.md description） | [composition-patterns/SKILL.md](composition-patterns/SKILL.md) |
| consulting-analysis | 镜像 | Use this skill when the user requests to generate, create, or write profession… | （见 SKILL.md description） | [consulting-analysis/SKILL.md](consulting-analysis/SKILL.md) |
| content-parser | 镜像 | Extract and parse content from URLs. Triggers on: user provides a URL to extra… | parse this URL、extract content、解析链接、提取内容 | [content-parser/SKILL.md](content-parser/SKILL.md) |
| dashboard-page | 镜像 | Use when the user wants to create a stable local/offline ECharts dashboard wit… | （见 SKILL.md description） | [dashboard-page/SKILL.md](dashboard-page/SKILL.md) |
| data-analysis | 镜像 | Use this skill when the user uploads Excel (.xlsx/.xls) or CSV files and wants… | （见 SKILL.md description） | [data-analysis/SKILL.md](data-analysis/SKILL.md) |
| defuddle | 镜像 | Extract clean markdown content from web pages using Defuddle CLI, removing clu… | （见 SKILL.md description） | [defuddle/SKILL.md](defuddle/SKILL.md) |
| doc-coauthoring | 镜像 | Guide users through a structured workflow for co-authoring documentation. Use … | （见 SKILL.md description） | [doc-coauthoring/SKILL.md](doc-coauthoring/SKILL.md) |
| doc-page | 镜像 | Create polished printable document pages for reports, forms, schedules, resume… | （见 SKILL.md description） | [doc-page/SKILL.md](doc-page/SKILL.md) |
| dogfood | 镜像 | Systematically explore and test a web application to find bugs, UX issues, and… | dogfood、QA、exploratory test、find issues、bug hunt | [dogfood/SKILL.md](dogfood/SKILL.md) |
| douyin-interact-creation | 镜像 | Creates or upgrades offline H5 experiences for interact_creation. Invoke when … | （见 SKILL.md description） | [douyin-interact-creation/SKILL.md](douyin-interact-creation/SKILL.md) |
| douyinpay-payment-integration | 镜像 | >- | （见 SKILL.md description） | [douyinpay-payment-integration/SKILL.md](douyinpay-payment-integration/SKILL.md) |
| electron | 镜像 | Automate Electron desktop apps (VS Code, Slack, Discord, Figma, Notion, Spotif… | automate Slack app、control VS Code、, | [electron/SKILL.md](electron/SKILL.md) |
| elite-longterm-memory | 镜像 | Elite Longterm Memory skill for enhanced memory management and retrieval. Use … | （见 SKILL.md description） | [elite-longterm-memory/SKILL.md](elite-longterm-memory/SKILL.md) |
| executing-plans | 镜像 | Use when you have a written implementation plan to execute in a separate sessi… | （见 SKILL.md description） | [executing-plans/SKILL.md](executing-plans/SKILL.md) |
| explainer | 镜像 | Create explainer videos with narration and AI-generated visuals. Triggers on: … | 解说视频、explainer video、, | [explainer/SKILL.md](explainer/SKILL.md) |
| figma | 镜像 | Use the Figma MCP server to fetch design context, screenshots, variables, and … | （见 SKILL.md description） | [figma/SKILL.md](figma/SKILL.md) |
| frontend-design | 镜像 | Create distinctive, production-grade frontend interfaces with high design qual… | （见 SKILL.md description） | [frontend-design/SKILL.md](frontend-design/SKILL.md) |
| frontend-skill | 镜像 | Use when the task asks for a visually strong landing page, website, app, proto… | （见 SKILL.md description） | [frontend-skill/SKILL.md](frontend-skill/SKILL.md) |
| gh-cli | 镜像 | GitHub CLI (gh) comprehensive reference for repositories, issues, pull request… | （见 SKILL.md description） | [gh-cli/SKILL.md](gh-cli/SKILL.md) |
| git-commit | 镜像 | Execute git commit with conventional commit message analysis, intelligent stag… | /commit | [git-commit/SKILL.md](git-commit/SKILL.md) |
| gsap | 镜像 | GSAP animation reference for HyperFrames. Covers gsap.to(), from(), fromTo(), … | （见 SKILL.md description） | [gsap/SKILL.md](gsap/SKILL.md) |
| hook-analyzer-skill | 镜像 | 视频前三秒钩子分析技能。从分镜拆解结果中提取前三秒分镜数据，为钩子吸引力评估提供结构化上下文。运行脚本 `python scripts/analyze_ho… | （见 SKILL.md description） | [hook-analyzer-skill/SKILL.md](hook-analyzer-skill/SKILL.md) |
| hyperframes | 镜像 | Create video compositions, animations, title cards, overlays, captions, voiceo… | （见 SKILL.md description） | [hyperframes/SKILL.md](hyperframes/SKILL.md) |
| hyperframes-cli | 镜像 | HyperFrames CLI dev loop — `npx hyperframes` for scaffolding (init), validatio… | （见 SKILL.md description） | [hyperframes-cli/SKILL.md](hyperframes-cli/SKILL.md) |
| hyperframes-media | 镜像 | Asset preprocessing for HyperFrames compositions — text-to-speech narration (K… | （见 SKILL.md description） | [hyperframes-media/SKILL.md](hyperframes-media/SKILL.md) |
| hyperframes-registry | 镜像 | Install and wire registry blocks and components into HyperFrames compositions.… | （见 SKILL.md description） | [hyperframes-registry/SKILL.md](hyperframes-registry/SKILL.md) |
| iga-pages | 镜像 | Deploy frontend and full-stack projects to IGA Pages. Use when the user mentio… | deploy my app、publish this site、push this live、,、write an API、create an endpoint | [iga-pages/SKILL.md](iga-pages/SKILL.md) |
| image-gen | 镜像 | Generate AI images from text prompts. Triggers on: "生成图片", "画一张", "AI图", "gene… | 生成图片、画一张、AI图、generate image、配图、create picture | [image-gen/SKILL.md](image-gen/SKILL.md) |
| internal-comms | 镜像 | A set of resources to help me write all kinds of internal communications, usin… | （见 SKILL.md description） | [internal-comms/SKILL.md](internal-comms/SKILL.md) |
| load-flexloop-skills | 镜像 | 自动装载/扫描 flexloop chaos 技能目录，生成技能注册表索引。触发词："装载flexloop技能"、"扫描技能目录"、"加载技能"、"skil… | 装载flexloop技能、扫描技能目录、加载技能、skill auto loader、skill registry、技能索引 | [load-flexloop-skills/SKILL.md](load-flexloop-skills/SKILL.md) |
| load-specweave | 镜像 | 装载 SpecWeave Agent Workspace Hub 子体系并建立技能触发就绪状态。当用户说'请装载 SpecWeave'、'初始化 SpecW… | （见 SKILL.md description） | [load-specweave/SKILL.md](load-specweave/SKILL.md) |
| local-asr | 镜像 | | | （见 SKILL.md description） | [local-asr/SKILL.md](local-asr/SKILL.md) |
| local-computer-use | 镜像 | | | （见 SKILL.md description） | [local-computer-use/SKILL.md](local-computer-use/SKILL.md) |
| local-img2img | 镜像 | | | （见 SKILL.md description） | [local-img2img/SKILL.md](local-img2img/SKILL.md) |
| local-mineru | 镜像 | | | （见 SKILL.md description） | [local-mineru/SKILL.md](local-mineru/SKILL.md) |
| local-ocr-npu | 镜像 | | | （见 SKILL.md description） | [local-ocr-npu/SKILL.md](local-ocr-npu/SKILL.md) |
| local-realtime-translator | 镜像 | | | （见 SKILL.md description） | [local-realtime-translator/SKILL.md](local-realtime-translator/SKILL.md) |
| local-screenshot-qa | 镜像 | | | （见 SKILL.md description） | [local-screenshot-qa/SKILL.md](local-screenshot-qa/SKILL.md) |
| local-tts | 镜像 | | | （见 SKILL.md description） | [local-tts/SKILL.md](local-tts/SKILL.md) |
| local-txt2img | 镜像 | | | （见 SKILL.md description） | [local-txt2img/SKILL.md](local-txt2img/SKILL.md) |
| local-vram | 镜像 | | | （见 SKILL.md description） | [local-vram/SKILL.md](local-vram/SKILL.md) |
| mcp-builder | 镜像 | Guide for creating high-quality MCP (Model Context Protocol) servers that enab… | （见 SKILL.md description） | [mcp-builder/SKILL.md](mcp-builder/SKILL.md) |
| podcast | 镜像 | Create podcasts from topics, URLs, or text. Triggers on: "做播客", "podcast", "播客… | 做播客、podcast、播客、录一期节目、chat about、discuss | [podcast/SKILL.md](podcast/SKILL.md) |
| ppt-page | 镜像 | Create single-file HTML presentation galleries as a vertical, single-column fe… | （见 SKILL.md description） | [ppt-page/SKILL.md](ppt-page/SKILL.md) |
| react-best-practices | 镜像 | React and Next.js performance optimization guidelines from Vercel Engineering.… | （见 SKILL.md description） | [react-best-practices/SKILL.md](react-best-practices/SKILL.md) |
| react-native-skills | 镜像 |  | （见 SKILL.md description） | [react-native-skills/SKILL.md](react-native-skills/SKILL.md) |
| redis-development | 镜像 | Redis performance optimization and best practices. Use this skill when working… | （见 SKILL.md description） | [redis-development/SKILL.md](redis-development/SKILL.md) |
| report-generator-skill | 镜像 | 视频分析报告生成技能。整合分镜拆解数据和钩子分析结果，生成 Markdown 格式的专业视频分析报告。运行脚本 `python scripts/genera… | （见 SKILL.md description） | [report-generator-skill/SKILL.md](report-generator-skill/SKILL.md) |
| report-page | 镜像 | Use when the user wants to create a source-backed report, document, memo, rese… | （见 SKILL.md description） | [report-page/SKILL.md](report-page/SKILL.md) |
| screenshot | 镜像 | Use when the user explicitly asks for a desktop or system screenshot (full scr… | （见 SKILL.md description） | [screenshot/SKILL.md](screenshot/SKILL.md) |
| secondme | 镜像 | Use when the user wants to log in to SecondMe from OpenClaw, re-login, logout,… | （见 SKILL.md description） | [secondme/SKILL.md](secondme/SKILL.md) |
| secondme-init | 镜像 | 初始化 SecondMe 项目配置和功能模块选择，创建 state.json 和 CLAUDE.md。当用户要新建 SecondMe 项目、选择功能模块或初… | （见 SKILL.md description） | [secondme-init/SKILL.md](secondme-init/SKILL.md) |
| secondme-nextjs | 镜像 | 基于配置和需求生成 Next.js 项目，支持 --quick 快速模式跳过 PRD 阶段。当用户要按已定配置生成 Next.js 项目脚手架时使用。 | （见 SKILL.md description） | [secondme-nextjs/SKILL.md](secondme-nextjs/SKILL.md) |
| secondme-prd | 镜像 | 通过对话定义产品需求，根据已选模块针对性提问，更新 state.json。当用户需要通过对话澄清并定义 SecondMe 产品需求时使用。 | （见 SKILL.md description） | [secondme-prd/SKILL.md](secondme-prd/SKILL.md) |
| secondme-reference | 镜像 | SecondMe API 技术参考文档，供开发时查阅。当用户查询 SecondMe API、SDK 用法或接入细节时使用。 | （见 SKILL.md description） | [secondme-reference/SKILL.md](secondme-reference/SKILL.md) |
| security-best-practices | 镜像 | Perform language and framework specific security best-practice reviews and sug… | （见 SKILL.md description） | [security-best-practices/SKILL.md](security-best-practices/SKILL.md) |
| shadcn | 镜像 | Manages shadcn components and projects — adding, searching, fixing, debugging,… | shadcn init、, or | [shadcn/SKILL.md](shadcn/SKILL.md) |
| slides | 镜像 | Create and edit presentation slide decks (`.pptx`) with PptxGenJS, bundled lay… | （见 SKILL.md description） | [slides/SKILL.md](slides/SKILL.md) |
| spec-to-implementation | 镜像 | Turns product or tech specs into concrete Notion tasks that Claude code can im… | （见 SKILL.md description） | [spec-to-implementation/SKILL.md](spec-to-implementation/SKILL.md) |
| task-execution-summary | 镜像 | 系统性总结任务从启动到完成的整个执行过程，生成高质量的结构化经验报告。 🔴 **必须使用此技能的场景**： - 用户明确说"总结"、"复盘"、"回顾"、"报… | 总结、复盘、回顾、报告、postmortem、经验教训 | [task-execution-summary/SKILL.md](task-execution-summary/SKILL.md) |
| test-driven-development | 镜像 | Use when implementing any feature or bugfix, before writing implementation cod… | （见 SKILL.md description） | [test-driven-development/SKILL.md](test-driven-development/SKILL.md) |
| theme-factory | 镜像 | Toolkit for styling artifacts with a theme. These artifacts can be slides, doc… | （见 SKILL.md description） | [theme-factory/SKILL.md](theme-factory/SKILL.md) |
| tts | 镜像 | Text-to-speech and voice narration. Triggers on: "朗读这段", "配音", "TTS", "语音合成", … | 朗读这段、配音、TTS、语音合成、text to speech、read this aloud | [tts/SKILL.md](tts/SKILL.md) |
| web-artifacts-builder | 镜像 | Suite of tools for creating elaborate, multi-component claude.ai HTML artifact… | （见 SKILL.md description） | [web-artifacts-builder/SKILL.md](web-artifacts-builder/SKILL.md) |
| web-design-guidelines | 镜像 | Review UI code for Web Interface Guidelines compliance. Use when asked to "rev… | review my UI、check accessibility、audit design、review UX | [web-design-guidelines/SKILL.md](web-design-guidelines/SKILL.md) |
| webapp-testing | 镜像 | Toolkit for interacting with and testing local web applications using Playwrig… | （见 SKILL.md description） | [webapp-testing/SKILL.md](webapp-testing/SKILL.md) |
| writing-plans | 镜像 | Use when you have a spec or requirements for a multi-step task, before touchin… | （见 SKILL.md description） | [writing-plans/SKILL.md](writing-plans/SKILL.md) |
| 天眼一下 | 镜像 | 使用本地 `tyc` 命令查询天眼查企业数据。适用于企业主体核验、合作方/客户/供应商风险评估、股东和实控人分析、受益所有人、关联关系路径、司法诉讼、执行失… | （见 SKILL.md description） | [天眼一下/SKILL.md](天眼一下/SKILL.md) |

### 设计库镜像 Skill（16个，来自 Trae IDE design_libraries 镜像）

Trae IDE 内置设计系统库完整归档（2026-09-03 导入），来源目录 external/dao/xinzo/.trae-cn/design_libraries（只读）。每个库整目录自包含（token CSS/组件 JSON/预览 HTML/UI Kit 全量内嵌），SKILL.md frontmatter `source` 字段标注原始路径；`__MACOSX/` 元数据与 `.DS_Store` 已排除。归档清单见 .trae/specs/workspace-governance/design-library-archive/migration-manifest.md。

| 技能名 | 品牌/系统 | 功能描述 | SKILL.md路径 |
|--------|---------|---------|-------------|
| 21th-design | 21th | 21th 分析仪表盘设计系统（明/暗双主题、mono 排版、方形几何、偏移阴影、电光蓝点缀）：生成仪表盘界面与资产的品牌化 UI | [SKILL.md](21th-design/SKILL.md) |
| barbie-design | Barbie | Barbie 俏皮光泽仪表盘设计系统：品牌化界面生成（色彩/字体/阴影/间距/组件规格） | [SKILL.md](barbie-design/SKILL.md) |
| claude-design-system-design | Claude | Claude 设计系统（Anthropic 美学，暖调编辑风、对话优先 UI）：完整主题 token、组件规格、预览与 UIKit 引用 | [SKILL.md](claude-design-system-design/SKILL.md) |
| doubao-design | Doubao | 豆包极简冷调 AI 仪表盘设计系统：token/组件规格/预览/UI kit 引用 | [SKILL.md](doubao-design/SKILL.md) |
| golden-time-design | Golden Time | Golden Time 暖调编辑风高端仪表盘设计系统：完整 token/组件/预览/UI kit，已修复为自包含相对路径 | [SKILL.md](golden-time-design/SKILL.md) |
| google-design | Google | Google 简洁分析型仪表盘设计系统：设计准则/色彩/字体/组件参考 | [SKILL.md](google-design/SKILL.md) |
| minimal-dashboard-design | Minimal Dashboard | 极简仪表盘设计系统：色彩/字体/token/组件参考/预览/dashboard UI kit | [SKILL.md](minimal-dashboard-design/SKILL.md) |
| motionfit-design | MotionFit | MotionFit 设计系统：色彩/字体/字体族/组件参考/UI kit（dashboard 原型） | [SKILL.md](motionfit-design/SKILL.md) |
| nerv-design | Nerv | Nerv 未来感高对比运维仪表盘品牌：设计准则/色彩/字体/组件参考/UI kit | [SKILL.md](nerv-design/SKILL.md) |
| nimbus-core-design | Nimbus Core（TraeCode） | TraeCode/Nimbus Core 暗色优先产品设计系统（23 组件/2 UI Kit/115 SVG 图标）：token、组件契约、预览与架构文档 | [SKILL.md](nimbus-core-design/SKILL.md) |
| pinguo-apple-design | Pinguo（苹果） | Pinguo 消费影像产品生态（Apple 启发克制美学）：设计准则/色彩/字体/组件参考/UI kit 模式 | [SKILL.md](pinguo-apple-design/SKILL.md) |
| tiktok-design | TikTok | 抖音社交视频平台设计：按场景（移动 feed/网页/编辑）或复用内置 UI kit/组件，token-first & icon-first | [SKILL.md](tiktok-design/SKILL.md) |
| trae-work-design | TraeWork | TraeWork 专业工作台设计系统：完整 token/组件/UI kit（scaffold/组件 CSS/图标渲染器） | [SKILL.md](trae-work-design/SKILL.md) |
| vercel-design-library-design | Vercel | Vercel 设计系统：色彩/字体/资产/UI kit（dashboard 原型） | [SKILL.md](vercel-design-library-design/SKILL.md) |
| yuanli-design-system | Yuanli（源力） | 源力设计系统（Volcengine，PRD 驱动中文生成）：PRD→页面生成规则 + 完整 token/组件/UI kit | [SKILL.md](yuanli-design-system/SKILL.md) |
| vibecamp-design | Vibecamp | Vibecamp 大胆编辑风 dashboard 产品：设计准则/色彩/字体/组件参考/UI kit | [SKILL.md](vibecamp-design/SKILL.md) |

### TeleAgent 平台镜像 Skill（1个）

TeleAgent（星辰超级智能体）平台技能镜像入库（2026-10-21 首次导入）。来源为 TeleAgent 用户级技能目录，SKILL.md frontmatter `source` 字段标注来源与归档日期；镜像保留技能包原貌，不随平台版本演进改写。

| 技能名 | 来源家族 | 功能描述 | SKILL.md路径 |
|--------|---------|---------|-------------|
| ui-screenshot-review | TeleAgent 平台 | Web 页面/本地应用 UI 视觉验证工作流：多级降级截图（交互浏览 → headless Chromium → 静态渲染等价）+ 六维度结构化评审（1–5 分）+「打磨→复截图→复评审」迭代闭环 | [SKILL.md](ui-screenshot-review/SKILL.md) |

### 脚本命令门面（17个）

| Skill名称 | 类型 | 对应脚本 | 核心触发词 | SKILL.md路径 |
|-----------|------|---------|-----------|-------------|
| compose-overlay-ops | 应用CLI门面 | invoke quant.*/native.*/monetize.*（apps/containers/client，podman-compose 子进程层） | 启动/重建 native-dev、onnx-quantized、agent-monetize 叠加栈、native.up/build/smoke、容器 Exited(0)、netavark nft、Jupyter 保存 Errno 13、WSL 发行版回收、tuna 构建叠加镜像 | [compose-overlay-ops/SKILL.md](compose-overlay-ops/SKILL.md) |
| jpman-podman-ops | 应用CLI门面 | jpman（apps/containers/jupyter-podman-rootless/bin，bash/cmd/ps1 三版本） | jpman、启动jupyter容器、podman machine、工作区挂载、容器WARN分诊、fuse device、rootless排障、WSL保活、rebuild、crun pids not available、non-systemd cgroup、WSL3 systemd=true+argv0 shim 修复 | [jpman-podman-ops/SKILL.md](jpman-podman-ops/SKILL.md) |
| openkylin-wsl-devkit | 应用CLI门面 | okw（apps/dev-tools/openkylin-wsl-devkit，Python 零运行时依赖 CLI，七组命令） | okw、openKylin WSL 导入/验收、openKylin 发行版内装 podman、okw podman/compose/image 排错、xuan-compose/xc 引导、openKylin 开发容器镜像、deb/dput 脚手架、okw ref、修改 openkylin-wsl-devkit 源码 | [openkylin-wsl-devkit/SKILL.md](openkylin-wsl-devkit/SKILL.md) |
| docker-cache-cmd | 脚本门面 | docker-cache（bash） | 保存镜像、缓存Docker镜像、docker缓存、镜像缓存、加载镜像、WSL重置恢复、docker save/load、镜像本地缓存 | [docker-cache-cmd/SKILL.md](docker-cache-cmd/SKILL.md) |
| docker-wsl-bridge-cmd | 跨Shell编排 | wsl+podman命令编排 | 镜像转WSL、docker镜像导入WSL、镜像转rootfs、podman export转wsl、WSL重置后恢复开发环境、docker-wsl-bridge | [docker-wsl-bridge-cmd/SKILL.md](docker-wsl-bridge-cmd/SKILL.md) |
| wsl-ops-cmd | 脚本门面 | compress-wsl-vhdx.ps1、Restart-WslDockerGpu.ps1、setup-wsl-docker-gpu.sh、cleanup-trae-cache.ps1 | WSL磁盘清理、vhdx压缩、盘爆红、Docker GPU不可用、--gpus报错、nvidia-container-toolkit、wsl --shutdown后Docker不自启、wsl.conf boot、setsid dockerd、Trae缓存清理、fstrim、孤儿卷/build cache清理 | [wsl-ops-cmd/SKILL.md](wsl-ops-cmd/SKILL.md) |
| link-check-cmd | 脚本门面 | check-links.py | 链接检查、断链修复、验证链接、提交前检查 | [link-check-cmd/SKILL.md](link-check-cmd/SKILL.md) |
| atomization-finalize-cmd | 脚本门面 | finalize-atomization.py | 原子化收尾、一键收尾、文件移动后处理、断链修复导航更新 | [atomization-finalize-cmd/SKILL.md](atomization-finalize-cmd/SKILL.md) |
| submodule-atomization-finalize-cmd | 脚本门面（子模块补位） | 自带 scripts/check_doc_links.py（GitHub slug 门禁）+ 六步收尾 SOP | 子模块文档原子化收尾、projects 下文档拆分收尾、子模块断链/中文锚点检查、子模块文件移动引用核对、事实守恒 diff | [submodule-atomization-finalize-cmd/SKILL.md](submodule-atomization-finalize-cmd/SKILL.md) |
| docgen-cmd | 脚本门面 | docgen.py | 更新导航、刷新看板、生成文档索引、docgen、更新README | [docgen-cmd/SKILL.md](docgen-cmd/SKILL.md) |
| ci-check-cmd | 脚本门面 | ci-check.ps1/ci-check.sh | CI检查、提交前检查、综合检查、流水线检查、全量检查、pre-commit | [ci-check-cmd/SKILL.md](ci-check-cmd/SKILL.md) |
| check-duplication-cmd | 脚本门面 | check-duplication.py | 重复代码、重复检查、代码重复、提取共享库、DRY检查、脚本重复 | [check-duplication-cmd/SKILL.md](check-duplication-cmd/SKILL.md) |
| knowledge-graph-generator | 脚本门面 | generate-graph.py | 知识图谱、knowledge graph、概念关系可视化、交互式知识图谱、节点关系网络 | [knowledge-graph-generator/SKILL.md](knowledge-graph-generator/SKILL.md) |
| artifact-consistency-audit | 脚本门面 | 复用 check-links.py + check-source-traceability.py（无新建脚本） | 核验一致性、复验、体检、覆盖率核对、引用是否忠实、有无遗漏、修补后复验 | [artifact-consistency-audit/SKILL.md](artifact-consistency-audit/SKILL.md) |
| docs-as-product-cmd | 脚本门面 | docs-as-product.py | 文档即产品、docs-as-product、Diátaxis四型分区、文档质量门G1-G4/V门、sphinx-build -W、元数据漂移F-021、读者契约、文档指标M1-M5 | [docs-as-product-cmd/SKILL.md](docs-as-product-cmd/SKILL.md) |
| wsl-vhdx-compact-cmd | 脚本门面 | compact-vhdx-with-baseline.ps1；失败自动降级 compress-wsl-vhdx.ps1（双方案自动降级 + BaselineOnly dry-run 只读基线 + RestorePodman/RestoreOriginalState 原态恢复 + Win32 FreeGiB 数值闭环） | 压缩WSL磁盘、vhdx回收、ext4.vhdx太大、wsl --manage --compact、宿主机FreeGiB核对、VHDX前后基线、podman-machine-default vhdx压缩、openKylin WSL磁盘回收、C/D盘爆红 清WSL、wsl vhdx瘦身、Win32_LogicalDisk 对账、回收站清空后空间没回来 | [wsl-vhdx-compact-cmd/SKILL.md](wsl-vhdx-compact-cmd/SKILL.md) |
| remote-ssh-server-install-triage | 脚本门面 | scripts/triage.sh（只读六节取证：通道基线/进程链与锁/卡死三判据/落盘目标/CDN 探测/判定建议；六档退出码 0/2/3/4/5/6，不 kill 不删远端） | Remote-SSH、remote server 下载卡住、Downloading and installing remote server、正在配置 SSH 主机、.trae-cn-server、resolve-lock、SOLO 一直 Loading、远端文件打不开 | [remote-ssh-server-install-triage/SKILL.md](remote-ssh-server-install-triage/SKILL.md) |

## 模板

| 文件 | 用途 | 路径 |
|------|------|------|
| SKILL-TEMPLATE.md | Skill创建模板，包含五要素模型骨架 | [SKILL-TEMPLATE.md](SKILL-TEMPLATE.md) |

## Skill 结构规范

每个Skill遵循以下目录结构（遵循 vendor skill-creator 规范）：

```
.agents/skills/<skill-name>/
├── SKILL.md          # 必需：技能定义（YAML frontmatter + Markdown）
├── scripts/          # 可选：可执行脚本
├── references/       # 可选：参考文档（按需加载）
└── assets/           # 可选：模板、图标等资源
```

SKILL.md 必须包含五要素：
1. **Trigger-Ready Description**：触发就绪描述（YAML frontmatter 中的 description）
2. **Decision Tree**：方案决策树（多方案时必须提供）
3. **Progressive Disclosure**：渐进式披露（正文≤500行，低频内容引用外部文档）
4. **Why-Explanation**：设计意图解释（关键规则后用 `> **为什么？**` 说明）
5. **Safety Checklist**：安全检查清单（写操作必须包含dry-run/幂等/验证）

## 发现机制（L0-L3）

Skill通过四层发现机制被Agent发现：

```mermaid
flowchart LR
    L0["L0: ONBOARDING.md<br/>入门快速路由"] --> L1["L1: capability-registry.md<br/>全量能力索引"]
    L1 --> L2["L2: 语义匹配<br/>关键词/触发词匹配"]
    L2 --> L3["L3: 本目录 SKILL.md<br/>详细操作指南"]
```

- **L0 入口**：[ONBOARDING.md](../ONBOARDING.md) — 新会话快速开始
- **L1 索引**：[capability-registry.md](../capability-registry.md) — 全量能力静态索引
- **L3 详情**：各SKILL.md — 具体操作步骤与安全检查

## 创建新 Skill

1. 复制 [SKILL-TEMPLATE.md](SKILL-TEMPLATE.md) 到 `<skill-name>/SKILL.md`
2. 阅读 [skill-development.md](../standards/rules/skill-development.md) 了解SpecWeave补充规范
3. 阅读 vendor [skill-creator/SKILL.md](../../projects/xuanspace/libs/tao/apps/chaos/.agents/skills/skill-creator/SKILL.md) 了解权威方法论
4. 完成后运行 `python .agents/scripts/retro-methodology/check-skill-quality.py <skill-name>` 验证质量
5. 更新本索引和 [capability-registry.md](../capability-registry.md)

## Changelog

完整变更记录见 [CHANGELOG.md](CHANGELOG.md)（当前滚动窗口）；历史版本条目按日期段归档在 `archive/` 目录，索引见 CHANGELOG 顶部归档表。
