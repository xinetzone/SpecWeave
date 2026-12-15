# 📚 知识库

本目录汇集 SpecWeave 项目沉淀的**外部知识学习成果与技术研究**，包括对主流 AI Agent 平台/工具的系统学习 Wiki、AI 工程化深度分析、算法艺术探索，以及深度学习原子化设计研究。

与 [复盘与模式库](../retrospective/index.md)（项目自身经验沉淀）和 [技术文档](../tech/index.md)（本项目使用说明）形成互补。

## 🗂 目录分组

知识库按**内容主题域**分为七组，另有体裁组与归并后的板块。同一层级只有一种划分轴：主题组按内容领域，`practice/` 按体裁，`_meta/` 是生成物，`general/`、`humanities/design-insights/` 是原顶层板块归并后的入口。

| 分组 | 定位 | 入口 |
|------|------|------|
| `ai/` | AI 工程与 Agent 生态（怎么造） | [ai](ai/index.md) |
| `business/` | 商业与变现（卖给谁、怎么收钱） | [business](business/index.md) |
| `dev/` | 技术工具与运维（怎么装、怎么修） | [dev](dev/index.md) |
| `humanities/` | 人文与心智（判断力） | [humanities](humanities/index.md) |
| `media/` | 内容生产管线（怎么产出媒体） | [media](media/index.md) |
| `practice/` | 实践沉淀：最佳实践／决策／模板／故障（按体裁而非主题） | [practice](practice/index.md) |
| `systems/` | 体系与协议（系统之间怎么约定） | [systems](systems/index.md) |
| `general/` | 原顶层通用知识板块（参考资料与思维框架） | [general](general/index.md) |
| `_meta/` | 生成物与脚本：分类分片、标签分片、索引脚本（脚本覆写，勿放内容） | [_meta](_meta/index.md) |

> `practice/` 按体裁划分：一条最佳实践可能属于任何技术域，放进主题目录会造成重复归属。因此查找某主题的全部内容时，需同时检索主题组与 `practice/`。

## 📂 内容分类

```{toctree}
:maxdepth: 2
:caption: 知识库
:hidden:

ai/index
business/index
dev/index
humanities/index
media/index
practice/index
systems/index
general/index
_meta/index
log
```

