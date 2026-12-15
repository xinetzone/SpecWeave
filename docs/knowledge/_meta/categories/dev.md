---
type: Reference
title: "分类索引：dev"
---

# 分类索引：dev

- [返回分类总索引](../category-index.md)
- [返回知识库首页](../../README.md)
- [按标签检索](../tags/README.md)

> 本分片收录 **3** 个子分类，共 **259** 条条目。

## dev/operations

| 标题 | 摘要 | 日期 | 标签 |
|------|------|------|------|
| [Caffe Docker 容器构建与运行 SOP](../../dev/operations/caffe-docker-sop.md) |  | 2026-07-22 | caffe、docker、sop、build、runtime、verification |
| [DevContainer 变体构建与 CI 流水线操作手册](../../dev/operations/devcontainer-ci-build-manual.md) |  | 2026-08-07 | devcontainer、docker、ci、github-actions、build、onnx-pytorch、operations |
| [Discourse论坛自动化方案调研报告](../../dev/operations/discourse-api-research.md) |  |  | - |
| [文档自动化工具链索引：从写文档到过门禁的统一入口](../../dev/operations/doc-automation-toolchain.md) | 智能文档系统自动化工具链的任务路由型索引：3分钟上手五步路径、两条流水线（知识库索引/仓库文档工程）全景、15个核心工具最小命令与深入入口、5个可复制任务配方、7条实战陷阱。工具详细参数不复制，深链至原始用法文档与 Skill 门面。 | 2026-09-11 | 文档自动化、工具链、generate-readme、check-links、generate_index、docgen、ci-check、质量门、索引维护 |
| [Docker镜像缓存→WSL2发行版迁移操作指南](../../dev/operations/docker-cache-wsl-migration-guide.md) |  | 2026-08-18 | docker-cache、wsl2、podman、wsl-import、rootfs、image-migration、offline-environment |
| [EPUB 转 Markdown 转换方案系统性调研报告](../../dev/operations/epub-to-markdown-conversion-research.md) |  | 2026-08-19 | epub、markdown、pandoc、calibre、ebooklib、转换方案 |
| [Discourse论坛（forum.trae.cn）自动化操作指南](../../dev/operations/forum-automation.md) | 基于Trae IDE集成浏览器（integrated_browser MCP）和Playwright Python脚本操作forum.trae.cn论坛的完整指南，包含DOM选择器参考、Ember框架感知操作方法、操作序列模板、JavaScript代码片段、独立Python脚本使用、故障排查和长期方案（@discourse/mcp）接入指南。v2.1更新：精确化DOM选择器、新增diagnoseButtons诊断函数、补充MCP参数陷阱警告、补全误操作恢复方法、新增MCP vs Playwright操作区别对照表。 | 2026-06-30 | discourse、论坛、自动化、browser、mcp、playwright、发布 |
| [Frontmatter 路径与链接批量修复流程指南](../../dev/operations/frontmatter-link-batch-repair-guide.md) | 大规模 frontmatter 路径与 Markdown 链接批量修复的完整流程指南：问题分类诊断、8 阶段分层修复策略、external 标记约定、LF 行尾保留、TOML source 覆盖问题处理，附 8 个自动化脚本的使用参考 | 2026-07-10 | frontmatter、链接修复、批量修复、check-links、路径规范化、external标记 |
| [HTML 正文提取操作指南](../../dev/operations/html-body-extraction.md) | HTML 正文提取双方案：正则提取（首选）与边界标记索引截取法（兜底），含 HTML 清洗六步流程，适用于复杂嵌套 HTML 容器 | 2026-06-29 | html、正文提取、正则、索引截取、边界标记、html清洗、降级策略 |
| [知识库与复盘体系双向引用规范](../../dev/operations/knowledge-retrospective-cross-reference-spec.md) | 界定 docs/knowledge 与 docs/retrospective 双区引用契约：沉淀路径（复盘→模式→知识库）与验证回路（知识库→复盘→修正）的触发时机、必选回链点、相对路径层级表与提交前检查清单。 | 2026-09-11 | knowledge-management、cross-reference、retrospective、governance、知识治理、双向引用 |
| [知识库复核日志](../../dev/operations/knowledge-review-log.md) | docs/knowledge 条目定期复核的集中登记日志：日期、条目、复核结论（保持/修订/置待更新/退役）、复核人与关联复盘，配合 git 历史构成双轨可追溯证据。 | 2026-09-11 | knowledge-management、review、audit-log、知识治理、复核日志 |
| [知识库定期复核机制](../../dev/operations/knowledge-review-mechanism.md) | docs/knowledge 条目的 90 天定期复核机制：last_verified 语义、status 状态机（含 needs-update 待更新）、季度巡检 SOP、复核日志追溯，以及 249 条存量条目的过渡策略。 | 2026-09-11 | knowledge-management、review、staleness、governance、知识治理、定期复核 |
| [临时知识库归档规则正文](../../dev/operations/p0-02-knowledge-archive-rules.md) | 定义临时知识库与正式知识库的分层关系、分类规则、状态与优先级字段、最小元数据、自动归档触发条件、正式目录映射、保留与回退策略、索引结构、一致性校验项和异常修复闭环。 |  | - |
| [任务分类与追踪骨架说明](../../dev/operations/p0-05-task-classification-skeleton.md) | 定义 tasks/ 目录的三维正式分类骨架（task-types / business-domains / project-stages）、使用原则、临时历史目录定位和查找入口。 |  | - |
| [Docker 镜像构建与运行手册摘要](../../dev/operations/p1-06-docker-image-build-run.md) | Conda/Podman 镜像构建与运行手册，覆盖 Dockerfile 片段、构建命令、交互运行与挂载工作目录的标准操作。 |  | - |
| [测试依赖安装说明](../../dev/operations/p1-07-test-deps-install.md) | 工作区测试环境的依赖安装命令，覆盖 tqdm、tensorboard、pytorch-ignite 等测试依赖的 pip 安装。 |  | - |
| [Windows 沙盒安装与配置操作手册摘要](../../dev/operations/p1-08-windows-sandbox-guide.md) | Windows 沙盒从零到可用的安装与配置手册，覆盖版本检查、虚拟化启用、图形界面/PowerShell 启用、隔离验证、网络与共享策略、.wsb 一键启动模板及常见故障排查。 |  | - |
| [DaoMind 部署上线指南摘要](../../dev/operations/p1-11-daomind-deployment-guide.md) | DaoMind 部署上线操作手册，覆盖 GitHub Pages 文档站部署、create-daomind CLI 的 npm 发布、部署验证、上线后监控与常见排错速查。 |  | - |
| [TVM VTA 容器构建与 Nuitka 打包流水线说明](../../dev/operations/p2-14-tvm-vta-nuitka-pipeline.md) | hub/sync 本地附加分析说明，覆盖 TVM VTA 构建容器（Podman + Invoke）与 Nuitka wheel 打包流水线的目录导航、命令入口、跨平台连接方式与报告约定。 |  | - |
| [npm monorepo 包发布与 GitHub Release 操作流程](../../dev/operations/p2-15-npm-github-release-guide.md) | TypeScript monorepo 项目使用 pnpm 工作区发布 npm 包并创建 GitHub Release 的完整操作流程与故障排查指南 |  | - |
| [SaaS云文档DOM提取多平台适配方案](../../dev/operations/saas-doc-dom-extraction-multi-platform.md) |  |  | - |
| [关键路径工具失败降级矩阵](../../dev/operations/tool-failure-degradation-matrix.md) | 关键路径工具失败的三级降级决策矩阵：网页内容获取、文件搜索、命令执行、子代理委派四类关键路径的降级策略、触发条件与决策流程 | 2026-07-06 | 工具降级、降级矩阵、webfetch、defuddle、浏览器mcp、关键路径、三级降级、标准化 |
| [Tuya IPC 最小闭环跑通路径](../../dev/operations/tuya-ipc-minimal-closed-loop.md) | 一条可落地执行、可观测验收的 Tuya IPC（网络摄像机）端-云-手机最小闭环跑通路径：先明确最小假设，再按步骤给出依赖/验收/排查，并附依赖关系图与闭环验收总表。 | 2026-06-30 | tuya、ipc、iot、闭环、配网、音视频、设备绑定、事件上报、联调、排查、验收 |
| [vendor/flexloop 功能集成方案决策指南](../../dev/operations/vendor-flexloop-integration-guide.md) | 当需要在 SpecWeave 中新增或使用 flexloop 相关功能时，基于三区域边界模型和四不原则的5种合规集成路径决策指南 | 2026-06-29 | vendor、flexloop、agentforge、submodule、集成方案、三区域模型、四不原则 |
| [微信公众号文章内容提取操作指南](../../dev/operations/wechat-mp-content-extraction.md) | 微信公众号文章内容提取双路径决策模型：defuddle CLI 与 PowerShell Invoke-WebRequest 互为兜底，含边界标记索引截取法作为正则失败时的兜底方案 | 2026-06-29 | 微信公众号、内容提取、defuddle、powershell、invoke-webrequest、html提取、反爬、降级策略 |
| [微信公众号全量内容归档技术方案与选型](../../dev/operations/wechat-mp-full-archive-solution.md) | 获取指定微信公众号全部历史内容并持续增量更新的四路线技术选型：官方订阅接口（受限）、私有部署开源工具（主路线）、GUI 工具（兜底）、商业 SaaS（本期不采用）。含各路线操作门槛、凭证时效与续期、典型失效模式、合规边界与信源核实记录。 | 2026-09-24 | 微信公众号、内容归档、wechat-article-exporter、wechat-download-api、wechatDownload、docker、增量同步、rag、合规、选型 |
| [Windows平台兼容性手册：AI智能体执行任务陷阱系统化指南](../../dev/operations/windows-platform-compatibility-guide.md) | 系统化记录 Windows 平台执行任务时的10类陷阱（编码、URL解析、路径分隔符、命令链接、引号差异、heredoc、管道、脚本扩展、行尾符、环境变量），整合项目已有4个Windows文档并提供统一索引与快速诊断流程 | 2026-07-06 | windows、powershell、platform-compatibility、url-parsing、encoding、path-separator、shell-differences、quoting、line-ending、ai-agent |
| [Windows PowerShell 不支持 heredoc 语法](../../dev/operations/windows-powershell-heredoc.md) | 记录 Windows PowerShell 环境下 heredoc 语法不可用的替代方案 | 2026-06-23 | windows、powershell、shell、heredoc、git |
| [Windows PowerShell 文本管道可能污染中文文档输出](../../dev/operations/windows-powershell-pipe-utf8.md) | 记录 Windows PowerShell 下将 Python 中文 stdout 通过文本管道写入文件时可能发生的转码污染，以及推荐的安全写回方案 | 2026-06-30 | windows、powershell、encoding、utf-8、pipe、set-content、python、docs |
| [Windows终端UTF-8编码完整配置指南](../../dev/operations/windows-terminal-utf8-complete-guide.md) | 系统性解决Windows终端中文乱码问题的完整指南，涵盖系统级/用户级/项目级三层配置方案 | 2026-07-01 | windows、powershell、cmd、utf-8、encoding、gbk、chcp、乱码 |

