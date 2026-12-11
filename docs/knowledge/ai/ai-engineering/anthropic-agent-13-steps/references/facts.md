---
id: "anthropic-agent-13-steps-facts"
type: Reference
title: "Anthropic 13 步 Agent 落地法 事实清单（Facts）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/anthropic-agent-13-steps/references/facts.toml"
status: draft
stale_after: "2027-06-11"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: anthropic-official
    - id: official-search-cache
    - id: zh-full-translation
    - id: explainx-analysis
    - id: ai53ai-translation
---

# Anthropic 13 步 Agent 落地法 事实清单（Facts）

> 采集协议：wechat-public-okf 的 R 阶段。连续 F 编号；区分 `page_fact`（可核验页面事实）与 `author_claim`（作者/发布者观点）。执行者解读不入本表，见 [knowledge-map.md](knowledge-map.md)。
> 编号区间：F-001~F-108（L3 文章断言 36 条 + L1 官方核验补充 64 条 + 转述链与图表 8 条）。

## 一、L3 公众号文章断言（F-001~F-036）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-001 | 文章标题《Anthropic的13步Agent落地法：三个反直觉的工程智慧》，公众号「数梦空间」，2026-12-09 07:08（北京）发布 | page_fact | wechat-article | 标题与文首元信息 | verified |
| F-002 | 文章导读称「12 月 7 日，Anthropic 前线部署工程（FDE）团队公开了源自企业客户实战的 Agent 工程方法论：五大阶段、13 个步骤」 | page_fact | wechat-article | 导读 | verified（L1 发布日 2026-12-07，见 F-037） |
| F-003 | 文章自述定位：不复述流程，只提炼三个反直觉的智慧，并回答「这套方法对中国企业团队意味着什么」 | page_fact | wechat-article | 导读 | verified |
| F-004 | 文章称 FDE 团队进入企业时面对的通常是几十上百个候选 Agent 用例，做的第一件事是「从清单里划掉一批」 | author_claim | wechat-article | 《一个开场反问》 | registered |
| F-005 | 被划掉的四类：预测类交传统机器学习；优化问题交运筹求解器；确定性流程直接写代码；一次性分类摘要调一次模型 API | page_fact | wechat-article | 《一个开场反问》 | verified（对应 F-047） |
| F-006 | 文章以保险理赔审核为例：链条含材料读取、字段提取、规则校验、风险判断、结果生成；大量环节规则明确，真正需要模型理解政策、处理模糊信息的只有几个节点 | page_fact | wechat-article | 《一个开场反问》 | verified（L1 亦以 claim review 为例，见 F-048） |
| F-007 | 文章引「更扎心的失败案例」：动手开发 Agent 后，等业务规则真正梳理清楚才发现整个任务可用确定性代码完成 | page_fact | wechat-article | 《一个开场反问》 | verified（对应官方原话 F-049） |
| F-008 | 文章称 Anthropic 设置两道关卡。第一道技术关五问：是否跨步骤跨系统且需要推理（编排）／是否要理解上下文与模糊信息（判断）／有无 SOP 或政策可引导（可引导性）／输出是否结构化可检查（可验证性）／触发条件与完成标准能否清晰描述（可定义性） | page_fact | wechat-article | 《一个开场反问》 | verified（五问与 L1 逐项对应，见 F-050） |
| F-009 | 文章称第二道就绪关四项：源系统与 API 凭据就绪／SOP 和决策逻辑被记录／业务直接责任人与有固定复核时间的领域专家到位／安全合规审查路径明确 | page_fact | wechat-article | 《一个开场反问》 | **部分**：L1 为五项，缺「数据访问」（见 F-053、V-05） |
| F-010 | 文章结论句「Agent 不是默认选项，而是排除了确定性方案之后的剩余选项」，并称这一步筛掉的不是坏项目，是伪需求 | author_claim | wechat-article | 《第一个反直觉》 | registered |
| F-011 | 文章称 ARD（智能体需求文档）从调研第一天就写，空白处就是下一轮访谈的提纲 | page_fact | wechat-article | 《第二个反直觉》 | verified（见 F-057） |
| F-012 | 文章称平台建设工程集中在三件事：MCP Server（按业务流程步骤组织工具，而非机械封装每个 API 端点）、Agent Runtime（沙箱、隔离、凭据管理）、支撑基础设施（容器生命周期、会话状态、可观测性） | page_fact | wechat-article | 《第二个反直觉》 | verified（措辞差异见 V-21） |
| F-013 | 文章称第一个 Agent 建设时顺带搭平台，后续所有 Agent 复用；共享 Runtime 与 MCP 网关，比每个用例单独建设效果好 | page_fact | wechat-article | 《第二个反直觉》 | verified（见 F-064、F-065） |
| F-014 | 文章称 Anthropic 要求开发之前与未来负责审批的团队共同约定六项：准确率目标、哪些错误绝不能发生、人工审核节点、数据读写权限、异常升级机制、可衡量的业务指标 | page_fact | wechat-article | 《第二个反直觉》 | verified（六项实质对齐，归类差异见 V-08） |
| F-015 | 文章称质量目标可以依据早期实验调整，但生产验证之前必须锁定 | page_fact | wechat-article | 《第二个反直觉》 | verified（官方原话 "locked before production testing"，见 F-067） |
| F-016 | 文章解释锁定理由：否则工程团队不断提高准确率，却永远不知道 Agent 什么时候可以上线 | author_claim | wechat-article | 《第二个反直觉》 | registered |
| F-017 | 文章描述目标漂移这一行业顽疾：先开发再找验收线，验收线会随「再优化一下」不断上移，团队永远在爬山（Hillclimbing）到不了山顶 | author_claim | wechat-article | 《第二个反直觉》 | registered |
| F-018 | 文章称 Anthropic 画了对比图：验收线定在设计时团队知道爬到哪可以停；定在看到结果之后团队被反复送回爬山起点 | page_fact | wechat-article | 《第二个反直觉》 | verified（对应官方 Figure 5，见 F-089） |
| F-019 | 文章称「第二个反直觉：不是做到多好再上线，而是上线标准先于优化存在」，并判定这不是技术决策、是治理决策 | author_claim | wechat-article | 《第二个反直觉》 | registered |
| F-020 | 文章称黄金数据集六条建设原则中最刺眼的一条是：冻结原始输入——保留 Agent 在生产中实际看到的数据，不提前清洗，也不刻意挑选案例 | page_fact | wechat-article | 《第三个反直觉》 | verified（见 F-070） |
| F-021 | 文章给出的理由：生产数据里的字段缺失、格式不一致、信息冲突本身就是 Agent 要处理的业务现实；评测集洗得太干净，掩盖的正是生产环境里的问题 | author_claim | wechat-article | 《第三个反直觉》 | registered（与官方表述方向一致，见 F-077） |
| F-022 | 文章称 Hillclimbing 爬山优化四步法：运行完整评测集（每个案例尽量跑多次）→ 领域专家分析执行轨迹（输出、工具调用、推理记录）→ 借 Claude Code 聚类失败模式（找共同根因，而非最近发现的单个错误）→ 修改基础组件后重跑完整评测，验证修复且无能力退化 | page_fact | wechat-article | 《第三个反直觉》 | verified（四步逐项对齐，见 F-081） |
| F-023 | 文章称该方法自带预算意识：小子集做快速检查，完整评测留给关键改动，版本号记录每次发布对应的评测结果 | page_fact | wechat-article | 《第三个反直觉》 | verified（见 F-084） |
| F-024 | 文章称评测中甚至要修复标准答案本身，并举理赔例：审核员把某案例标为「应批准」，Agent 却拒绝，检查发现 Agent 依据的是上季度更新的政策，它的判断才是对的 | page_fact | wechat-article | 《第三个反直觉》 | verified（见 F-083） |
| F-025 | 文章称企业政策变化后，原有评测标签同样会失效 | author_claim | wechat-article | 《第三个反直觉》 | registered |
| F-026 | 文章称离线评测过关不等于上线，下一步是 Production Shadow Mode：Agent 与业务团队并行处理真实案例，但输出不被实际执行；领域专家用同一套评分细则分别评估人工流程与 Agent 结果 | page_fact | wechat-article | 《中场》 | verified（见 F-087） |
| F-027 | 文章称影子模式解决三个问题：暴露离线评测未覆盖的数据异常与集成问题；度量真实业务的执行成本、延迟与质量；为上线积累符合验收标准的证据 | page_fact | wechat-article | 《中场》 | verified（见 F-088） |
| F-028 | 文章称影子期发现的错误回灌黄金数据集，继续爬山优化 | page_fact | wechat-article | 《中场》 | verified（见 F-089 对应项） |
| F-029 | 文章称上线决策依据事先锁定的验收标准做 Go/No-Go，并拿到业务赞助人与治理方的签字 | page_fact | wechat-article | 《中场》 | verified（见 F-090） |
| F-030 | 文章点名两个上线前隐形卡点：决策权分散在多个相关方手里没有唯一负责人；运营没准备好（维护负责人未定、回滚条件不明确、业务人员未培训、治理文件未更新） | page_fact | wechat-article | 《中场》 | verified（逐项对齐，见 F-091） |
| F-031 | 文章称上线后维护两件事：持续评测（生产输出抽样质检、新错误回灌黄金数据集、每次改动跑回归评测、对质量漂移与单案例成本设告警）与业务知识同步（SOP 变了 Agent 指令同步改，Agent 沉淀的业务判断反过来补进 SOP） | page_fact | wechat-article | 《终局思维》 | verified（见 F-099、F-100） |
| F-032 | 文章称完成第一个 Agent 后企业获得七项可复用资产：用例优先级检查点、MCP Server、Agent Runtime、评估套件、验收标准框架、运行手册、一支完整走过建设流程的团队 | page_fact | wechat-article | 《终局思维》 | verified（七项与 L1 完全一致，见 F-101） |
| F-033 | 文章称 Anthropic 未给出统一工期答案，只给了一个观察：构建本身很少是耗时最长的环节，环境搭建、系统权限、领域专家的时间、业务范围界定、上线签字往往占据更多时间 | page_fact | wechat-article | 《终局思维》 | verified（见 F-102） |
| F-034 | 文章把 13 步收拢为三条底线：用例真实性、目标不变性、生产等价性，并各配一种「典型死法」 | author_claim | wechat-article | 《我的提炼》 | registered（L3 独创组织框架，L1 无此表述，见 V-19） |
| F-035 | 文章对中国团队提两点：其一，共享 Agent Runtime 与 MCP 网关的平台策略；其二，「影子模式 + 证据积累 + 分阶段降低复核比例」的上线节奏比「全量上线然后救火」务实，尤其适合强监管业务 | author_claim | wechat-article | 《我的提炼》 | registered |
| F-036 | 文章收尾句：13 步没有一个字在教你怎么写 Agent，全在教你怎么让 Agent 值得被写、被信、被留下——Agent 工程的难度不在模型，在工程 | author_claim | wechat-article | 结尾 | registered |