| 分类 | 说明 | 入门推荐 |
|------|------|---------|
| **[Agent 平台与工具知识包（bundles）](../../projects/awesome-okf-xs/doc/bundles/jishu/ai/frameworks/ai-agent/index.md)** | 主流 AI Agent 开发平台与工具的系统学习知识包（DeepSeek Harness、The Agency、Open Code Review 等 10+ 个包） | [DeepSeek Harness 完全指南](../../projects/awesome-okf-xs/doc/bundles/jishu/ai/frameworks/ai-agent/deepseek-harness/index.md) |
| **[OKF（开放知识格式）主题导航](../../projects/awesome-okf-xs/doc/bundles/meta/okf-ecosystem/index.md)** | OKF 格式规范 + OKF 工具链的统一主题索引（横跨协议接口与工具平台） | [OKF 主题导航](../../projects/awesome-okf-xs/doc/bundles/meta/okf-ecosystem/index.md) |
| **[Python 3.14 标准库知识包](../../projects/awesome-okf-xs/doc/bundles/jishu/python/stdlib/index.md)** | Python 3.14 标准库系统学习（contextlib / contextvars / sys.monitoring / annotationlib / dataclasses / traceback） | [概述](../../projects/awesome-okf-xs/doc/bundles/jishu/python/stdlib/index.md) |
| **[Python 3.15t no-GIL 最小容器与 Agent 管理](dev/tech/free-threading-container-wiki/index.md)** | 基于现有 free-threading 知识包的容器专题：官方镜像缺口、PBS 3.15.3 预编译运行时、Debian/distroless 两档镜像、非 root 只读沙箱、Docker/Podman 宿主机侧管理 CLI 与实测边界；35 条编号事实 + 12 条本机证据，附 24 项未验证场景测试计划 | [构建镜像](dev/tech/free-threading-container-wiki/concepts/02-minimal-image-build.md) · [Agent 管理](dev/tech/free-threading-container-wiki/concepts/03-agent-container-management.md) · [实测记录](dev/tech/free-threading-container-wiki/references/local-validation.md) |
| **[AI Engineering](ai/ai-engineering/index.md)** | AI Agent 工程化领域知识库（Loop Engineering、Karpathy LLM Wiki 分析等） | [Loop Engineering 知识库](ai/ai-engineering/concepts/loop-engineering-knowledge-base.md) |
| **[100 倍提示词：用妄想目标换思考层级](ai/ai-engineering/hundred-x-prompt/index.md)** | 以公众号文章为线索、以模型厂商官方文档为准绳的提示词方法论教程（2026-12 时点）：目标量级如何抬升思考层级、四句模板各堵住哪种失败、探索/验证/实现三角分工、`/swarm` 与 Codex Ultra 官方口径对照、六项验证清单与八条反模式；82 条编号事实（含正文 12 张截图逐图转录）+ 28 项核验（宣称 100 倍 vs 实测 1.7×~64×、推荐模板非作者实操、人物归属冲突，均逐项登记） | [目标量级](ai/ai-engineering/hundred-x-prompt/concepts/01-target-level.md) · [模板拆解](ai/ai-engineering/hundred-x-prompt/concepts/02-prompt-anatomy.md) · [验证协议](ai/ai-engineering/hundred-x-prompt/concepts/04-verification-protocol.md) |
| **[Gemini 官方 4 个 Skills：写法解剖与四层核验](ai/ai-engineering/gemini-official-skills-wiki/index.md)** | 以公众号文章为线索、以三个官方 GitHub 仓库 README/SKILL.md 原文为准绳的 OKF 教程（2026-12 时点）：4 个 Skill 的机制与边界（gemini-frontend-design／deep-research／modern-web-guidance／gemini-api-dev）、宿主矩阵与安装命令、常驻最小+事实外置+有无对照的「克制式 Skill 写法」（六步、七反模式、四问检验）；60 条编号事实（29 页面事实 + 7 作者主张 + 24 外部核验）+ 17 项声明核验（通过 10 / 有条件 4 / 单源 3），逐条标注文中三处层级滑移（Nano Banana 2 引文、强制视觉验收、205 tokens） | [总览](ai/ai-engineering/gemini-official-skills-wiki/concepts/00-overview.md) · [前端设计](ai/ai-engineering/gemini-official-skills-wiki/concepts/02-frontend-design.md) · [写法模式](ai/ai-engineering/gemini-official-skills-wiki/concepts/06-skill-authoring-restraint.md) · [边界与核验](ai/ai-engineering/gemini-official-skills-wiki/concepts/07-boundaries-and-verification.md) |
| **AI 教育** | AI 教育智能体与教育科技学习成果（OpenMAIC 知识包等） | [OpenMAIC 知识包](ai/ai-education/openmaic/index.md) |
| **[开源赛事](business/opensource-contest/index.md)** | 开源竞赛与政策型开发者大赛的参赛知识包（规则、赛程、评审机制、备赛方法论） | [2026 上海开源软件应用创新大赛知识包](business/opensource-contest/os2026-shanghai/index.md) |
| **算法艺术** | 生成式艺术与算法创意探索（Atomic Emergence 等） | [Atomic Emergence 哲学](ai/algorithmic-art/atomic-emergence/concepts/philosophy.md) |
| **[xuan-compose 实战：手帐贴纸照片生成](dev/tech/xuan-compose-sticker-wiki/index.md)** | 以「照片→手帐记忆卡+透明底贴纸双产物」为案例的 Compose 声明式容器编排 Wiki（podman-compose 翻译重构版 xuan-compose，含可运行配套工程） | [教程总览](dev/tech/xuan-compose-sticker-wiki/00-overview.md) · [模式与验收清单](dev/tech/xuan-compose-sticker-wiki/10-pattern-checklist.md) |
| **[文章转动漫视频/短剧：AI 视频化工具链 Wiki](dev/tech/article-to-video-wiki/index.md)** | 文章/小说/公众号故事→漫剧、AI 真人短剧、解说视频的完整教程（2026-10 时点）：八段制片管线、五层工具选型图谱（Seedance/可灵/H3/Wan/Vidu/火山剧创/SkyProduction 等约 50 款）、TRAE 本机 Skill（Seedream/Seedance/hyperframes/tts/explainer）编排工作流、单集成本账与合规避坑；57 条编号事实 + 信源台账 | [管线全景](dev/tech/article-to-video-wiki/concepts/01-pipeline.md) · [TRAE 工作流](dev/tech/article-to-video-wiki/concepts/03-trae-workflow.md) · [配方与成本](dev/tech/article-to-video-wiki/concepts/04-recipes-and-pitfalls.md) |
| **[fast-anything：只把最慢的 5% 改写成 Rust](dev/tech/fast-anything-wiki/index.md)** | 以公众号文章为线索、以官方仓库与包注册表为准绳的系统教程：定位与收益公式、`scan→port→verify→enable→bench→report` 七段流水线、500 条真实调用 + 派生边界 + 留出集的等价性验证、十语言绑定与 profiling 矩阵、可逆回滚与适用边界；45 条编号事实 + 6 条洞察 + 1 个「热点外壳移植法」模式 | [定位与机制](dev/tech/fast-anything-wiki/concepts/01-positioning-and-mechanism.md) · [七段流水线](dev/tech/fast-anything-wiki/concepts/02-pipeline-and-commands.md) · [等价性验证](dev/tech/fast-anything-wiki/concepts/03-verification-and-reversibility.md) |
| **[Game-Anything：把知识编译成能玩的规则](dev/tech/game-anything-wiki/index.md)** | 以公众号文章为线索、以官方仓库与 npm 注册表为准绳的系统教程：50 条编号事实、5 条四元组洞察、1 个「知识→规则→六检」生产法与 19 项源文核验；讲清它卖的不是「AI 生成游戏」而是「把学习目标编译成可判定规则 + 用六类检查证明规则真的在教」，以及 31 个题材模板、九步制作流程与人机共用同一模拟的双通道设计 | [总览](dev/tech/game-anything-wiki/concepts/00-overview.md) · [知识变规则](dev/tech/game-anything-wiki/concepts/01-knowledge-as-rules.md) · [六检](dev/tech/game-anything-wiki/concepts/03-six-checks.md) |
| **[gemini-api-cli：把 Gemini 接进任意 Agent](dev/tech/gemini-api-cli-wiki/index.md)** | 以公众号短讯为线索、以官方仓库 v0.5.0 为准绳的系统教程：三层职责、20 个顶层命令与 6 个默认模型、媒体「写文件+回路径」契约、20 MB 请求预算与 Files API 48h、interaction ID 式异步、\--usage/--schema/--dry-run\ 自描述接口、自托管两种拓扑与 7 个内置工具；53 条编号事实 + 4 条洞察 + 1 个「能力外设化」模式，并逐条核验短讯 12 项声明（YouTube 直接转字幕不成立、main 的 install-skill 不在 v0.5.0） | [定位](dev/tech/gemini-api-cli-wiki/concepts/00-overview.md) · [媒体流水线](dev/tech/gemini-api-cli-wiki/concepts/03-media-pipeline.md) · [边界与模式](dev/tech/gemini-api-cli-wiki/concepts/08-boundaries-pattern.md) |
| **[TRAE Agent Team：三层编队与已知边界](dev/tech/trae-agent-team-wiki/index.md)** | 以官方公众号发布文为线索、以 TRAE 官方文档为准绳的知识包（2026-12 时点）：58 条编号事实、14 个分级信源、5 条四元组洞察；厘清「团队助理—职能 Agent—Agent Flow」三层构成与个人组队/团队共建两条路径，抽出「三层编队 + 角色三件套 + 卡点分层 + 流程即资产」四个可迁移做法与 5 条反模式；对 10 项公告声明与 7 项第三方实测声明逐条核验——官方更新日志与文档索引尚无该功能专页、采集时本机客户端构建不含入口，故全包无 UI 实测，Flow 配置语法/计费/企业版权限一律标注未核验 | [三层构成](dev/tech/trae-agent-team-wiki/concepts/02-team-anatomy.md) · [组队与角色](dev/tech/trae-agent-team-wiki/concepts/03-teaming-and-roles.md) · [边界与未核验](dev/tech/trae-agent-team-wiki/concepts/06-boundaries.md) |
| **[四款 AI 工作工具选型与使用教程：Trae、豆包电脑版、飞书豆包工作、WorkBuddy](business/platform/ai-workspace-tools-wiki/index.md)** | 2026-11 时点四款主流 AI 工作工具的横向调研与图文上手教程（七概念 R→I→F→V→E）：47 条编号事实、21 个分级信源、6 条四元组洞察；厘清"1 个开发位+3 个办公位"格局与豆包系三入口关系，给出场景-生态双轴选型决策树、八场景矩阵、四档计费对照与 8 条反模式；媒体口径与官方口径冲突逐条并列标注 | [行业全景与名称辨误](business/platform/ai-workspace-tools-wiki/concepts/00-landscape.md) · [选型方案](business/platform/ai-workspace-tools-wiki/concepts/05-selection-playbook.md) · [模式与反模式](business/platform/ai-workspace-tools-wiki/concepts/06-patterns-antipatterns.md) |
| **[豆包工作「0 元」实测拆解：Agent 任务成本与计费结构](business/platform/doubao-work-cost-wiki/index.md)** | 以一篇产品推广文为样本的成本结构教程：Agent token 为何近似平方增长、积分单价×模型倍率−抹零的三层计费、文章「0.01 倍率」与「同类 10% 成本」之间 10 倍的口径冲突、「免费」的三种来源，以及可迁移的「任务级成本三拆核算法」；30 条事实 + 6 条洞察 + 10 项复算 + 8 条反模式 | [Agent 成本解剖](business/platform/doubao-work-cost-wiki/concepts/01-agent-cost-anatomy.md) · [三层计费拆解](business/platform/doubao-work-cost-wiki/concepts/02-pricing-decomposition.md) · [模式与反模式](business/platform/doubao-work-cost-wiki/concepts/05-patterns-and-antipatterns.md) |
| **[企业 AI 提效落地教程：三笔账、四步一链、三次验证](business/enterprise-ai-efficiency-wiki/index.md)** | 以一篇公开公众号活动招募页为唯一信源的 OKF 教程（2026-12 时点）：35 条分账事实（23 页面事实 + 12 作者主张）、4 条四元组洞察、1 个 L1 模式「四步一链」、5 条反模式；核心结论：提效的分界线不是 AI 能不能做，而是出错后能不能归责；验收周期是三次且含一次异常输入，不是一次成功；零效果数据、无产品推荐，页面 4 处自相矛盾并列保留 | [总览](business/enterprise-ai-efficiency-wiki/concepts/00-overview.md) · [四步循环](business/enterprise-ai-efficiency-wiki/concepts/04-four-step-loop.md) · [模式与反模式](business/enterprise-ai-efficiency-wiki/concepts/06-pattern-antipattern.md) |
| **[Dan Koe 一人公司教程：路径产品化、身份先行与信源分层](business/dan-koe-one-person-business-wiki/index.md)** | 以一篇公众号 Dan Koe 金句摘编为线索、以本人站点与第三方报道交叉核验的 OKF 教程（2026-12 时点）：39 条分账事实（13 页面事实 + 9 作者主张 + 17 外部核验事实）、4 条四元组洞察、1 个 L1 模式「路径产品化」、5 条反模式；核心结论：可迁移的是「盘点亲自走通的路径→翻译成最小交付→90 天在职验证」，而非 500 万关注者/1000 万美元的自述数字；5 条引语仅 2 条逐字可证，收入/粉丝/排名均未核验 | [总览](business/dan-koe-one-person-business-wiki/concepts/00-overview.md) · [路径即产品](business/dan-koe-one-person-business-wiki/concepts/01-path-as-product.md) · [模式与反模式](business/dan-koe-one-person-business-wiki/concepts/06-pattern-antipattern.md) |
| **[GPT-6.3 之后 AI 往哪走：物理世界推理、三层阶梯与领域数据套利](business/ai-physical-world-monetization-wiki/index.md)** | 以一篇公众号 GPT-6.3 观点长文为线索、以 OpenAI 官方页与第三方报道交叉核验的 OKF 教程（2026-12 时点）：47 条分账事实（16 页面事实 + 14 作者主张 + 17 外部核验）、8 项 P0 核验（2 ✅ / 5 ⚠️ / 1 ❌）、4 条四元组洞察、1 个 L1 模式「领域数据套利」（五步六反模式），附读法三问；核心结论：能力商品化后利润向场景与数据拥有者转移，但演示≠能力基线、仿真≠量产、有数据≠有壁垒（专属/结构化/合法/绑定付费四道条件） | [总览](business/ai-physical-world-monetization-wiki/concepts/00-overview.md) · [利润转移](business/ai-physical-world-monetization-wiki/concepts/01-profit-transfer.md) · [证据分层](business/ai-physical-world-monetization-wiki/concepts/03-evidence-hierarchy.md) · [模式与反模式](business/ai-physical-world-monetization-wiki/concepts/06-pattern-antipattern.md) |
| **[行动优先：从「想太多」到「做得多」的决策与执行教程](business/action-first-wiki/index.md)** | 以公众号图片型图文为线索的 OKF 教程（2026-12 时点）：46 条分账事实（20 页面事实 + 14 作者主张 + 12 外部核验，零 P0）、4 条四元组洞察（想得深≠想得多／可逆性分诊／单点复利／金句经济）、1 个 L1 模式「可逆优先四步」（五反模式）与 2 个可复用 Skill；核心结论：可迁移的是动作顺序，不可迁移的是名人归属（文内自相矛盾）与成效数字（30w／100w／90% 均为单方叙述） | [总览](business/action-first-wiki/concepts/00-overview.md) · [模式与反模式](business/action-first-wiki/concepts/06-pattern-antipattern.md) |
| **[「六小时闭环」拆解：一篇搞钱短文的六步动作与证据边界](business/six-hour-loop-wiki/index.md)** | 以一篇微信图片消息为唯一信源的 OKF 教程（2026-12 时点）：39 条事实（17 页面事实 + 10 作者主张 + 12 外部核验/检索未得）、5 个信源、5 条四元组洞察、1 个 L1 模式「发布驱动日循环」、1 个可复用 Skill；核心结论：六步是可执行的过程建议，但「100 万 / 6 小时」没有任何样本与口径，纳瓦尔引语被从「回报来自复利」压缩成「财富本质是复利」 | [总览](business/six-hour-loop-wiki/concepts/00-overview.md) · [证据与主张](business/six-hour-loop-wiki/concepts/03-claims-and-evidence.md) · [日循环清单](business/six-hour-loop-wiki/concepts/06-daily-loop-checklist.md) |
| **[急单套利：从「24 小时赚 1 万」拆出可验证的接单漏斗](business/urgency-order-arbitrage-wiki/index.md)** | 以公众号短文为线索的 OKF 教程（2026-12 时点）：56 条编号事实（46 条原文 + 10 条外部核验）、11 个信源、5 条四元组洞察、模式卡「急单漏斗」5 步 + 5 条反模式 + 5 条失效条件（L1）；核心结论：可迁移的是「把别人的紧急当需求信号」这一判断，而非「24 小时 1 万」这个结果——文中两处关键论证（价格敏感度下降、支付意愿高 30%–50%）无引文且与实测文献方向相反（真实时间溢价约 5%） | [总览](business/urgency-order-arbitrage-wiki/concepts/00-overview.md) · [漏斗算术](business/urgency-order-arbitrage-wiki/concepts/02-funnel-arithmetic.md) · [合规边界](business/urgency-order-arbitrage-wiki/concepts/06-compliance-boundaries.md) |
| **[生成式媒体管线：五步图片转视频](media/generative-media-pipeline/index.md)** | 文生图 → 图生视频 → 去水印 → 配乐 → 成片这条通用管线的知识库：三篇分别覆盖锚帧保真（第一帧决定运动合理性）、水印与编解码、文本渲染与缺字降级 | [锚帧保真](media/generative-media-pipeline/concepts/01-anchor-frame-fidelity.md) · [水印与编解码](media/generative-media-pipeline/concepts/02-watermark-and-codec.md) · [文本渲染与降级](media/generative-media-pipeline/concepts/03-text-rendering-and-fallback.md) |
| **[短视频 Skill 全景：30 个可复用 Skill 与筛选决策树](media/short-video-skills/index.md)** | 短视频生产的 Skill 生态全景：从 30 个公开来源盘点（实际 8 个开源视频 Skill 可用）到生成式媒体三路（文案→分镜→成片）的选型决策树；含 30 条编号事实、三类元要素（能力类 / 工艺类 / 组织类）以及 5–13 个原生 Skill 的最小可用流水线 | [生态与选型规范](media/short-video-skills/concepts/01-landscape-and-spec.md) · [管线与选型](media/short-video-skills/concepts/02-pipeline-and-selection.md) · [配方](media/short-video-skills/concepts/03-recipes.md) |
| **[经典文本视频化拆解：「天地不仁」同题双片与 7 个可复用 Skill 卡](media/classic-text-video-teardown/index.md)** | 视频号同题对照视频（同一句提示词交给两个模型做「天地不仁，以万物为刍狗」短片）的七概念知识沉淀：文本层 30 条可证事实 + 8 条推断 + 8 条未观测三分账；4 条四元组洞察（默认注释体、落点伦理、注释密度、耗时非质量）；7 张 Skill 卡（命题三幕法/注释密度分档/对仗句对切镜/典故物件链/落点句设计/同题双跑对照卡/默认模板探针 S7，均 L1）；9 场景迁移矩阵与 8 项验收门 · 事实台账与两轮 V 审查记录 | [风格拆解](media/classic-text-video-teardown/concepts/01-style-teardown.md) · [Skill 卡](media/classic-text-video-teardown/concepts/02-reusable-skills.md) · [迁移建议](media/classic-text-video-teardown/concepts/03-migration-playbook.md) · [案例对照](media/classic-text-video-teardown/concepts/04-case-comparison.md) · [默认模板探针](media/classic-text-video-teardown/concepts/05-default-template-probe.md) |
| **[情绪主权：不反应的生存智慧](humanities/emotional-sovereignty/index.md)** | 情绪管理主题 OKF 教程知识包：38 条编号事实、3 条四元组洞察、1 个可迁移模式「反应留白」；对源文 12 项 P0 声明做权威核验，拦截 3 项硬错误与 1 项口径偏移，附表达抑制代价的对抗性证据与心理健康边界 | [01 应激按钮](humanities/emotional-sovereignty/concepts/01-trigger-mechanism.md) · [02 四条重定义路径](humanities/emotional-sovereignty/concepts/02-four-traditions.md) · [03 七天练习](humanities/emotional-sovereignty/concepts/03-seven-day-practice.md) · [04 边界与安全](humanities/emotional-sovereignty/concepts/04-boundaries-and-safety.md) |
| **[人生意义设计：从「意义是什么」到「此刻可造什么」](humanities/meaning-design/index.md)** | 以公众号提示词长文为线索的 OKF 教程（2026-12 时点）：60 条编号事实、16 个分级信源、4 条四元组洞察、12 项 P0 核验（6✅/4⚠️/2❌，两项 ❌ 落在译名与机构称谓层）与 2 个可复用 Skill；核心结论：源文真正稀缺的是那次提问作用域改写——把不可完成的「意义是什么」换成可交付的「此刻可以多造什么」，而第 4 个意义来源（形成性社群）无法由 AI 提供 | [提问改写](humanities/meaning-design/concepts/02-question-rewrite.md) · [提示词七层](humanities/meaning-design/concepts/03-prompt-anatomy.md) · [边界](humanities/meaning-design/concepts/05-boundaries.md) |
| **[天地不仁：帛书《老子》第五章的文本考据与思想洞察](humanities/daodejing-chapter5/index.md)** | 以王弼本、马王堆帛书甲乙本、郭店楚简四本对勘为基础，辨析“不仁/刍狗/圣人不仁/橐籥/多闻与多言/守中”；26 条编号事实、4 条四元组洞察、1 个「三层读经法」模式、15 条对抗审查记录；附 5 分 34 秒 1080p 配音解说视频、SRT 与逐句脚本 | [视频](humanities/daodejing-chapter5/video/daodejing-chapter5.mp4) · [01 文本考古](humanities/daodejing-chapter5/concepts/01-textual-archaeology.md) · [02 不仁](humanities/daodejing-chapter5/concepts/02-not-benevolent.md) · [03 刍狗与圣人](humanities/daodejing-chapter5/concepts/03-straw-dogs-and-sage.md) · [04 橐籥与守中](humanities/daodejing-chapter5/concepts/04-bellows-and-holding-center.md) |
| **工程化研究** | 深度学习原子化设计等工程方法论研究 | [AI Agent 原子化设计分析](ai/engineering/deep-learning-atomic-design/concepts/ai-agent-atomic-design-analysis.md) |
| **[正念与正面辨析](humanities/mindfulness-positivity/index.md)** | 心智概念知识包：正念（看见）与正面/积极心态（改写）的双教程、联系与区别，及「先接纳后重构」整合模式 | [正念教程](humanities/mindfulness-positivity/concepts/01-zheng-nian-mindfulness.md) · [正面教程](humanities/mindfulness-positivity/concepts/02-zheng-mian-positivity.md) · [联系与区别](humanities/mindfulness-positivity/concepts/03-connection-and-differences.md) |
| **[切蛋糕法则](humanities/cake-cutting-rule/index.md)** | 公平分割方法论知识包：数学公平分割理论（你切我选/修剪法/移动刀/无嫉妒）、机制设计解读（切选分离与利益对齐）、职场处世应用（做蛋糕 vs 切蛋糕、动态股权），附实战示例与信源台账 | [01 数学公平分割理论](humanities/cake-cutting-rule/concepts/01-fair-division-theory.md) · [02 机制设计解读](humanities/cake-cutting-rule/concepts/02-you-cut-i-choose-mechanism.md) · [03 职场与处世应用](humanities/cake-cutting-rule/concepts/03-maker-vs-cutter-workplace.md) |
| **[结伴 × AI 变现](business/jieban-ai-monetization/index.md)** | 行动知识包：高信任社群如何让成员在不消耗信任的前提下获得 AI 变现能力——双主体三元组诊断（真问题/真需求/真目标）、三域飞轮模式（群内零交易、站外赚钱、回站只讲含失败字段的案例）、可直接贴群公告的《愈多案例回流公约》与 90 天核对指标 | [三元组诊断](business/jieban-ai-monetization/concepts/02-real-problem-need-goal.md) · [案例回流公约](business/jieban-ai-monetization/concepts/04-case-reflow-covenant.md) |
| **[三元组探究（OKF bundle）](../../projects/awesome-okf-xs/doc/bundles/guoxue/laozi/dao-san-triads/index.md)** | 心智/行动知识包：从「三」之本体论、时间三分到两组行动三元组，收敛为七条可当场判定的行动原则（2026-10-03 起归档于 OKF bundles，单一可信源） | [生存指南](../../projects/awesome-okf-xs/doc/bundles/guoxue/laozi/dao-san-triads/concepts/04-survival-guide.md) · [「三」本体论](../../projects/awesome-okf-xs/doc/bundles/guoxue/laozi/dao-san-triads/concepts/01-san-yi-birth.md) |
| **[变现方向判断模型](business/monetization-direction-judgment/index.md)** | 判断方法论知识包：把「帮别人判断变现方向」做成五门判据外置链（判据采集 → 准入 → 路径 → 方向成立性 → 退出/迭代），含 14 条误判红线、判断者提问脚本与被帮者自填工具；核心结论是「判据不齐时合法输出为『不可判』，判断者只做判据审核与信号分级、不做方向背书」 | [五门链总览](business/monetization-direction-judgment/concepts/00-overview.md) · [误判红线](business/monetization-direction-judgment/concepts/06-misjudgment-redlines.md) |
| **[红果短剧发布与变现](business/hongguo-duanju-monetization/index.md)** | 实操知识包：45 条编号事实（平台概况／入驻／分账／规格审核／监管／推荐分发／分销／格局）、4 条四元组洞察、1 个可迁移模式「三线卡位变现法」；核心结论是「变现瓶颈在流量池突破而非分成比例，单部豪赌期望为负，小团队须低成本高频 + 平行现金流 + 合规前置」 | [入驻发布流程](business/hongguo-duanju-monetization/concepts/01-publish-flow.md) · [变现路径与测算](business/hongguo-duanju-monetization/concepts/02-monetization.md) · [三线卡位变现法](business/hongguo-duanju-monetization/concepts/03-three-line-pattern.md) |
| **[TRAE 生态特性监测](business/trae-feature-watch/index.md)** | 每周例行追踪官方更新日志、文档新特性、TraeWork 设计库与本地插件/skills 清单变化 | [最新一期周报（2026-10-01）](business/trae-feature-watch/2026-10-01-trae-feature-watch.md) |
| **[什么是生命：多维坐标知识包](humanities/what-is-life/index.md)** | 概念性知识包：生命定义的多元宇宙（8 类定义）、生命维度框架（组织层次×学科视角×定义目的×来源轴）、边界案例（病毒/合成细胞/地外生命）与生命起源；附「生命多维坐标法」可迁移模式 | [01 定义全景](humanities/what-is-life/concepts/01-life-definitions.md) · [02 维度框架](humanities/what-is-life/concepts/02-life-dimensions.md) · [03 边界与未来](humanities/what-is-life/concepts/03-life-boundaries-origin-future.md) |
| **[程昱研读：曹魏谋士的决策、退场与史料分层](humanities/chengyu-wiki/index.md)** | 以《三国志·程昱传》正文与裴注为一手骨架的人物研读 OKF 教程：50 条编号事实、12 个信源、四层史料分判、6 组冲突口径并列、3 条四元组洞察、2 个可迁移模式；「人脯」争议与「位不至公」三说并存不合并 | [人物总览](humanities/chengyu-wiki/concepts/00-overview.md) · [四层史料分判](humanities/chengyu-wiki/concepts/05-source-criticism.md) · [决策练习册](humanities/chengyu-wiki/examples/01-decision-workbook.md) |
| **[贾诩研读：乱世谋士的史料判读与决策结构](humanities/jia-xu/index.md)** | 以《三国志·贾诩传》正文与裴注为一手骨架的人物研读 OKF 教程：66 条编号事实、22 个信源、8 组异文对勘、3 条四元组洞察、2 个可迁移模式（四层判源／归主三问）；「毒士」「文和乱武」与宛城叙事按本传／裴注／演义／网络四层分判，评价分裂拆为才具、士节、秩序责任三把尺 | [00 全书概览](humanities/jia-xu/concepts/00-overview.md) · [03 史料四层](humanities/jia-xu/concepts/03-source-layers.md) · [异文对勘](humanities/jia-xu/references/textual-variants.md) · [05 边界与声明](humanities/jia-xu/concepts/05-boundaries-and-claims.md) |