### dev/quality-assurance

| 标题 | 摘要 | 日期 | 标签 |
|------|------|------|------|
| [找三个人杠一遍：对抗评审标准化SOP](../../dev/quality-assurance/adversarial-review-sop.md) |  |  | - |
| [如何高效啃技术文档？七概念实战案例](../../dev/quality-assurance/reading-tech-docs-case.md) |  |  | - |
| [知识评审清单模板（2份开箱即用）](../../dev/quality-assurance/review-checklist-templates.md) |  |  | - |
| [没人帮你杠？四种自己给自己挑错的方法](../../dev/quality-assurance/solo-review-methods.md) |  |  | - |

### dev/tech

| 标题 | 摘要 | 日期 | 标签 |
|------|------|------|------|
| [01 · 八段制片管线全景与术语词典](../../dev/tech/article-to-video-wiki/concepts/01-pipeline.md) |  | 2026-10-18 | - |
| [02 · 五层工具选型图谱（2026-10 时点）](../../dev/tech/article-to-video-wiki/concepts/02-tool-map.md) |  | 2026-10-18 | - |
| [03 · TRAE 落地工作流：从零代码到 Skill 编排](../../dev/tech/article-to-video-wiki/concepts/03-trae-workflow.md) |  | 2026-10-18 | - |
| [04 · 三种配方、成本账与避坑清单](../../dev/tech/article-to-video-wiki/concepts/04-recipes-and-pitfalls.md) |  | 2026-10-18 | - |
| [V 对抗审查记录：文章转动漫/短剧 Wiki 教程](../../dev/tech/article-to-video-wiki/references/adversarial-review.md) |  | 2026-10-18 | - |
| [信源台账：文章转动漫/短剧工具链（S01~S127 + L1~L6）](../../dev/tech/article-to-video-wiki/references/source-inventory.md) |  | 2026-10-18 | - |
| [log](../../dev/tech/edgeone-pages-deploy/log.md) |  |  | - |
| [EdgeOne Pages 平台概览与适用场景](../../dev/tech/edgeone-pages-deploy/concepts/00-overview.md) |  |  | edgeone、pages、hosting、cdn、overview |
| [edgeone CLI 安装与 Windows 排错](../../dev/tech/edgeone-pages-deploy/concepts/01-cli-install.md) |  |  | edgeone、cli、npm、install、troubleshooting、windows |
| [登录与鉴权：站点选择与两种登录方式](../../dev/tech/edgeone-pages-deploy/concepts/02-login-auth.md) |  |  | edgeone、login、auth、token、china、global |
| [部署静态站点（无构建步骤）](../../dev/tech/edgeone-pages-deploy/concepts/03-deploy-static.md) |  |  | edgeone、deploy、static、html、tutorial |
| [部署需构建的前端项目](../../dev/tech/edgeone-pages-deploy/concepts/04-deploy-framework.md) |  |  | edgeone、deploy、framework、vite、next、build |
| [解析部署产物：URL、项目 ID 与落区](../../dev/tech/edgeone-pages-deploy/concepts/05-deploy-output.md) |  |  | edgeone、deploy-url、project-id、console、domain |
| [故障排查速查表](../../dev/tech/edgeone-pages-deploy/concepts/06-troubleshooting.md) |  |  | edgeone、troubleshooting、faq、errors |
| [实战：把 designer-portfolio 静态作品集部署上线](../../dev/tech/edgeone-pages-deploy/examples/00-static-portfolio-full-flow.md) |  |  | edgeone、example、static-site、portfolio、hands-on |
| [EdgeOne Pages 部署教程信源登记](../../dev/tech/edgeone-pages-deploy/references/00-sources.md) |  |  | edgeone、pages、sources、reference |
| [caffe-ffi Conv v4 OpenMP 并行优化技术总结](../../dev/tech/experiments/caffe-ffi-conv-v4-optimization-summary.md) | caffe-ffi Conv 层 OpenMP 并行优化（v4）的技术总结，覆盖并行策略、环境变量配置、抖动诊断与生产部署指南，供团队内部分享。 |  | - |
| [Caffe-FFI 层性能埋点 C++ 模板](../../dev/tech/experiments/caffe-ffi-perf-instrumentation-template.md) |  |  | - |
| [TVM Relax 前端 MLP 实验记录](../../dev/tech/experiments/p2-13-tvm-relax-mlp-experiment.md) | TVM Relax 前端 nn.Module API 的最小 MLP 实验，展示从模型定义到 export 导出链路的验证样例，可作为 Relax 前端学习与回归参考。 |  | - |
| [onnx-pytorch v1.1.0 发布说明](../../dev/tech/experiments/release-onnx-pytorch-v1-1.md) |  | 2026-08-15 | - |
| [onnx-quantized v2.0.0 发布说明](../../dev/tech/experiments/release-onnx-quantized-v2.md) |  | 2026-08-14 | - |
| [fast-anything 知识包生成日志](../../dev/tech/fast-anything-wiki/log.md) | 记录 2026-11-27 一次完整的 R→I→E→V→C 生成：45 条事实、6 条洞察、1 个模式、12 项 P0 核验、8 条对抗意见，以及落盘文件清单与校验命令。 | 2026-11-27 | log、OKF、seven-concepts |
| [01 定位与机制：为什么只改 5% 也能快 116 倍](../../dev/tech/fast-anything-wiki/concepts/01-positioning-and-mechanism.md) | fast-anything 的收益公式不是『Rust 比 Python 快 N 倍』，而是『热点占比 × 单函数加速 ÷ 跨语言边界次数』；理解 covered_by 与纯函数边界，才能判断它在你项目里是否成立。 | 2026-11-27 | Rust、性能优化、热点函数、covered_by、跨语言调用、OKF |
| [02 七段流水线：从 scan 到 report 的完整操作](../../dev/tech/fast-anything-wiki/concepts/02-pipeline-and-commands.md) | 按可直接照做的顺序讲清 fast-anything：环境准备、doctor、go 一键流程、六条分步命令的输入输出、MCP 8 工具与 Claude/Codex 插件，以及一个 Python 热点函数的端到端走法。 | 2026-11-27 | fast-anything、CLI、MCP、快速上手、性能优化、OKF |
| [03 等价性验证与可逆启用：500 条真实调用的裁判](../../dev/tech/fast-anything-wiki/concepts/03-verification-and-reversibility.md) | 验证不是『跑测试』，而是『用真实调用定义行为契约』：录制 500 条、派生边界、留出 1/5 防过拟合、按相对误差比值、异常类型必须匹配；再叠加启用门与一键回滚，才构成可上线的替换流程。 | 2026-11-27 | 等价性验证、holdout、浮点比较、可逆重构、回滚、OKF |
| [04 语言矩阵：十种语言的绑定、profiling 与可移植边界](../../dev/tech/fast-anything-wiki/concepts/04-language-matrix.md) | 10 行/11 项语言支持的完整对照：哪些语言有原生 Rust 绑定（PyO3/napi-rs），哪些走统一 C ABI+JSON 桥；每种语言的 profiling 手段、版本门槛、能移植的函数形态与 blocked 原因。 | 2026-11-27 | PyO3、napi-rs、FFI、JFR、pprof、EventPipe、Rprof、语言支持、OKF |
| [05 配方与避坑：三类场景、八条反模式与选型决策树](../../dev/tech/fast-anything-wiki/concepts/05-recipes-and-pitfalls.md) | 三类可直接套用的配方（批处理热点、服务端纯函数、库/CLI）、八条反模式、与六种替代方案的对比表、成本模型和上线验收清单。 | 2026-11-27 | 性能优化、技术选型、反模式、Cython、Numba、缓存、OKF |
| [V 阶段对抗审查记录：8 条攻击与回归处置](../../dev/tech/fast-anything-wiki/references/adversarial-review.md) | 8 条攻击意见全部采纳：标题数字标注时点、机制描述降为 P1、可逆性限定范围、录制数据脱敏、补 doctor 与最小示例、npm/crates 版本核对、基准适用性判据、成功率标为未知。 | 2026-11-27 | 对抗审查、质量控制、OKF、seven-concepts |
| [信源台账（S01～S10）](../../dev/tech/fast-anything-wiki/references/source-inventory.md) | S01 源文；S02 GitHub API 仓库元数据；S03 README；S04 CHANGELOG；S05 仓库内置 SKILL.md；S06 npm registry；S07 crates.io；S08 仓库文件树；S09 issue/PR 列表；S10 微信页面运行时元信息。 | 2026-11-27 | 信源、溯源、核验、OKF |
| [P0 核验报告：源文 12 项声明的逐条裁定](../../dev/tech/fast-anything-wiki/references/verification.md) | 12 项声明逐条裁定：3.8K/4 天已过期；『11 种语言』是计数口径；『逐字节比对』是硬错误（实际按值比较）；『1e-9 以内』应为相对误差；『完全可逆』需限定范围；116× 与 148/500 成立但需标注任务与硬件。 | 2026-11-27 | 核验、勘误、事实核查、OKF |
| [free-threading-container-wiki 生成日志](../../dev/tech/free-threading-container-wiki/log.md) |  | 2026-12-10 | - |
| [现状与术语：版本、ABI、镜像与最小口径](../../dev/tech/free-threading-container-wiki/concepts/01-landscape-and-terms.md) |  | 2026-12-10 | - |
| [最小镜像构建：PBS 预编译与两档运行层](../../dev/tech/free-threading-container-wiki/concepts/02-minimal-image-build.md) |  | 2026-12-10 | - |
| [Agent 容器管理接口与最小生命周期](../../dev/tech/free-threading-container-wiki/concepts/03-agent-container-management.md) |  | 2026-12-10 | - |
| [安全边界与容器运维](../../dev/tech/free-threading-container-wiki/concepts/04-security-and-operations.md) |  | 2026-12-10 | - |
| [容器路线选型决策与验收](../../dev/tech/free-threading-container-wiki/concepts/05-selection-and-verification.md) |  | 2026-12-10 | - |
| [V 对抗审查记录](../../dev/tech/free-threading-container-wiki/references/adversarial-review.md) |  | 2026-12-10 | - |
| [本机实测记录](../../dev/tech/free-threading-container-wiki/references/local-validation.md) |  | 2026-12-10 | - |
| [信源台账](../../dev/tech/free-threading-container-wiki/references/source-inventory.md) |  | 2026-12-10 | - |
| [2026-12-10 测试执行报告](../../dev/tech/free-threading-container-wiki/references/test-execution-20261210.md) |  | 2026-12-10 | - |
| [未验证场景测试计划](../../dev/tech/free-threading-container-wiki/references/unverified-scenarios-test-plan.md) |  | 2026-12-10 | - |
| [gemini-api-cli 教程变更日志](../../dev/tech/gemini-api-cli-wiki/log.md) | 按 R→I→E→V→C（depth=deep）生成；G1/G2/G3/G4/V 五门通过，落盘 docs/knowledge/tech/gemini-api-cli-wiki/。 | 2026-11-27 | gemini-api-cli、changelog、seven-concepts |
| [总览：它是什么、不是什么、三层职责](../../dev/tech/gemini-api-cli-wiki/concepts/00-overview.md) | 三层职责：宿主 Agent 规划、gemini-api 执行、Gemini API 提供模型与托管 agent；判断标准是宿主能否在不读外部文档的情况下完成调用。 | 2026-11-27 | gemini-api-cli、overview、agent-integration |
| [安装与认证：三种装法、四级凭据、先 dry-run](../../dev/tech/gemini-api-cli-wiki/concepts/01-install-auth.md) | 三种安装方式（脚本/Go/预编译包）、凭据优先级 flag>env>keyring>config、dry-run 不读钥匙串也不联网；v0.5.0 无 install-skill。 | 2026-11-27 | gemini-api-cli、installation、authentication、dry-run |
| [命令地图：20 个顶层命令、9 个组、6 个默认模型](../../dev/tech/gemini-api-cli-wiki/concepts/02-command-map.md) | 20 个顶层命令、9 个命令组、6 个默认模型；给出按任务选命令的对照表与模型过期后的刷新方式。 | 2026-11-27 | gemini-api-cli、command-map、models |
| [媒体流水线：五条创建命令与产物契约](../../dev/tech/gemini-api-cli-wiki/concepts/03-media-pipeline.md) | 媒体命令统一遵守「写文件 + 回路径」契约；--out 传目录自动命名、传文件按名写入；-o json 返回 path/kind/size_bytes 信封。 | 2026-11-27 | gemini-api-cli、media、image、tts、video、music |
| [理解与文件：analyze、transcribe、20 MB 与 48 小时](../../dev/tech/gemini-api-cli-wiki/concepts/04-understand-files.md) | analyze 收 YouTube 但不产字幕，transcribe 只收本地音视频；20 MB 是请求预算（约 14 MB 媒体），超出先 files upload，48h 后失效。 | 2026-11-27 | gemini-api-cli、analyze、transcribe、files-api |
| [托管 Agent 与异步：ID 为纽带的长任务](../../dev/tech/gemini-api-cli-wiki/concepts/05-agent-async.md) | 长任务统一用 ID 交接：agent run --background 返回 interaction ID，agent status 查询，previous-interaction-id 续接；triggers 定时、webhooks 回调。 | 2026-11-27 | gemini-api-cli、agent、async、interaction-id |
| [机器接口：让 Agent 不读文档也能用](../../dev/tech/gemini-api-cli-wiki/concepts/06-machine-interface.md) | 四个自描述开关（--help/--usage/--schema/--dry-run）+ 一个机器模式（--agent-mode）+ 5 种输出 + 4 个退出码，构成 Agent 可发现的接口。 | 2026-11-27 | gemini-api-cli、machine-interface、agent-mode、exit-codes |
| [自托管与安全：两种拓扑、七个工具、三道边界](../../dev/tech/gemini-api-cli-wiki/concepts/07-self-hosted-security.md) | 自托管把工具执行放进你控制的算力：connect 单 worker 或 poll+serve 分离；7 个内置工具；生产必须容器/微虚机隔离、沙箱零 Key、egress 白名单。 | 2026-11-27 | gemini-api-cli、self-hosted、security、sandbox |
| [边界、反模式与「能力外设化」模式](../../dev/tech/gemini-api-cli-wiki/concepts/08-boundaries-pattern.md) | 四条洞察 + 一个可迁移模式「能力外设化」：单一返回值、自描述、离线预演、异步句柄；附五条反模式与迁移检验。 | 2026-11-27 | gemini-api-cli、boundaries、anti-pattern、pattern |
| [示例：三条端到端 Agent 工作流](../../dev/tech/gemini-api-cli-wiki/examples/01-agent-workflows.md) | 三条工作流分别演示媒体产物、文件上传+转写、后台 agent+webhook；全部以 v0.5.0 的命令与 flag 为准。 | 2026-11-27 | gemini-api-cli、example、workflow |
| [V 阶段对抗审查记录：四视角 9 条意见](../../dev/tech/gemini-api-cli-wiki/references/adversarial-review.md) | 9 条攻击意见：3 条推翻初稿结论（YouTube 字幕、『只吐路径』、命令数量口径），3 条补限制条件，2 条改结构，1 条驳回；全部有裁决理由。 | 2026-11-27 | gemini-api-cli、adversarial-review、okf |
| [编号事实（续）：F-033～F-053 运行面与声明](../../dev/tech/gemini-api-cli-wiki/references/facts-runtime.md) | F-033～F-053 共 21 条：理解与文件 6 条、异步 5 条、机器接口 5 条、自托管 3 条、短讯声明 2 条。 | 2026-11-27 | gemini-api-cli、facts、okf |
| [编号事实清单：F-001～F-053](../../dev/tech/gemini-api-cli-wiki/references/facts.md) | "F-001～F-032 共 32 条，全部指向 S01～S15；数量类事实（20 个顶层命令、9 个命令组、6 个默认模型）由脚本或源码独立复核。"} | 2026-11-27 | gemini-api-cli、facts、okf |
| [信源登记：gemini-api-cli（S01～S12）](../../dev/tech/gemini-api-cli-wiki/references/source-inventory.md) | 12 个信源家族：A 级 4（tag 代码/发布/安装脚本/依赖清单）、B 级 3（README、self-hosted 文档、CONTRIBUTING）、C 级 1（公众号短讯）、D 级 2（GitHub API、main 分支快照）；全部指向固定 tag v0.5.0 或明确采集时点。 | 2026-11-27 | gemini-api-cli、source-inventory、okf |
| [P0 核验报告：短讯 12 项声明与 8 项计数断言](../../dev/tech/gemini-api-cli-wiki/references/verification.md) | 12 项声明中 6 项通过、3 项有条件通过、1 项不通过（YouTube 直接转字幕）、2 项不可在仓库内核验；计数断言 8/8 一致。 | 2026-11-27 | gemini-api-cli、verification、fact-check、okf |
| [ListenHub API 规范——Authentication（认证与基础 URL）](../../dev/tech/listenhub/listenhub-api-authentication.md) | 沉淀 ListenHub 开放平台的统一认证规范：环境变量 LISTENHUB_API_KEY、基础 URL、必备请求头（Authorization/Content-Type/X-Source）、curl 模板与安全注意事项。所有 Key 均以占位符表示。 | 2026-08-07 | listenhub、api、authentication、security、marswave |
| [ListenHub API 规范——Image Generation（AI 图片生成）](../../dev/tech/listenhub/listenhub-api-image.md) | 沉淀 ListenHub AI 图片生成接口规范：POST /images/generation，记录请求参数（provider/prompt/model/imageConfig/referenceImages）、宽高比表、参考图 URL/base64 两种格式、同步 base64 返回与调用要点。 | 2026-08-07 | listenhub、api、image-gen、image-generation、gemini、marswave |
| [ListenHub API 规范——Podcast（播客节目生成）](../../dev/tech/listenhub/listenhub-api-podcast.md) | 沉淀 ListenHub 播客生成接口规范：POST /podcast/episodes 创建节目、GET /podcast/episodes/{episodeId} 查询状态结果，记录接口用途、关键参数（speakers/query/sources/language/mode）与调用要点（异步轮询、两段式生成）。 | 2026-08-07 | listenhub、api、podcast、marswave |
| [ListenHub API 规范——Speakers（主播列表）](../../dev/tech/listenhub/listenhub-api-speakers.md) | 沉淀 ListenHub 主播列表接口规范：GET /speakers/list，记录查询参数（language/status）、响应字段（name/speakerId/demoAudioUrl/gender/language）与调用要点；含内置默认主播表。 | 2026-08-07 | listenhub、api、speakers、marswave |
| [ListenHub API 规范——Storybook（解说视频/故事本）](../../dev/tech/listenhub/listenhub-api-storybook.md) | 沉淀 ListenHub 解说视频（Storybook）接口规范：POST /v1/storybook/episodes 创建、GET 查询状态结果、POST /v1/storybook/episodes/{episodeId}/video 触发视频生成，记录参数（sources/speakers/language/mode）、mode 取值与调用要点。 | 2026-08-07 | listenhub、api、storybook、explainer、video、marswave |
| [ListenHub API 规范——TTS / Speech（文本转语音）](../../dev/tech/listenhub/listenhub-api-tts.md) | 沉淀 ListenHub 文本转语音（TTS）两套接口规范：/v1/tts（单声、低延迟、同步 MP3 流）与 /v1/speech（多角色脚本转音频），记录接口用途、关键参数与调用要点。 | 2026-08-07 | listenhub、api、tts、speech、marswave |
| [ListenHub 技能集总览——asr/tts/podcast/image-gen/content-parser/explainer 设计模式与共享规范](../../dev/tech/listenhub/listenhub-skill-set-overview.md) | 沉淀 flexloop chaos 技能库中 6 个内容生成类 AI 技能（asr/tts/podcast/image-gen/content-parser/explainer）的触发词、能力定位、API 依赖与共享通用模式（异步轮询/错误处理/@file/交互式参数收集），并说明已废弃的 listenhub 单体技能状态。 | 2026-08-07 | listenhub、skill、ai-skill、api-integration、design-pattern、marswave |
| [free-llm-api-summary](../../dev/tech/llm-api/free-llm-api-summary.md) |  | 2026-09-10 | 大模型、免费API、Token、LLM、资源汇总 |
| [GLM 大模型调用可复用示例（本地加载 + API 调用）](../../dev/tech/llm-api/glm-model-call-example.md) | 从 chaos/flexloop/models 沉淀的 GLM 大模型调用可复用示例：本地模型加载（transformers + torch）与 Z.AI 云端 API 调用（zai-sdk）两种方式，含脱敏代码与环境变量配置说明。 | 2026-08-07 | glm、llm、transformers、zai、huggingface、python |
| [llm-unified-api-subscription-guide](../../dev/tech/llm-api/llm-unified-api-subscription-guide.md) |  | 2026-09-22 | 大模型、API、统一管理、订阅、LLM网关、MaaS、合规选型 |
| [Medium 知识包变更日志](../../dev/tech/medium-wiki/log.md) | Medium 知识包生成过程记录：R→I→E→V→C 各阶段事件。 | 2026-10-20 | medium、changelog |
| [Medium 平台总览：从"思想之地"到注意力订阅平台](../../dev/tech/medium-wiki/concepts/00-overview.md) | Medium 是 2012 年由 Evan Williams 创立的美国在线出版平台，以阅读时间而非流量为核心计量单位，靠会员订阅与 Partner Program 而非广告变现。 | 2026-10-20 | medium、publishing-platform、social-journalism、evan-williams、content-platform |
| [Medium 历史时间线：2012–2026](../../dev/tech/medium-wiki/concepts/01-timeline.md) | Medium 十五年历程分三阶段：设计时代以产品美学赢得长篇内容地位，商业模式时代靠会员订阅确立收入但伤害作者信任，转型时代经资本重组与内容治理于 2024 年首次月度盈利。 | 2026-10-20 | medium、timeline、history、business-model、turnaround |
| [Medium 产品形态与设计理念：为"深读"而生的交互系统](../../dev/tech/medium-wiki/concepts/02-product-design.md) | Medium 的产品哲学是把写作与阅读体验打磨到极致，用 Claps/Tags/高亮/阅读指标等机制把'深度'而非'流量'变成可观察、可分配的信号。 | 2026-10-20 | medium、product-design、claps、tags、publications、reading-metrics、ui-ux |
| [Medium 商业模式：会员订阅 + Partner Program 的分成引擎](../../dev/tech/medium-wiki/concepts/03-business-model.md) | Medium 以 $5/月或 $50/年会员订阅为收入核心，Partner Program 按会员阅读时长把订阅费分配给作者；历经原生广告→会员+分成→内容治理的三阶段商业化演进。 | 2026-10-20 | medium、business-model、membership、partner-program、monetization、subscription |
| [Medium 技术架构：从 Node.js 单体到 AWS 全栈](../../dev/tech/medium-wiki/concepts/04-architecture.md) | Medium 技术栈以 Node.js 为主应用、AWS 为基础设施、Go 处理图片服务；个性化推荐系统 Elevators 于 2020 年公开。技术细节公开资料有限。 | 2026-10-20 | medium、architecture、nodejs、aws、golang、recommendation、tech-stack |
| [Medium 内容生态与治理：作者关系、治理实验与全球访问限制](../../dev/tech/medium-wiki/concepts/05-ecosystem-governance.md) | Medium 的内容生态以质量为旗号却长期受作者信任危机困扰；公司治理经历合弄制实验与工会运动；内容审核在克制干预与平台责任间摇摆；并曾在多国遭遇访问限制。 | 2026-10-20 | medium、ecosystem、governance、moderation、holacracy、authors |
| [Medium 竞争格局：与 Substack、Ghost 的范式分岔](../../dev/tech/medium-wiki/concepts/06-competition.md) | Medium 与 Substack 代表'平台拥有受众'与'作者拥有受众'两种范式；Substack 以 10% 抽成与可导出邮件列表验证了去平台化模式，Medium 以算法分发换取低门槛发现。 | 2026-10-20 | medium、substack、ghost、competition、creator-economy、newsletter |
| [2022–2025 转型复盘：Stubblebine 的扭亏之战](../../dev/tech/medium-wiki/concepts/07-turnaround.md) | 2022 年 Medium 月亏约 250-260 万美元，Stubblebine 通过资本重组（recap）、裁员 250 人到 77 人、内容质量治理三线并进，于 2024-08 首次月度盈利，成为内容平台扭亏的罕见案例。 | 2026-10-20 | medium、turnaround、stubblebine、recap、content-governance、profitability |
| [作者收入模式演算：Medium vs Substack（示例）](../../dev/tech/medium-wiki/examples/01-author-earnings-model.md) | 同一作者的两种收入路径演算：Medium 按会员阅读时长分成（收入不确定、随算法波动）；Substack 按订阅人数线性分成（90% 归作者），并讨论各模式对头部/长尾作者的含义。 | 2026-10-20 | medium、substack、earnings-model、worked-example、creator-economy |
| [V 对抗审查记录：Medium 知识包](../../dev/tech/medium-wiki/references/adversarial-review.md) | 四视角对抗审查共提出 9 条意见，采纳 5 条实质修正：补充口径并列、修正示例表述、强化数据标注、收敛推断、明确限制。 | 2026-10-20 | medium、adversarial-review、quality-gate、verification |
| [Medium 知识包信源台账（S01–S13）](../../dev/tech/medium-wiki/references/source-inventory.md) | 13 个信源家族覆盖维基百科镜像、官方帮助中心、行业深度复盘、转型复盘转述与竞品分析；所有数字标注机构+时间+口径。 | 2026-10-20 | medium、sources、provenance、evidence |
| [01-platform-and-repository](../../dev/tech/openkylin/docs-wiki/concepts/01-platform-and-repository.md) |  |  | - |
| [02-release-lifecycle](../../dev/tech/openkylin/docs-wiki/concepts/02-release-lifecycle.md) |  |  | - |
| [03-install-paths](../../dev/tech/openkylin/docs-wiki/concepts/03-install-paths.md) |  |  | - |
| [04-desktop-usage](../../dev/tech/openkylin/docs-wiki/concepts/04-desktop-usage.md) |  |  | - |
| [05-ai-stack](../../dev/tech/openkylin/docs-wiki/concepts/05-ai-stack.md) |  |  | - |
| [06-developer-infrastructure](../../dev/tech/openkylin/docs-wiki/concepts/06-developer-infrastructure.md) |  |  | - |
| [07-community-and-contribution](../../dev/tech/openkylin/docs-wiki/concepts/07-community-and-contribution.md) |  |  | - |
| [adversarial-review](../../dev/tech/openkylin/docs-wiki/references/adversarial-review.md) |  |  | - |
| [openKylin 3.0 Kylin AI SDK 文字识别（OCR）能力落机 POC 实测（Desktop WSL）](../../dev/tech/openkylin/docs-wiki/references/ai-sdk-ocr-poc.md) |  | 2026-10-08 | - |
| [openKylin 3 AI 子系统源码架构剖析：两代 SDK、运行时 D-Bus 与引擎插件层（huanghe 本机核验）](../../dev/tech/openkylin/docs-wiki/references/ai-subsystem-source-architecture.md) | 在 openKylin-3.0-desktop WSL（huanghe）上以 dpkg/apt 只读核验结合 Gitee 上游源码（kylin-ai-subsystem、kylin-ai-engine、kysdk-ai-common、libkysdk-genai-*、kylin-ondevice-nlp-engine、libkylin-ai-base），还原 openKylin 3 AI 子系统的真实分层：Gen1 libkylin-ai-base2 与 Gen2 kysdk 1.1 两套 SDK 同机并存、SDK 全部是 D-Bus/IPC 代理不含推理、Gen2 走 per-uid 私有 unix socket 接 kylin-ai-runtime、引擎以 C++ AbstractAiEngine 插件方式接入、本地文本生成链路终点是预装的 kytensor(Triton)+llama.cpp，并给出 huanghe 官方源组件可用性矩阵与源码分支错位的证据边界。 | 2026-10-08 | - |
| [full-catalog](../../dev/tech/openkylin/docs-wiki/references/full-catalog.md) |  |  | - |
| [openKylin 3 显示服务器双栈：kylin-wayland-compositor 与 KWin/Xorg 源码剖析（huanghe 本机核验）](../../dev/tech/openkylin/docs-wiki/references/kylin-wayland-compositor-architecture.md) | 以 openKylin-3.0-desktop WSL（huanghe）本机包/会话/设备只读核验结合 Gitee kylin-wayland-compositor（openkylin/huanghe 分支）源码审阅，还原 openKylin 3 的显示服务器双栈：物理态默认 Wayland 合成器 kywc（基于 wlroots 0.17 的 C 项目，drm/fbdev/嵌套三后端、兼容 KDE Plasma 与 UKUI 私有协议、用户态 systemd 拉起 ukui-session），与 xrdp/Xorg 路径使用的 KWin 5.24 X11 栈并存；并以 WSL 无 /dev/dri、无 /dev/fb*、仅有 /dev/dxg + WSLg weston(rdp-backend) 的设备事实，界定 WSL 用户实际处于 X11 孤岛，kywc 嵌套 WSLg 仅源码可行而未实测。 | 2026-10-08 | - |
| [openKylin 3.0 架构适配评估草案：纸面预评估、风险登记与 POC 验证方案](../../dev/tech/openkylin/docs-wiki/references/openkylin-v3-adaptation-assessment.md) | 基于同知识包两份已验证报告（62 条项目事实、44 条文档平台事实与 3.0 WSL 本机实测），对 openKylin 3.0（Huanghe）做适配前纸面预评估：覆盖工具链跨代、不可变系统、多架构、图形栈、后量子安全、智能体底座、工程供应链 7 个维度，登记 12 项风险，给出软件/硬件/AI 智能体三类适配主体的工作路径、版本策略矩阵与 P0–P5 六阶段 POC 方案。本文为草案 v0.1，所有结论未经实机 POC 验证。 | 2026-09-29 | - |
| [openKylin 全面调研：从桌面根社区到 Agent OS 的事实、洞察与模式](../../dev/tech/openkylin/docs-wiki/references/project-overview.md) | 以七概念方法论（R→I→E→V，standard）全面调研 openKylin：62 条多源事实（2022 社区成立至 2026-09 openKylin 3.0）、4 条四元组洞察、2 个可迁移模式（根社区—商业发行版双轮 / OS 智能体原生化四级演进）、4 视角对抗审查与采纳修正、与优麒麟/银河麒麟/统信 UOS/openEuler 的版图界定。 | 2026-09-29 | - |
| [source-inventory](../../dev/tech/openkylin/docs-wiki/references/source-inventory.md) |  |  | - |
| [openKylin 3.0 Desktop WSL 桌面启动与日常使用教程（Windows 10/11 实测）](../../dev/tech/openkylin/docs-wiki/references/wsl-desktop-startup-tutorial.md) |  | 2026-10-08 | - |
| [openKylin 3.0 双 WSL 镜像对照与选型参考（Desktop WSL 已于 2026-10-08 落机实测）](../../dev/tech/openkylin/docs-wiki/references/wsl-dual-image-selection.md) |  | 2026-09-30 | - |
| [openKylin 3.0 WSL 安装与稀疏 VHD 实操指南（Windows 10 实测）](../../dev/tech/openkylin/docs-wiki/references/wsl-install-sparse-vhd-guide.md) |  | 2026-09-29 | - |
| [00-overview](../../dev/tech/openkylin/openeuler-comparison/concepts/00-overview.md) |  |  | - |
| [01-positioning-and-scenarios](../../dev/tech/openkylin/openeuler-comparison/concepts/01-positioning-and-scenarios.md) |  |  | - |
| [02-governance-and-ecosystem](../../dev/tech/openkylin/openeuler-comparison/concepts/02-governance-and-ecosystem.md) |  |  | - |
| [03-release-lifecycle](../../dev/tech/openkylin/openeuler-comparison/concepts/03-release-lifecycle.md) |  |  | - |
| [04-technology-stack](../../dev/tech/openkylin/openeuler-comparison/concepts/04-technology-stack.md) |  |  | - |
| [05-selection-guide](../../dev/tech/openkylin/openeuler-comparison/concepts/05-selection-guide.md) |  |  | - |
| [adversarial-review](../../dev/tech/openkylin/openeuler-comparison/references/adversarial-review.md) |  |  | - |
| [source-inventory](../../dev/tech/openkylin/openeuler-comparison/references/source-inventory.md) |  |  | - |
| [openKylin WSL 开发工具包（okw）](../../dev/tech/openkylin/references/wsl-devkit-guide.md) | openKylin WSL 开发工具包（okw）入口指针页：唯一真源位于 apps/dev-tools/openkylin-wsl-devkit/doc/（Sphinx + MyST 站点），本页登记 8 篇原子页入口，文档正文不在 docs 分区内维护。 | 2026-10-22 | openkylin、wsl、devkit |
| [log](../../dev/tech/phonepal-wiki/log.md) |  |  | - |
| [PhonePal 全景：一个「框架 + 技能」的手机助手](../../dev/tech/phonepal-wiki/concepts/00-overview.md) |  |  | phonepal、overview、android、agent、accessibility |
| [分层与依赖：8 个模块如何拼成一个手机助手](../../dev/tech/phonepal-wiki/concepts/01-architecture.md) |  |  | phonepal、architecture、modules、gradle、dependency-injection |
| [一轮聊天：系统提示词、6 个工具与工具循环](../../dev/tech/phonepal-wiki/concepts/02-chat-and-tools.md) |  |  | phonepal、chat、tool-calling、prompts、memory |
| [操作循环：观察、一步动作、反馈](../../dev/tech/phonepal-wiki/concepts/03-operator-loop.md) |  |  | phonepal、operator-loop、accessibility、llm、agent-loop |
| [安全闸门：模型之外的 allow / ask / deny](../../dev/tech/phonepal-wiki/concepts/04-sentinel.md) |  |  | phonepal、sentinel、safety、policy、audit、permission |
| [记忆：Basic Memory 笔记与中文检索](../../dev/tech/phonepal-wiki/concepts/05-memory.md) |  |  | phonepal、memory、basic-memory、markdown、bm25、cjk、retrieval |
| [技能与 flow：用两个文件教会 App 一个新场景](../../dev/tech/phonepal-wiki/concepts/06-skills-and-flows.md) |  |  | phonepal、skills、flow-yaml、parser、validation |
| [无障碍手眼：截屏、节点压缩与手势执行](../../dev/tech/phonepal-wiki/concepts/07-hands-accessibility.md) |  |  | phonepal、accessibility、android、screenshot、node-tree、gesture |
| [模型客户端：OpenAI 兼容层的重试、降级与脱敏](../../dev/tech/phonepal-wiki/concepts/08-llm-client.md) |  |  | phonepal、llm、openai、retry、json-mode、redaction |
| [CLI 与轨迹：把手机上的运行变成可读证据](../../dev/tech/phonepal-wiki/concepts/09-cli-and-traces.md) |  |  | phonepal、cli、adb、traces、logcat、debugging |
| [可迁移的工程模式与边界](../../dev/tech/phonepal-wiki/concepts/10-engineering-patterns.md) |  |  | phonepal、patterns、agent-architecture、safety、testability、engineering |
| [示例：逐行解剖 taxi-home 技能](../../dev/tech/phonepal-wiki/examples/01-skill-anatomy.md) |  |  | phonepal、example、skill、flow-yaml、taxi-home |
| [示例：CLI 迭代剧本（无设备也能做完一半）](../../dev/tech/phonepal-wiki/examples/02-cli-workflow.md) |  |  | phonepal、example、cli、adb、lint、traces |
| [示例：用测试替身跑通一次手机任务](../../dev/tech/phonepal-wiki/examples/03-test-doubles.md) |  |  | phonepal、example、testing、fakes、kotlin、agent |
| [信源登记：PhonePal（xiaoman）源码快照](../../dev/tech/phonepal-wiki/references/00-source-inventory.md) |  |  | phonepal、xiaoman、source-inventory、android、kotlin、okf |
| [关键类型与签名索引（可 Grep 核验）](../../dev/tech/phonepal-wiki/references/01-api-map.md) |  |  | phonepal、api-map、kotlin、signatures、reference |
| [对抗审查记录：PhonePal Wiki 的 V 阶段核验](../../dev/tech/phonepal-wiki/references/02-adversarial-review.md) |  |  | phonepal、adversarial-review、verification、quality-gate、okf |
| [log](../../dev/tech/pinedrama/log.md) |  |  | - |
| [PineDrama 产品概览](../../dev/tech/pinedrama/concepts/00-overview.md) |  |  | pinedrama、tiktok、bytedance、short-drama、overview |
| [PineDrama 上线与扩张时间线](../../dev/tech/pinedrama/concepts/01-timeline.md) |  |  | pinedrama、timeline、tiktok、short-drama |
| [PineDrama 产品形态与功能](../../dev/tech/pinedrama/concepts/02-product-features.md) |  |  | pinedrama、product、features、ux、short-drama |
| [PineDrama 免费 IAA 商业模式](../../dev/tech/pinedrama/concepts/03-iaa-business-model.md) |  |  | pinedrama、iaa、business-model、advertising、monetization、redfruit |
| [PineDrama 区域市场——印尼与巴西为何贡献 82% 下载](../../dev/tech/pinedrama/concepts/04-regional-markets.md) |  |  | pinedrama、indonesia、brazil、emerging-markets、payments、iaa |
| [PineDrama 竞争格局与短剧出海行业剪刀差](../../dev/tech/pinedrama/concepts/05-competitive-landscape.md) |  |  | pinedrama、reelshort、dramabox、competition、market-size、short-drama |
| [字节战略——红果复刻、双轨漏斗与短剧 App 矩阵](../../dev/tech/pinedrama/concepts/06-bytedance-strategy.md) |  |  | pinedrama、bytedance、redfruit、tiktok-minis、strategy、app-matrix |
| [PineDrama 之前字节短剧出海的两次失败——Melolo 与 PikoShow](../../dev/tech/pinedrama/concepts/07-failed-predecessors.md) |  |  | pinedrama、melolo、pikoshow、localization、failure-lessons、southeast-asia、japan |
| [PineDrama 风险与展望——规模已验证，盈利未证明](../../dev/tech/pinedrama/concepts/08-risks-and-outlook.md) |  |  | pinedrama、risks、outlook、monetization、regulation、short-drama |
| [PineDrama 自动变现工作指南——内容供给方分账变现 Playbook](../../dev/tech/pinedrama/concepts/09-monetization-playbook.md) |  |  | pinedrama、tiktok、short-drama、monetization、playbook、creator、monetization-path |
| [PineDrama 调研信源登记](../../dev/tech/pinedrama/references/00-sources.md) |  |  | pinedrama、tiktok、bytedance、short-drama、sources、reference |
| [PineDrama 调研数据口径与冲突说明](../../dev/tech/pinedrama/references/01-data-caliber.md) |  |  | pinedrama、data-caliber、methodology、reference |
| [DaoMind 项目概览（道家哲学 TypeScript 框架）](../../dev/tech/project-overviews/p1-09-daomind-project-overview.md) | DaoMind 是基于道家哲学宇宙论的现代化 TypeScript 框架，采用 pnpm monorepo 架构，核心包覆盖无/有/行动/应用/时序/道宇宙六层抽象，含函数式错误处理与 DaoUniverse 桥接体系。 |  | - |
| [道衍 DaoYan 项目概览（帛书道德经 AI 对话系统）](../../dev/tech/project-overviews/p1-10-daoyan-project-overview.md) | 道衍是以马王堆帛书版《道德经》为权威底本的 AI 智慧对话系统，融合道家无为、佛家直心与 ψ=ψ(ψ) 万物理论，支持 5 大 AI 模型切换与 Agent API/MCP 开放接入。 |  | - |
| [DaoMind 2.0 哲学架构：无名/有名与 TypeScript 类型系统映射](../../dev/tech/project-overviews/p1-13-daomind-philosophy-architecture.md) | DaoMind 2.0 将帛书《道德经》"无名/有名"哲学概念与 TypeScript 类型/值空间进行映射，建立了独特的哲学驱动架构设计模式 |  | - |
| [MCP 技能开发与 REST API 集成规范——以道衍为例](../../dev/tech/project-overviews/p1-17-daoyan-mcp-skill-spec.md) | 以道衍（DaoYan）MCP Server 为例，说明 AI IDE 技能（Skill）定义、MCP 工具配置、REST API 调用与回答规范的完整模式 |  | - |
| [Reasonix 架构：Python AI Agent 分层设计模式](../../dev/tech/project-overviews/p1-18-reasonix-architecture.md) | DeepSeek-Reasonix 是一个配置驱动、多模型协作的 AI Coding Agent，采用清晰的分层架构（组装器+Provider+Agent+Controller），是 Python AI Agent 项目的优秀架构参考 |  | - |
| [01-ip-exposure-and-risk](../../dev/tech/public-server-hardening/concepts/01-ip-exposure-and-risk.md) |  |  | - |
| [02-exposure-survey-and-firewall](../../dev/tech/public-server-hardening/concepts/02-exposure-survey-and-firewall.md) |  |  | - |
| [03-ssh-and-brute-force-defense](../../dev/tech/public-server-hardening/concepts/03-ssh-and-brute-force-defense.md) |  |  | - |
| [04-patching-and-source-hiding](../../dev/tech/public-server-hardening/concepts/04-patching-and-source-hiding.md) |  |  | - |
| [05-web-service-hardening](../../dev/tech/public-server-hardening/concepts/05-web-service-hardening.md) |  |  | - |
| [06-least-privilege-and-isolation](../../dev/tech/public-server-hardening/concepts/06-least-privilege-and-isolation.md) |  |  | - |
| [07-monitoring-backup-and-resilience](../../dev/tech/public-server-hardening/concepts/07-monitoring-backup-and-resilience.md) |  |  | - |
| [08-executive-briefing](../../dev/tech/public-server-hardening/concepts/08-executive-briefing.md) |  |  | - |
| [adversarial-review](../../dev/tech/public-server-hardening/references/adversarial-review.md) |  |  | - |
| [source-inventory](../../dev/tech/public-server-hardening/references/source-inventory.md) |  |  | - |
| [Python 3.14 Free-Threading 适用场景分析](../../dev/tech/python-314/python-314-free-threading-scenario-analysis.md) |  | 2026-08-19 | python、free-threading、no-gil、concurrency、performance |
| [py314t — Python 3.14.6t（free-threading / no-GIL）环境使用说明](../../dev/tech/python-314/python-314t-conda-env-usage.md) |  |  | - |
| [01-landscape-and-taxonomy](../../dev/tech/python-agent-harness/concepts/01-landscape-and-taxonomy.md) |  |  | - |
| [02-harness-anatomy](../../dev/tech/python-agent-harness/concepts/02-harness-anatomy.md) |  |  | - |
| [03-framework-catalog](../../dev/tech/python-agent-harness/concepts/03-framework-catalog.md) |  |  | - |
| [04-coding-agent-track](../../dev/tech/python-agent-harness/concepts/04-coding-agent-track.md) |  |  | - |
| [05-selection-pattern](../../dev/tech/python-agent-harness/concepts/05-selection-pattern.md) |  |  | - |
| [06-context-economics-and-harness-decay](../../dev/tech/python-agent-harness/concepts/06-context-economics-and-harness-decay.md) |  |  | - |
| [adversarial-review](../../dev/tech/python-agent-harness/references/adversarial-review.md) |  |  | - |
| [source-inventory](../../dev/tech/python-agent-harness/references/source-inventory.md) |  |  | - |
| [Python 与 Rust 技术对比分析报告 Wiki · 总览](../../dev/tech/python-rust-comparison/00-overview.md) | 基于最新标准（Python 3.14 / Rust 1.97.1）从零创作的 Python 与 Rust 技术对比分析 Wiki，覆盖语言机制、性能、工程化、生态、应用场景、决策矩阵与迁移路径。 | 2026-08-07 | python、rust、技术选型、性能、混合架构 |
| [Python 与 Rust 技术对比 · 语言与运行时基础](../../dev/tech/python-rust-comparison/01-language-runtime.md) | 从最新标准对比 Python 与 Rust 在语法、类型、内存、并发与运行时上的机制差异。 | 2026-08-07 | python、rust、类型系统、内存、并发、异步 |
| [Python 与 Rust 技术对比 · 性能与工程化](../../dev/tech/python-rust-comparison/02-performance-engineering.md) | 对比 Python 与 Rust 在运行时性能、资源占用与工程化工具链上的差异。 | 2026-08-07 | python、rust、性能、工具链、工程化 |
| [Python 与 Rust 技术对比 · 生态、应用场景与代码示例](../../dev/tech/python-rust-comparison/03-ecosystem-scenarios.md) | 对比 Python 与 Rust 的生态成熟度、典型应用场景，并提供对照代码示例。 | 2026-08-07 | python、rust、生态、应用场景、代码示例 |
| [Python 与 Rust 技术对比 · 决策矩阵与迁移路径](../../dev/tech/python-rust-comparison/04-decision-migration.md) | 提供 Python 与 Rust 选型决策矩阵、场景化建议、迁移路径与结论。 | 2026-08-07 | python、rust、决策矩阵、选型建议、迁移、混合架构 |
| [Python 迁移到 Rust 简易检查清单](../../dev/tech/python-rust-comparison/05-migration-checklist.md) | 基于《Python 与 Rust 技术对比》报告萃取的迁移到 Rust 的简易检查清单，覆盖决策、热点识别、PoC、逐模块迁移、测试、培训与灰度回退。 | 2026-08-07 | python、rust、迁移、检查清单、混合架构 |
| [01-product-and-positioning](../../dev/tech/quantum-secret-messaging/concepts/01-product-and-positioning.md) |  |  | - |
| [02-evolution-timeline](../../dev/tech/quantum-secret-messaging/concepts/02-evolution-timeline.md) |  |  | - |
| [03-qkd-pqc-architecture](../../dev/tech/quantum-secret-messaging/concepts/03-qkd-pqc-architecture.md) |  |  | - |
| [04-quantum-infrastructure](../../dev/tech/quantum-secret-messaging/concepts/04-quantum-infrastructure.md) |  |  | - |
| [05-security-boundaries](../../dev/tech/quantum-secret-messaging/concepts/05-security-boundaries.md) |  |  | - |
| [06-adoption-pattern](../../dev/tech/quantum-secret-messaging/concepts/06-adoption-pattern.md) |  |  | - |
| [adversarial-review](../../dev/tech/quantum-secret-messaging/references/adversarial-review.md) |  |  | - |
| [source-inventory](../../dev/tech/quantum-secret-messaging/references/source-inventory.md) |  |  | - |
| [生成日志与已知缺口](../../dev/tech/trae-agent-team-wiki/log.md) | 记录本包从 62 条事实到 8 篇概念页的编排链路、计数自证、七项已知缺口，2026-12-15 官方视频号 S15 的幂等增量，以及「官方补齐 Flow 文档」这一重跑触发条件。 | 2026-12-14 | trae、agent-team、日志、已知缺口、okf |
| [00 · 一分钟画像：入口、执行者、编排三层](../../dev/tech/trae-agent-team-wiki/concepts/00-overview.md) | 把官方公告与第三方实测拼成一张结构图：团队助理是唯一入口，职能子 Agent 是执行者，Agent Flow 是可编排的流程层。三种称呼指同一入口；官方更新日志、文档索引与本机构建三处均未收录该功能，因此本包全部操作步骤都是公告转述而非实测。 | 2026-12-14 | trae、agent-team、总览、术语辨析、okf |
| [01 · 上手顺序：升级、进入口、说清验收，再谈细节](../../dev/tech/trae-agent-team-wiki/concepts/01-getting-started.md) | 把「怎么进去」写成可按状态判断的四步：升级客户端 → 在 Agent 模式内找 Agent Team 切换项 → 说清项目背景与验收标准 → 再细化角色配置。明确标注入口位置与控件命名存在材料间不一致，找不到入口等同于未被放量覆盖。 | 2026-12-14 | trae、agent-team、上手、放量、okf |
| [02 · 三层构成：入口、执行者、编排各管什么](../../dev/tech/trae-agent-team-wiki/concepts/02-team-anatomy.md) | 团队助理负责收敛交互，职能子 Agent 负责分工执行，Agent Flow 负责顺序与卡点。后两层的机制可与官方 Subagent 文档对上：独立上下文、按 description 自动委派、frontmatter 可配工具白名单；Flow 层则只有公告表述，无官方专页。 | 2026-12-14 | trae、agent-team、架构、subagent、okf |
| [03 · 组队与角色配置：两条路径、三件套、一个反模式](../../dev/tech/trae-agent-team-wiki/concepts/03-teaming-and-roles.md) | 两条组队路径：个人组队一人定制角色，团队共建由职能成员带教并共享 Flow。角色配置的官方三件套是职责、工具、工作标准；第三方补充的「按岗位分发 Skill」属单源经验。反模式是把同一份工作标准在各角色里各写一遍。 | 2026-12-14 | trae、agent-team、组队、角色配置、okf |
| [04 · Agent Flow：把步骤、卡点与复用变成配置](../../dev/tech/trae-agent-team-wiki/concepts/04-agent-flow.md) | Flow 的官方表述只有三条：串步骤、配触发规则和确认节点、云端持续运行。可复用的示例环节来自官方文章（开发→测试→上线确认；反馈接入→故障排查→问题修复→回归验证→复盘）。触发语法、确认节点类型、并发与计费均无官方口径，属未核验。 | 2026-12-14 | trae、agent-team、agent-flow、工作流、okf |
| [05 · 交互与外部入口：卡片确认、并行、飞书与 Mentor](../../dev/tech/trae-agent-team-wiki/concepts/05-interaction-and-entry.md) | 入口收敛后的交互形态：卡片化结论替代推理过程、决策靠点卡片、同一 Session 可并行、完成后可自动推送代码、飞书连接器把助理拉进群、数字工牌可指定真人 Mentor。除卡片化与飞书等第三方细节外，方向均有官方表述支撑。 | 2026-12-14 | trae、agent-team、交互、飞书、okf |
| [06 · 边界：哪些说法不能信、哪些事必须自己确认](../../dev/tech/trae-agent-team-wiki/concepts/06-boundaries.md) | 本包能支撑「是什么、谁组成、怎么组队、有哪些已知说法」，不足以支撑「某条 Flow 怎么配、跑一次多久、消耗多少额度」。计费、企业版权限、Flow 配置语法三项必须自己向产品确认；不可逆动作要留人工卡点。 | 2026-12-14 | trae、agent-team、边界、未核验、okf |
| [07 · 模式与反模式：三层编队、角色三件套、卡点分层](../../dev/tech/trae-agent-team-wiki/concepts/07-patterns.md) | 模式「三层编队 + 角色三件套 + 卡点分层 + 流程即资产」可在任何多 Agent 系统复用；5 条反模式分别是口径复制、全员共享上下文、流程无退出条件、全部自动通过、把公告当规格。附编队设计练习，替代不可复现的照做教程。 | 2026-12-14 | trae、agent-team、模式、反模式、okf |
| [对抗审查记录：四视角攻击与裁决](../../dev/tech/trae-agent-team-wiki/references/adversarial-review.md) | 对 5 条洞察与 8 个概念文档做四视角攻击（魔鬼代言人/新人/老板/未来），10 条意见中采纳 5 条实质修正、3 条降级为待验证、2 条驳回并记录理由。 | 2026-12-14 | trae、agent-team、adversarial-review、okf |
| [编号事实清单：F-001～F-062](../../dev/tech/trae-agent-team-wiki/references/facts.md) | TRAE Agent Team 的 62 条编号事实：发布与放量、三层构成、两种组队方式、角色配置项、Agent Flow、交互与外部入口、官方文档覆盖状态，以及 2026-12-15 增补的官方视频号渠道事实；每条只记录信源写了什么。 | 2026-12-14 | trae、agent-team、facts、okf |
| [知识地图：事实层 / 机制层 / 迁移层](../../dev/tech/trae-agent-team-wiki/references/knowledge-map.md) | 把 62 条事实抬成 5 条四元组洞察，并显式区分「官方材料直接给出」与「本束推断」；机制层全部标注为假设，迁移层给出可逆做法；示例目录因可复现性门未通过而不建立。 | 2026-12-14 | trae、agent-team、knowledge-map、insight、okf |
| [信源登记：TRAE Agent Team（S01～S15）](../../dev/tech/trae-agent-team-wiki/references/source-manifest.md) | 本束全部事实的信源台账：官方公众号/微博/视频号/论坛公告、TRAE 官方文档六个相关页面、官方更新日志与文档索引、第三方深度实测、本机客户端取证；逐项标注级别与访问时点。 | 2026-12-14 | trae、agent-team、source-manifest、okf |
| [P0 核验报告：公众号 10 项声明 + 第三方实测 7 项声明 + 5 类计数断言](../../dev/tech/trae-agent-team-wiki/references/verification.md) | 把公众号文章的 10 项可核验声明、量子位实测的 7 项过程声明逐条对照官方发布物与官方文档，给出通过/有条件通过/单源/不可核验四档结论；另对 5 类计数断言做机械复核，并记录 2026-12-15 增补的官方视频号（S15）交叉核对结论。 | 2026-12-14 | trae、agent-team、verification、fact-check、okf |
| [TVM FFI 教程总览](../../dev/tech/tvm-ffi-wiki/00-overview.md) | Apache TVM FFI 中文wiki教程总览 | 2026-07-28 | tvm-ffi、ffi、c++、python、ml-system |
| [项目结构说明](../../dev/tech/tvm-ffi-wiki/01-project-structure.md) |  | 2026-07-28 | tvm-ffi、project-structure |
| [Any/AnyView 类型系统](../../dev/tech/tvm-ffi-wiki/02-any-type.md) |  | 2026-07-28 | tvm-ffi、type-system、any、type-erasure |
| [Object 对象系统](../../dev/tech/tvm-ffi-wiki/03-object-system.md) |  | 2026-07-28 | tvm-ffi、object、reference-counting、inheritance |
| [Function 函数与全局注册表](../../dev/tech/tvm-ffi-wiki/04-function-registry.md) |  | 2026-07-28 | tvm-ffi、function、packed-func、registry |
| [Container 容器类型](../../dev/tech/tvm-ffi-wiki/05-containers.md) |  | 2026-07-28 | tvm-ffi、container、array、map、tensor |
| [Reflection 反射系统](../../dev/tech/tvm-ffi-wiki/06-reflection.md) |  | 2026-07-28 | tvm-ffi、reflection、dataclass、stubgen |
| [Module 模块系统](../../dev/tech/tvm-ffi-wiki/07-module-system.md) |  | 2026-07-28 | tvm-ffi、module、dynamic-loading、dll |
| [C++ 开发指南](../../dev/tech/tvm-ffi-wiki/08-cpp-guide.md) |  | 2026-07-28 | tvm-ffi、cpp、guide、cmake、build |
| [Python 开发指南](../../dev/tech/tvm-ffi-wiki/09-python-guide.md) |  | 2026-07-28 | tvm-ffi、python、guide、cython |
| [构建与打包](../../dev/tech/tvm-ffi-wiki/10-build-packaging.md) |  | 2026-07-28 | tvm-ffi、build、cmake、packaging、wheel |
| [实战案例](../../dev/tech/tvm-ffi-wiki/11-examples.md) |  | 2026-07-28 | tvm-ffi、examples、tutorial、kernel |
| [常见问题解答 (FAQ)](../../dev/tech/tvm-ffi-wiki/12-faq.md) |  | 2026-07-28 | tvm-ffi、faq、troubleshooting |
| [核心源码解析（进阶）](../../dev/tech/tvm-ffi-wiki/13-source-analysis.md) |  | 2026-07-28 | tvm-ffi、source-code、internals、advanced |
| [log](../../dev/tech/wsl-drvfs-mount-wiki/log.md) |  |  | - |
| [WSL DrvFs 手动挂载能力概览与时代定位](../../dev/tech/wsl-drvfs-mount-wiki/concepts/00-overview.md) |  |  | wsl、drvfs、mount、overview、filesystem |
| [DrvFs 手动挂载驱动器（U盘、移动盘、光驱）](../../dev/tech/wsl-drvfs-mount-wiki/concepts/01-drvfs-manual-mount.md) |  |  | wsl、drvfs、mount、removable-drive、usb |
| [挂载 UNC 网络位置与凭据边界](../../dev/tech/wsl-drvfs-mount-wiki/concepts/02-network-mount.md) |  |  | wsl、drvfs、unc、smb、network、credentials、interop |
| [挂载无盘符卷：空 NTFS 文件夹挂载点](../../dev/tech/wsl-drvfs-mount-wiki/concepts/03-ntfs-folder-volumes.md) |  |  | wsl、drvfs、ntfs、mount-point、volume、bind-mount |
| [不同底层文件系统的 DrvFs 语义差异](../../dev/tech/wsl-drvfs-mount-wiki/concepts/04-filesystem-semantics.md) |  |  | wsl、drvfs、fat、network-filesystem、permissions、case-sensitivity、symlink |
| [版本边界与现代 WSL 演进](../../dev/tech/wsl-drvfs-mount-wiki/concepts/05-version-and-modern-wsl.md) |  |  | wsl、drvfs、wsl2、wslconf、automount、wsl-mount、versioning |
| [WSL DrvFs 挂载教程信源登记](../../dev/tech/wsl-drvfs-mount-wiki/references/00-sources.md) |  |  | wsl、drvfs、mount、sources、reference |
| [R 阶段事实清单（F-001～F-036）](../../dev/tech/wsl-drvfs-mount-wiki/references/01-fact-ledger.md) |  |  | wsl、drvfs、mount、fact-ledger、retrospective |
| [V 阶段对抗审查记录（4 视角）](../../dev/tech/wsl-drvfs-mount-wiki/references/02-adversarial-review.md) |  |  | wsl、drvfs、adversarial-review、verification |
| [教程总览：用 xuan-compose 编排手帐贴纸风格照片生成](../../dev/tech/xuan-compose-sticker-wiki/00-overview.md) | 以『一张照片→手帐记忆卡+透明底贴纸双产物』为实战案例，系统讲解 xuan-compose（podman-compose 翻译重构的 Compose 规范编排引擎）的安装、compose 文件、卷与 secret、服务生命周期、一次性任务与库 API。 | 2026-10-09 | xuan-compose、podman、compose、容器编排、seedream、手帐贴纸 |
| [流水线设计与 xuan-compose 七层架构](../../dev/tech/xuan-compose-sticker-wiki/01-pipeline-architecture.md) | 先按『长驻/一次性』『确定性/模型判断』两个轴切分创意流水线，再把每个环节映射到 xuan-compose 的服务与一次性任务；最后对照引擎七层架构理解编排是如何被翻译为 podman 调用的。 | 2026-10-09 | xuan-compose、podman、compose、架构、服务拓扑 |
| [安装、工程骨架与 compose 文件发现规则](../../dev/tech/xuan-compose-sticker-wiki/02-install-discovery.md) | 安装 xuan-compose 与 Podman，搭好 sticker-studio 工程骨架；讲透 compose 文件的 14 个默认名、向上 10 层递归发现、-f/COMPOSE_FILE 指定方式，以及项目名与 .env 的解析优先级。 | 2026-10-09 | xuan-compose、安装、compose、文件发现、项目名 |
| [compose.yaml 逐段精讲：服务、插值与 config 校验](../../dev/tech/xuan-compose-sticker-wiki/03-compose-walkthrough.md) | 逐段讲解 sticker-studio 的 compose.yaml：build/image/command、environment 与 bash 风格变量插值（:-/-/:?/?/:+/+ 与 $$ 转义）、profiles、顶层 volumes/secrets 声明，以及用 config 命令在起容器前验证合并结果。 | 2026-10-09 | xuan-compose、compose、yaml、插值、build、config |
| [卷、密钥与网络：照片进出、API Key 托管与服务互通](../../dev/tech/xuan-compose-sticker-wiki/04-volumes-secrets.md) | 讲透短挂载语法与 bind/命名卷/tmpfs 的判定规则、宿主目录自动创建与未声明卷报错；文件 secret 与环境 secret 两种 API Key 托管方式；默认网络自动创建、命名规则与 network_mode 边界。 | 2026-10-09 | xuan-compose、volumes、secrets、networks、安全 |
| [服务生命周期、依赖条件与 run --rm 一次性任务](../../dev/tech/xuan-compose-sticker-wiki/05-lifecycle-tasks.md) | 讲透 depends_on 三种条件到 podman wait 的映射、healthcheck、up 的镜像准备与配置哈希重建对账、down 的逆序清理，以及用 run --rm 把色幕去底实现为退出码可判定的一次性任务。 | 2026-10-09 | xuan-compose、depends_on、healthcheck、up、down、run、一次性任务 |
| [生图服务实战：把 Seedream 5.0 Pro 装进容器](../../dev/tech/xuan-compose-sticker-wiki/06-generator-worker.md) | 构建 generator 镜像：用环境变量外置端点/模型/密钥，用经官方文档核实的 images/generations 请求完成记忆卡与色幕贴纸稿两次 I2I 生成；提示词按 seedream-50 方法论与 travel-memory-card-duo 规范落地为模板文件；同一镜像兼顾长驻 API 与一次性 CLI。 | 2026-10-09 | xuan-compose、seedream、dockerfile、fastapi、i2i、提示词 |
| [色幕去底：把一次性任务做成退出码可判定的容器](../../dev/tech/xuan-compose-sticker-wiki/07-chroma-key-task.md) | 用 Pillow/numpy 实现均匀色幕抠除（边框取色、RMS 色差双阈值、软蒙版、溢色抑制 despill、边缘腐蚀），打包成无守护进程的 keychroma 镜像，通过 xuan-compose run --rm 触发并以退出码与四角 alpha 校验透明底 PNG 的正确性。 | 2026-10-09 | xuan-compose、一次性任务、chroma-key、pillow、rgba、贴纸 |
| [库 API 与无 Podman 预演：把编排错误挡在起容器之前](../../dev/tech/xuan-compose-sticker-wiki/08-library-api.md) | xuan-compose 不只是 CLI：import 零副作用，ComposeEngine 是纯状态对象，parse_args 纯解析回写，_parse_compose_file 可在 Python 中完成发现/插值/合并/规范化；配合 config、--dry-run 与一段断言脚本，可在没有 Podman 的环境里把绝大多数编排错误挡下来。 | 2026-10-09 | xuan-compose、库-api、dry-run、静态校验、python314 |
| [避坑、上游怪癖与 FAQ](../../dev/tech/xuan-compose-sticker-wiki/09-pitfalls-faq.md) | 汇总 xuan-compose 刻意保留的 podman-compose 上游怪癖（退出码 -1、时间解析、./ 前缀、tag 百分号编码、ls 非标准 JSON 等）、版本门槛、Windows/WSL 取舍、GPL-2.0 许可边界，以及本案例高频报错的定位与处理。 | 2026-10-09 | xuan-compose、避坑、faq、怪癖、wsl、许可证 |
| [可复用模式、端到端演练与验收清单](../../dev/tech/xuan-compose-sticker-wiki/10-pattern-checklist.md) | 把案例抽象为可迁移模式『声明式创意流水线：服务-任务分离编排』，给出适用边界、核心步骤、反模式、端到端命令演练与验收清单，并迁移到 ETL/文档批处理/ML 推理后处理等领域。 | 2026-10-09 | xuan-compose、模式、反模式、验收清单、迁移、知识沉淀 |

---

*索引自动生成于 2026-12-15 14:06:58*