## 二、L1 官方核验补充（F-037~F-080）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-037 | 官方文章标题《How Anthropic's engineers turn ideas into AI agents》，2026-12-07 发布，属 Notes from the Field 系列 | page_fact | anthropic-official | 标题与系列说明 | verified（三份转述一致） |
| F-038 | 官方定位：记录 FDE 与 technical deployment leads 在真实客户部署中的最佳实践，目的是让企业用自己的技术与业务团队跑通同一套流程 | page_fact | zh-full-translation | 开篇 | verified |
| F-039 | 官方署名为 Abby Sticha 执笔，Giorgio Demarchi、Alex Paris、Garvan Doyle、Joe Sweeny、Alena Fedorenko 及 FDE 团队其余成员参与贡献 | page_fact | zh-full-translation | 致谢 | verified |
| F-040 | 官方自述方法论有五个阶段、十三个步骤 | page_fact | official-search-cache | 首段 | verified |
| F-041 | 五阶段名称：Prioritize the use case / Discover and design / Build, evaluate, and prove it in production / Go live / Sustain | page_fact | explainx-analysis | 阶段表 | verified |
| F-042 | 阶段与步骤映射：阶段 1 → 01；阶段 2 → 02~05；阶段 3 → 06~10；阶段 4 → 11；阶段 5 → 12~13 | page_fact | ai53ai-translation | 阶段-步骤表 | verified |
| F-043 | 官方核心判断：企业团队几天内就能做出可用的 Agent 原型，但推进生产慢得多，尤其在受监管行业；大部分时间花在 Agent 周边，而不是 Agent 代码本身 | page_fact | zh-full-translation | 开篇 | verified |
| F-044 | 三项周边依赖：可读写相关系统的权限、SME 核对输出的时间、风控与合规负责人签字（他们要为出错后果负责） | page_fact | zh-full-translation | 开篇 | verified |
| F-045 | 官方列举常见晚暴露问题：数据访问缺口、验收标准摇摆（a moving acceptance bar）、上线前一周才做首次安全评审 | page_fact | zh-full-translation | 开篇 | verified |
| F-046 | 每个用例过两道关卡（is it agent-shaped / is it ready to build），据两个答案落入四个桶之一，只有一桶进入下一阶段 | page_fact | zh-full-translation | 01 优先排序用例 | verified |
| F-047 | 先排除其他解法：现有 Claude 产品已覆盖则从那里入手；预测适合 ML 模型、优化适合 OR 求解器、全确定性流程适合 plain code、一次到位的分类或摘要一个 API 调用即可 | page_fact | zh-full-translation | 关卡：先排除其他解法 | verified |
| F-048 | 官方以理赔审核为例说明真实流程是多种解法混搭：确定性步骤、若干判断点，以及大量中间抓取与格式化；应逐步审视流程，确定性规则够用处直接写代码 | page_fact | zh-full-translation | 同上 | verified |
| F-049 | 官方原话：a common failure is building an agent for work that turns out to be fully deterministic once someone writes the rules down | page_fact | explainx-analysis | 技术关小节 | verified |
| F-050 | 技术形态五问（英文原名）：Orchestration——工作是否跨多步多系统且步骤间需要推理；Judgment——每个案例是否要解读语境、歧义或政策；Steerability——是否有成文 SOP/政策/模板，若没有能否几天内写出；Verifiable output——输出是否结构化可核对（报告、申报、抽取、决策备忘录）；Definability——能否各用一句话说清触发条件、输入与「完成」的样子 | page_fact | explainx-analysis | 技术关清单表 | verified |
| F-051 | 商业形态五问：Business value（成本/周期/产能/收入/降险等可度量结果）；Volume and frequency（量级频率是否高到含单案成本仍过 ROI 线）；Error tolerance（流程能否承受 Agent 的差错模式，否则需要何种复核与控制）；Compensating controls（控制是否分层，如 maker-checker、对账、证明）；Durability（一年后是否仍值得保留） | page_fact | explainx-analysis | 商业关清单表 | verified |
| F-052 | Durability 问的是：新模型能力是否可能在短期内让定制构建变得多余 | page_fact | explainx-analysis | 同上 | verified |
| F-053 | 就绪关五项：系统与环境（源系统与 API 已点名、凭证与网络路径已确认、有镜像生产的测试环境）；流程知识（现行 SOP、成文决策逻辑、老手凭直觉处理的边界案例）；数据访问（可读生产数据，最好可快照）；人员（业务 DRI、SME 每周固定评审时间、能搭连接器的工程师、高管赞助人、准备改变工作方式的团队）；安全与合规（评审路径已识别且与构建并行） | page_fact | zh-full-translation | 关卡：用例可以开工了吗 | verified |
| F-054 | 官方称工期风险大多在这张就绪清单上，建议第一天就发起访问申请、环境开通与安全架构评审，因为它们常依赖其他团队、往往比构建本身更久 | page_fact | zh-full-translation | 同上 | verified |
| F-055 | 适合智能体但未就绪的用例进入 Delay 桶并附简短待办；两道关卡都通过的用例获得专职团队进入阶段 2 | page_fact | zh-full-translation | 同上 | verified |
| F-056 | 官方建议发现以一系列与业务 SME、工程师的深度访谈推进，端到端观察工作流并记录每一步及所用系统与工具；获授权时可录音供 Claude 分析 | page_fact | zh-full-translation | 02 发现用例 | verified |
| F-057 | ARD 建议发现第一天就起草，草稿里的缺口就是每次深度访谈的议程；草稿也能早期提示范围过窄难扩展或过宽不可行 | page_fact | zh-full-translation | 02 发现用例 | verified |
| F-058 | ARD 七类内容：业务问题与影响、现状工作流、拟议智能体范围、护栏与人工复核、评测与成功标准、安全与治理、角色风险与时间线 | page_fact | zh-full-translation | 02 发现用例 | verified |
| F-059 | 官方建议先重想流程再设计架构：有智能体参与时端到端工作流应长什么样；哪些步骤消失、哪些新增、何处人工审、处理不了的案例怎么办；目标态要与现状同粒度对照以便 SME 确认无遗漏 | page_fact | zh-full-translation | 03 设计智能体架构 | verified |
| F-060 | 拆分子智能体与工具的理由应来自任务结构与可验证性；单智能体加少量工具已足够时，过多自主组件会增加调试与治理成本 | page_fact | zh-full-translation | 03 设计智能体架构 | verified |
| F-061 | 平台三组件：MCP 服务器（把智能体接到公司系统）、智能体运行时（隔离、凭证处理、网络访问的沙箱）、支撑设施（容器生命周期、会话状态存储、可观测性） | page_fact | zh-full-translation | 04 设计智能体平台 | verified |
| F-062 | MCP 服务器设计：按源系统分组（通常一系统一服务器），围绕智能体任务设计工具，而不是镜像每个 API 端点 | page_fact | zh-full-translation | 04 设计智能体平台 | verified |
| F-063 | 集中式平台（共享运行时与 MCP 网关）能显著缩短团队在这一步的时间；官方经验是每家企业或每个业务单元一套平台合适，每个用例单独一套不合适 | page_fact | zh-full-translation | 04 设计智能体平台 | verified |
| F-064 | 运行时归属三选项：Anthropic 托管（Claude Managed Agents，发布时公测）、第三方托管、自有基础设施（Self-hosted Claude Managed Agents）；选择依据通常是数据能否出境、平台团队已在运营什么、交接后谁维护 | page_fact | zh-full-translation | 04 设计智能体平台 | verified |
| F-065 | 首次构建时平台与用例一并设计，因为平台组件「很难凭空想对」；之后新智能体应在同一平台上扩展而非每次重设计 | page_fact | zh-full-translation | 04 设计智能体平台 | verified |
| F-066 | 验收标准六类因素：准确率目标（含抽样覆盖与回归测试做法）；关键错误（与风控合规敲定的短清单，按风险分层设不同目标）；人在回路检查点（高风险或不可逆操作）；权限（可读哪些系统与数据、可写哪些、哪些仅人工）；交互（如何触发、用户在哪看到输出、如何升级或覆盖）；业务指标（领先与滞后指标及各自基线） | page_fact | zh-full-translation | 05 设计验收标准 | verified |
| F-067 | 官方建议开工前与将签批的团队书面敲定标准；具体质量目标可先作起点，用真实数据跑过实验后调整，但生产测试前须锁定；标准一直动是上线延期的常见原因 | page_fact | zh-full-translation | 05 设计验收标准 | verified |
| F-068 | 官方原话：a bar that keeps moving is a common reason a go-live is delayed | page_fact | explainx-analysis | Phase 2 小节 | verified |
| F-069 | 约定的门槛是上线关口，不是上限：上线后团队仍可继续改进智能体 | page_fact | zh-full-translation | 05 设计验收标准 | verified |
| F-070 | 黄金数据集定义：一组真实案例，含智能体看到的输入与产出应有的输出；最佳起点是智能体所读各生产系统在一段时期内全部案例的快照，而不是 SME 手工挑历史案导出 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-071 | 用 mock MCP 服务器提供数据，mock 与生产形态一致；评测数据与 mock 忠实于生产形状时，提升到生产并上线时的意外会少得多 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-072 | 用生产数据的两个好处：省掉先在历史离线数据上 hillclimb 再在接 live 数据后重做的中间步；把生产环境搭建前置到构建之前而非之后 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-073 | 建议做简单评审 UI，让 SME 不写代码即可评审；背后是一套评测 harness：一条命令跑完全部用例、打分并报告分数，每轮反馈可与上一轮对比 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-074 | 智能体可把 SME 反馈变成对提示或 skill 的修改建议供工程师审；每次纠正可变成新评测用例 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-075 | 早期拿不到在线数据可从历史案起步、由 SME 标注判断理由，但历史记录偏向常见路径且很少含推理，通常会在影子模式里多出更多工作 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-076 | 合成数据建议除最早原型外不要依赖（很难用它做出高质量评测）；更好选择是脱敏遮罩的历史数据，保留智能体将面对的结构与杂乱 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-077 | 黄金集六条不变规则：输入按智能体所见冻结（不预清洗、不挑樱桃，生产数据乱、评测数据也应乱）；匹配生产比例（常见路径/边界案/已知难例 mix 与今天所见一致）；保留理由而非只有标签；版本化并锁定集合（对冻结版本 hillclimb，新案进下一版）；保留留出集（不参与 hillclimb，每次发布前对照，防「拟合」评测集而非任务）；约定敏感数据处理 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-078 | 若小集合里偶有案判错需删改，比较两次运行前要把这类改动记入说明，确保分数变化反映智能体表现而非评测集变动 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-079 | 评分机制：答案可匹配时用代码检查；判断类用模型按 SME 起草的 rubric 打分并安排 SME 抽样复核；按错误代价加权，多数受监管工作流里漏检远比误报严重 | page_fact | zh-full-translation | 07 创建评测 | verified |
| F-080 | Hillclimb 定义：对照基准迭代打磨智能体指令以提升任务表现，直到满足验收标准；典型一轮四步：跑全集（每案最好多试几次）→ 读轨迹（输出与完整 transcript，标好坏步骤）→ 聚类失败（找根因与失败模式簇，先修最常见模式而非最近一例）→ 修补基元（改系统提示、tools 或 skills，再跑全集确认改善且无回归） | page_fact | zh-full-translation | 08 在评测上 hillclimb | verified |