## 🎯 如何使用

- **刚接触 AI Agent 开发？** 从 [Agent 平台与工具知识包](../../projects/awesome-okf-xs/doc/bundles/jishu/ai/frameworks/ai-agent/index.md) 开始，选择一个感兴趣的框架系统学习
- **想了解 AI 工程化方法论？** 阅读 [AI Engineering](ai/ai-engineering/index.md) 下的 Loop Engineering 等知识库
- **想寻找可复用模式？** 前往 [复盘与模式库](../retrospective/index.md) 获取项目自身沉淀的最佳实践与反模式

## 接入约定

> 新增知识库文档时：
>
> 1. 先按内容主题域选定一级分组（`ai/` `business/` `dev/` `humanities/` `media/` `practice/` `systems/`），再放入其中对应的子域目录；跨主题的「做法、决策、故障」放 `practice/`；自动生成的索引一律在 `_meta/` 下，禁止手工放内容。系统化学习 Wiki 一律沉淀至 [projects/awesome-okf-xs/doc/bundles/](../../projects/awesome-okf-xs/doc/bundles/index.md)（原 learning/ 板块已于 2026-09 迁移至此）；
> 2. 新增分组或重要 Wiki 时，在本页表格与对应分组的 `index.md` 中追加条目；
> 3. 学习 Wiki 遵循“每个工具一个独立原子目录”的规范，使用 `NN-topic.md` 编号命名；
> 4. 索引由 `_meta/scripts/generate_index.py` 生成——**分类索引读的是 frontmatter 的 `category` 字段，不读目录路径**，移动目录不会自动改变分类统计。