## 三、L1 官方核验补充续（F-081~F-090，含转述链与图表）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-081 | 官方强调先聚类再补丁，才能让智能体对齐端到端工作流，而不是单案 | page_fact | zh-full-translation | 08 在评测上 hillclimb | verified |
| F-082 | 官方理赔例：理赔员标「批准」，智能体却因上季度政策更新正确地拒了；团队常同时修标注与智能体 | page_fact | zh-full-translation | 08 在评测上 hillclimb | verified |
| F-083 | 官方建议发版本化 release 并记录哪版产出哪组结果；开始前设 hillclimb 预算与停止规则，循环外可用小子集快检、值得确认的改动再跑全集 | page_fact | zh-full-translation | 08 在评测上 hillclimb | verified |
| F-084 | 步骤 09 生产环境六项部署动作：把 MCP 服务器与容器运行时部署到生产；用生产凭证把各工具指回权威生产系统；与上下游（案例管理、工单、文档库）集成；实现触发工作流（定时/上游事件/用户请求）；部署智能体 UI 供用户与评审者查看与操作；落实验收标准里约定的智能体身份、访问控制与权限 | page_fact | zh-full-translation | 09 搭建生产环境 | verified |
| F-085 | 环境就绪后跑生产冒烟测试，确认智能体可达每个工具并能完成一单 | page_fact | zh-full-translation | 09 搭建生产环境 | verified |
| F-086 | 影子模式定义：在 live 案例上与现行流程并行跑智能体，不按其输出行动；SME 用同一 rubric 给智能体与现行流程打分 | page_fact | zh-full-translation | 10 跑生产影子模式 | verified |
| F-087 | 影子的三项收益：上线前建立信心、测成本与延迟、暴露测试环境从不出现的集成问题；发现的错误纳入黄金集继续 hillclimb | page_fact | zh-full-translation | 10 跑生产影子模式 | verified |
| F-088 | 官方建议尽早进入生产影子模式，可在影子期继续 hillclimb，从而减少或取消在快照上 hillclimb 的需要 | page_fact | zh-full-translation | 10 跑生产影子模式 | verified |
| F-089 | 步骤 11：此时 go-live 决策「should be close to mechanical」——标准已在阶段 2 认同、证据已在阶段 3 收集；团队记录 go/no-go 与证据并取得业务赞助人与治理方最终签批 | page_fact | zh-full-translation | 11 完成上线签批 | verified |
| F-090 | 官方点名两种仍常见的失败模式：没有单一决策 Owner（多方各握一部分决定权，go/no-go 僵持）；运营未就绪（没有指定 Owner、回滚触发条件或训练有素的团队，受监管场景治理文档可能还未反映新流程） | page_fact | zh-full-translation | 11 完成上线签批 | verified |

## 四、补充：运营、资产与图表（F-091~F-100）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-091 | 步骤 12 rollout 三选：一次全开、先做某类案例、限时试点；分阶段 rollout 从影子模式表现最好的案例类型起步再扩大范围 | page_fact | zh-full-translation | 12 规划 rollout | verified |
| F-092 | 人工复核按同节奏下调：与业务、风控约定「达到何种证据后可改为抽查更小样本」，而非因为上线一段时间就取消审查 | page_fact | zh-full-translation | 12 规划 rollout | verified |
| F-093 | 上线前须规划切换（含在途案例），并定义足够具体、值班人能直接执行且无需开会即可动的回滚触发条件 | page_fact | zh-full-translation | 12 规划 rollout | verified |
| F-094 | 培训要点：智能体能做什么、不能做什么、如何升级、如何覆盖；并明确告知用户「覆盖是预期行为，不代表出了事故」；单靠培训不够，还需变革管理 | page_fact | zh-full-translation | 12 规划 rollout | verified |
| F-095 | 步骤 13 指定 Owner（通常用例技术负责人 + SME 负责人），维护 runbook、评测套件、提示与回滚流程，使非原构建团队也能运行与修改智能体 | page_fact | zh-full-translation | 13 维护智能体 | verified |
| F-096 | 变更（提示、工具、模型）走公司现有发布流程：评审、对评测套件测试、分阶段 rollout；官方称有了评测套件，模型升级是 a routine change rather than a project | page_fact | zh-full-translation | 13 维护智能体 | verified |
| F-097 | Owner 上线后两件要事之一「度量智能体」：live 输出抽样 QA、每次变更含模型升级跑回归评测、对漂移与单案成本设告警、评审者发现的错误案例加入黄金集 | page_fact | zh-full-translation | 13 维护智能体 | verified |
| F-098 | 之二是「让智能体与 SOP 同步」：流程一变同步更新指令避免新旧指引并行；反向亦然，SME 在构建中的每个决策应回写 SOP | page_fact | zh-full-translation | 13 维护智能体 | verified |
| F-099 | 官方收尾列举七项其余产出：用例优先排序关卡、MCP 服务器、智能体运行时、评测套件、验收标准框架、Runbook、走过一轮且更深理解方法论的团队 | page_fact | zh-full-translation | 可重复的流程与智能体本身同样珍贵 | verified |
| F-100 | 官方称构建本身很少是工期最长的一根杆；环境搭建、系统访问、专家可用性、范围定义与签批才是 | page_fact | zh-full-translation | 同上 | verified |

## 五、转述链与图表（F-101~F-108）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-101 | 官方共 6 张图：Figure 1 构建闭环、Figure 2 两道关卡与四条出路、Figure 3 确定性工作流对比高判断智能体、Figure 4 技术与商业条件网格、Figure 5 事后调标准 vs 事前约定、Figure 6 hillclimb 版本化发布 | page_fact | ai53ai-translation | 图注编号 | verified |
| F-102 | 官方明示 Figure 6 中的性能数值仅用于说明迭代过程，不是客户实测分数或统一验收目标 | page_fact | zh-full-translation | 图 6 图注 | verified |
| F-103 | L2 编译层 DataFunTalk 稿件为 L3 文末自述来源，未给出可直达 URL，本包未找到可核验入口 | page_fact | wechat-article | 资料来源 | not-collected |
| F-104 | 中文全译站在文末标注「转译自 Anthropic 原文，非站内原创」并给出官方链接，同时声明版权归 Anthropic、不替代原文授权 | page_fact | zh-full-translation | 来源 | verified |
| F-105 | 英文分析站独立指出：官方没有给基准数字、没有客户名字、没有上线时间数字，claim 基于 Anthropic 自身客户经验且未被独立测量，属售卖相关产品厂商的文档 | author_claim | explainx-analysis | What the guide does not say | registered |
| F-106 | 官方延伸阅读列出 Building effective agents、Writing effective tools for agents、Demystifying evals for AI agents、Securely deploying AI agents、Define success criteria and build evaluations 等自家文档 | page_fact | zh-full-translation | 延伸阅读 | verified |
| F-107 | L3 文章全文未给出 13 个步骤的名称清单或编号，只按「三个反直觉」重组内容 | page_fact | wechat-article | 全文 | verified |
| F-108 | L3 文章未提及四桶分流、商业侧五问、黄金集六条中的另外五条、平台部署三选项、步骤 12 的 rollout 细节 | page_fact | wechat-article | 全文 | verified |

## 计数核对

| 组 | 区间 | 条数 |
|---|---|---|
| L3 文章断言 | F-001~F-036 | 36 |
| L1 官方核验补充 | F-037~F-100 | 64 |
| 转述链与图表 | F-101~F-108 | 8 |
| 合计 | F-001~F-108 | 108 |

> 类型分布：`page_fact` 79 条、`author_claim` 29 条。`author_claim` 中 12 条为 L3 作者的解读与提炼（F-004、F-010、F-016、F-017、F-019、F-021、F-025、F-034、F-035、F-036 等），不得在正文以 Anthropic 观点名义出现。
