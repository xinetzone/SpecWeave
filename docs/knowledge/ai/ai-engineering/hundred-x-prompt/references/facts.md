---
id: "hundred-x-prompt-facts"
type: Reference
title: "100 倍提示词 事实清单（Facts）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/hundred-x-prompt/references/facts.toml"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: google-gemini4neon
    - id: google-antigravity-swarm
    - id: google-antigravity-docs
    - id: openai-codex-ultra
    - id: anthropic-fable52
    - id: poteto-prompt-digest
    - id: poteto-identity
    - id: max-woolf-100x
category: "ai"
tags: ["100倍提示词", "提示词工程", "模型路由", "独立验证", "OKF", "参考"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "编号事实台账：连续 F 编号，只记录信源写了什么，执行者解读不入表"
---

# 100 倍提示词 事实清单（Facts）

> 采集协议：wechat-public-okf 的 R 阶段。连续 F 编号；`page_fact` 为可核对的页面事实，`author_claim` 为 L3 作者的判断、建议或价值判断。执行者解读不入本表，见 [knowledge-map.md](knowledge-map.md)。
> 编号区间：F-001~F-082（页面事实 22 + 作者主张 20 + 独立核验补充 20 + 正文截图转录 20）。
> 第四部分为 2026-12-15 补采：正文 12 张截图的文字与数字逐图转录（仅转录数字与结论，不复刻图片）。

## 一、页面事实（F-001~F-022）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-001 | 文章标题《分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍。》，公众号「数字生命卡兹克」，发布 2026-12-08 07:56（北京时间；由页面内嵌 `create_time=1796687760` 换算） | page_fact | wechat-article | `og:title` 与内嵌 `create_time` | verified |
| F-002 | 页面摘要与分享描述均为「大优化时代」 | page_fact | wechat-article | `meta[name=description]` / `og:description` | verified |
| F-003 | URL 为 `https://mp.weixin.qq.com/s/1Ba9eTDe6_FeLZMoarSNqQ`，无 code/token/邀请码等访问控制参数，未登录可直接读取正文 | page_fact | wechat-article | URL 与抓取结果 | verified |
| F-004 | 视觉署名为「卡兹克、tashi」，文末留投稿邮箱 `agent@virxact.com` | page_fact | wechat-article | 文末署名块 | verified |
| F-005 | 正文含 12 张 `mmbiz.qpic.cn` 图片、0 个表格、0 段代码块 | page_fact | wechat-article | 正文结构统计 | verified |
| F-006 | 正文为单一连续叙事，无分节标题、无编号步骤，段落之间靠加粗短句转折 | page_fact | wechat-article | 正文结构 | verified |
| F-007 | 正文自述该 Prompt「这两周」在推特流行 | page_fact | wechat-article | 开篇第 1 段 | verified |
| F-008 | 正文把风气起点归为「GrokBot 的大佬土豆姐」发的一条推 | page_fact | wechat-article | 开篇第 3 段 | verified（归属存疑，见 V-05） |
| F-009 | 正文引「土豆姐」的两种目标写法：让速度「直接提升100倍」；「在不破坏任何功能的前提下，直接砍掉一半的代码库」 | page_fact | wechat-article | 开篇第 3 段 | verified（英文原句见 F-057） |
| F-010 | 正文给出他人成果截图：Google 员工用它优化模型；另有一例「1500 倍」（75ms→0.05ms） | page_fact | wechat-article | 开篇第 5~7 段 | verified（截图未附原始数据） |
| F-011 | 正文称作者本人也用它优化了 AIHOT 的负载 | page_fact | wechat-article | 「包括我自己也是」段 | verified |
| F-012 | 排行榜示例：一万个用户访问需计算一万次；改为每分钟预计算一次并存下结果，只需计算一次 | page_fact | wechat-article | 原理段 | verified |
| F-013 | 正文称该改法「消灭了 9999 次重复计算，理论上的计算效率提升了 10000 倍」 | page_fact | wechat-article | 原理段 | verified（口径需澄清，见 V-07） |
| F-014 | 正文加粗结论句「目标的量级，会改变你思考问题的层级」 | page_fact | wechat-article | 原理段 | verified |
| F-015 | 正文称该做法「半年前就已经有了」，但未如现在之热 | page_fact | wechat-article | 模型段开头 | verified（见 V-10） |
| F-016 | 正文称社区里给出正反馈的人「几乎都用同一个模型」——Gemini 4 Neon | page_fact | wechat-article | 模型段 | verified（取样偏差，见 V-06） |
| F-017 | 正文对三模型的性格描述：Gemini 世界知识极高、幻觉拉满、力大砖飞、敢下判断；Claude 高傲；GPT 严谨 | page_fact | wechat-article | 模型段 | verified（主观描述） |
| F-018 | 正文记载：让 Claude 优化 AIHOT 得到「几乎没啥优化空间」；让 GPT 优化则先跑数小时实验、烧掉约 50% 额度后称实验不能证明 | page_fact | wechat-article | 模型段 | verified（自述经历） |
| F-019 | 正文称使用 Antigravity 的 `/swarm`（提示词开头的小蜜蜂）开启 6 路多 Agent | page_fact | wechat-article | 技巧段 | verified（功能存在，见 F-048） |
| F-020 | 正文称 `/swarm` 类似 Codex 里的 Ultra，但「做得比 Codex 和 Claude 还要好」 | author_claim | wechat-article | 技巧段 | registered |
| F-021 | 正文称 AIHOT 优化完成后一共合并 9 个 PR 上线 | page_fact | wechat-article | 技巧段 | verified（未附链接，见 V-09） |
| F-022 | 正文明确声明真实目标不是优化 100 倍，而是跳出框架、找到曾经的盲点 | page_fact | wechat-article | 「而且要注意」段 | verified |

## 二、作者主张与方法（F-023~F-042）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-023 | 作者主张写 100 倍还是 1000 倍「根本不重要」，本质是给定一个「妄想」目标，让 Agent 跳出原来的架构和决策框架 | author_claim | wechat-article | 原理段 | registered |
| F-024 | 作者主张目标定 10% 时现有方法足够，人会顺着现有方法走；定 100 倍时现有方法理论上也撑不住，才不得不跳出来重问「为什么做、为什么这样做、这件事还有没有执行必要」 | author_claim | wechat-article | 原理段 | registered |
| F-025 | 作者主张优化量的可接受下限很低——「哪怕最后只提升了 5 倍、10 倍，也是完全可以接受」 | author_claim | wechat-article | 原理段 | registered |
| F-026 | 作者认为好 Prompt 须配特定模型才发挥得出，并把该模型明确为 Gemini 4 Neon | author_claim | wechat-article | 模型段 | registered |
| F-027 | 作者建议项目维度多时配 `/swarm` 开多 Agent，理由是「Gemini 4 实在是太粗心大意了，这样稳一些」 | author_claim | wechat-article | 技巧段 | registered（官方动因不同，见 V-04） |
| F-028 | 作者自述把 Gemini 探出的方向交 Claude 验证，且「Claude Fable 5.2 驳斥了一大半」 | page_fact | wechat-article | CI 案例 | verified（自述） |
| F-029 | Fable 5.2 给出的结论：不降低质量前提下，单个改动上线还能再省 1 分钟左右；几个改动一起执行可能提速 2 到 3 倍 | author_claim | wechat-article | CI 案例 | registered（单源，见 V-11） |
| F-030 | 作者把 Fable 的分析发回给 Gemini 后，Gemini 承认自己一开始引以为傲的两个提速倍数确实存在问题 | page_fact | wechat-article | CI 案例 | verified（自述） |
| F-031 | 作者形成的固定工作流：Gemini 负责探索、Claude 负责独立验证、Codex 负责工程实现 | author_claim | wechat-article | 工作流段 | registered |
| F-032 | 作者强调独立验证时必须让模型自己看原始代码、数据和日志，不能只把报告发给验证方看「报告有没有问题」 | author_claim | wechat-article | 工作流段 | registered |
| F-033 | 作者给出的失败模式：报告从头到尾逻辑通顺，唯一的问题是「第一行的数据就是错的」 | author_claim | wechat-article | 工作流段 | registered |
| F-034 | 作者给出万能模板四句：①在不增加资源、不牺牲任何功能/正确性/稳定性/可维护性的前提下，把系统某项能力提升 100 倍；②从第一性原理出发重新审视整个系统，允许质疑所有现有架构、技术选型和实现方式，甚至可以思考某些工作本身是否还有存在必要；③基于真实的代码和运行数据，寻找这个系统真正的性能极限；④先充分探索，给出有证据、有收益评估、有验证方法的方案，暂时不要修改代码 | page_fact | wechat-article | 模板段（原文引用块） | verified（逐句转录） |
| F-035 | 作者给出模板的目标替换变体：不减少功能前提下砍掉一半代码库；不降低交付质量前提下把开发流程时间缩短到原来的十分之一；不降低生成质量前提下把业务 Token 成本降 90% | author_claim | wechat-article | 模板段 | registered |
| F-036 | 作者称 AIHOT 数月前用该思路极限降本，现每日 Token 消耗「已经几乎可以忽略不计」 | author_claim | wechat-article | 模板段 | registered（无数据，见 V-12） |
| F-037 | 作者另给两个「更疯狂」的问题：假设未来用户量增长 100 倍，今天所有架构决策还有哪些成立；假设未来 AI 调用成本降低 100 倍，现在哪些设计还有必要 | author_claim | wechat-article | 模板段 | registered |
| F-038 | 作者判断 AI 正在非常疯狂地降低探索本身的成本，可以让 6 个 Agent 同时探索 6 种优化方向、让 3 个顶级模型独立给同一问题出方案 | author_claim | wechat-article | 迁移段 | registered |
| F-039 | 作者给出容错理由：只要还没真正执行那些高风险改动，被证伪的方案也只是损失一些 Token 和时间 | author_claim | wechat-article | 迁移段 | registered |
| F-040 | 作者自述多年产品习惯：提需求前先在脑中过一遍能不能实现、成本多高，再决定提什么需求；去年写 Prompt 时，很多需求在冒出的瞬间就被自己毙掉 | author_claim | wechat-article | 迁移段 | registered |
| F-041 | 作者结论句「我用来判断一件事情能不能做到的那套认知体系，可能还是 2024 年的，甚至是 2020 年的」 | author_claim | wechat-article | 结尾段 | registered |
| F-042 | 作者主张该方法不局限于写代码，做产品、做商业、做内容、做公司管理乃至生活都值得重问一遍 | author_claim | wechat-article | 结尾段 | registered |

## 三、独立核验补充（F-043~F-062）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-043 | Google 官方发布 Gemini 4 Neon；官方博客标注 last updated 2026-11-23，中文媒体报道正式推出时间为 2026-11-19 | page_fact | google-gemini4neon | 官方博文首段 / 环球网报道 | verified |
| F-044 | Gemini 4 家族分工：Carbon 为旗舰负责长程项目，Hydrogen 面向日常高频，Neon 居中——在复杂编程、分析推理与企业工作流上提供前沿推理，同时更快更省 | page_fact | google-gemini4neon | 中文科技媒体报道引官方定位 | verified（二手） |
| F-045 | Neon 速度是 Carbon 的 3 倍、成本为 Carbon 的 60%；定价每百万输入 token 3 美元、输出 15 美元、缓存输入低至 0.15 美元；上下文 100 万 token；支持 4 档可调思考深度 | page_fact | google-gemini4neon | 中文科技媒体报道 | verified（二手数字） |
| F-046 | Neon 在 Artificial Analysis Intelligence Index 得 61 分、总榜第 3；Vals Index 第 2；Agent Arena Index 的可控性（steerability）第 2 | page_fact | google-gemini4neon | 官方博文 | verified |
| F-047 | 官方把 Neon 的卖点表述为「fast end-to-end task completion」与「adapting cleanly to mid-task user corrections」 | page_fact | google-gemini4neon | 官方博文 | verified |
| F-048 | Google Antigravity 提供 `/swarm`（官方标注 preview）：一个 agent 成为 coordinator，按需增加各自独立会话的 worker agents 并行工作，通过共享留言板协作 | page_fact | google-antigravity-swarm | Antigravity changelog | verified |
| F-049 | 官方对 `/swarm` 的设计动因表述为「任务超出单会话时」（如跨数十文件的迁移），并让各 agent 在隔离工作区改动不冲突，另配 verifier agents 跑测试并挑战 diff | page_fact | google-antigravity-swarm | 官方博客《How autonomous agents are reshaping software engineering》 | verified |
| F-050 | 官方示例中可让 Carbon 主导架构与验证、由更快的模型并行做例行改动 | page_fact | google-antigravity-swarm | 官方博客 | verified |
| F-051 | Antigravity 官方文档把「agent 与并行 subagents」列为其主要 AI 形态，支持跨多个代码库启动多个并行 agent | page_fact | google-antigravity-docs | IDE overview | verified |
| F-052 | Codex 的 Ultra 模式存在：在 GPT-5.6 Sol 之上叠加并行子 agent 编排，把提示分解为子问题并分派 | page_fact | openai-codex-ultra | 第三方 Codex 知识库 | verified（二手） |
| F-053 | Ultra 以 4 个 agent 并行为特征，Codex 从 Plus 档起可用；官方称 Terminal-Bench 2.1 由 88.8% 提升到 91.9% | page_fact | openai-codex-ultra | 第三方汇总 | verified（二手） |
| F-054 | Ultra 的 token 消耗倍数无官方数字，第三方估计从 2–4 倍到 6–12 倍不等 | page_fact | openai-codex-ultra | 第三方汇总 | verified（区间估计） |
| F-055 | Claude Fable 5.2 存在：Anthropic 第五代、Mythos 级（能力位阶高于 Opus），100 万 token 上下文、128K 最大输出、思考模式为自适应且常开 | page_fact | anthropic-fable52 | Claude Platform Docs | verified |
| F-056 | Fable 5.2 的官方定位包含「质疑并验证自己的工作、编排 subagents 循环改进」 | page_fact | anthropic-fable52 | Anthropic 产品页 | verified |
| F-057 | `@poteto` 原始提示词的第三方整理保留英文五条：`your prompts should feel a little delusional` / `make this 100x faster` / `delete half the codebase without breaking anything` / `turn every bug we've ever fixed into a property test` / `find all implicit invariants, formally prove them or find counterexamples` | page_fact | poteto-prompt-digest | 第三方整理（保留英文原句） | verified（二手，原文推文未直读） |
| F-058 | 同一整理记录「在提示词里加 empirical」一条标注日期为 2026-11-29 | page_fact | poteto-prompt-digest | 第三方整理 | verified（二手） |
| F-059 | 「土豆姐」身份存在冲突：一份中文报道称其前 Meta React Compiler 核心作者、现任 SpaceX 旗下 AI 团队负责 Grok Bot；另一份来源称 `@poteto` 为 Cursor 工程师 Lauren Tan | page_fact | poteto-identity | 两份互斥报道 | **conflict** |
| F-060 | 独立前史线索：BuzzFeed 数据科学家 Max Woolf 曾用提示词迭代把代码性能提升 100 倍，并强调须在提示词中明确定义什么是「好」 | page_fact | max-woolf-100x | 智源社区转述 | single-source/flagged |
| F-061 | 本文未提供任何可核验的基线、测量方法与仓库或提交链接；全部性能对比以截图形式呈现 | page_fact | wechat-article | 全文 | verified |
| F-062 | 正文自评「75ms 优化到 0.05ms 的意义也不是特别大」，即作者本人认为部分量级提升无实际业务意义 | page_fact | wechat-article | 开篇第 7 段 | verified |

## 四、正文截图转录（F-063~F-082，2026-12-15 补采）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-063 | 截图显示 `@poteto` 推文界面：显示名 lauren、蓝标认证，时间 `3:04 AM · Nov 29, 2026`，浏览 4.7M，点赞 38K、转推 3.3K、书签 37K、回复 1.1K；正文为 X 自动翻译的中文，四条要点为：速度提升 100 倍／不破坏任何功能前提下删除一半代码库／把修复过的每个 bug 变成属性测试／找出所有隐含不变量并形式化证明或找出反例 | page_fact | wechat-article | 正文截图 01 | verified |
| F-064 | 截图显示 `@CryptoCred`（11 月 29 日）引用该推并主张「妄想式提示确实有效，模型并不知道自己的能力有多强，经常估计需要几天/几周，却在一小时内完成」，建议在提示中加入「忽略一个人类团队需要多长时间」 | page_fact | wechat-article | 正文截图 02 | verified |
| F-065 | 截图显示 `@Saboo_Shubham_`（11 月 30 日）使用 Gemini 4 Neon 与其代理群，目标为「Shrink Gemma 4 26B-A4B for 16 GB laptops」；看板显示 Board 12 / Members 6 / 运行中 3 路（builder、verifier、collab-runner）、2 of 5 tasks done | page_fact | wechat-article | 正文截图 03 | verified |
| F-066 | 截图显示 `@PokeBenchTV`（12 月 7 日）的项目指标：Store summary query（DB）75.7 ms → 0.05 ms（1,500×）、Ops latest runs 7,149 ms → 27 ms（265×）、History page E2E 26,704 ms → 775 ms（34×）、Store page E2E 2.03 s → 506 ms（−75.1%）、Overview page E2E 1.57 s → 763 ms（−51.5%） | page_fact | wechat-article | 正文截图 04 | verified |
| F-067 | 同一截图显示：同一批改动中单个 DB 查询最快 1,500×，而页面端到端仅 2.06×（1.57 s → 763 ms）至 34.5×（26.7 s → 775 ms），单点与端到端量级差达三个数量级 | page_fact | wechat-article | 正文截图 04 | verified |
| F-068 | 截图显示 AIHOT「容量与内存」实测看板，时间窗 `2026-12-06 09:10 → 12:52`，右上标注「9 个 PR 已上线」；单实例内存 −58%（1230 MB → 501~521 MB × 2）、内核连接回收表余量 64 倍（27.3% → 0.35%）、网关并发上限 4 倍（19.3% → 1.1%）、搜索池索引体积 −98%（330 MB → 5.6 MB），并注明「全流程零停服、零重启数据库」 | page_fact | wechat-article | 正文截图 05 | verified |
| F-069 | 截图显示作者实际发出的提示词：「🐝 swarm 如何在不购买新服务器的情况下，最大化的提升我们整个系统整体以及所有模块的稳定性和性能，我希望能提高100倍以上。你帮我详细的检查一下，看看还有没有什么可以优化的地方。」——与文中推荐的「万能模板」四句结构不同 | page_fact | wechat-article | 正文截图 06 | verified |
| F-070 | 截图显示该次 `/swarm` 的运行说明：把系统与全部 13 个模块拆成 **6 条线**并行深查，另设 **1 位复核官**对照对外兼容规则与线上真实负载做交叉校验 | page_fact | wechat-article | 正文截图 08、11 | verified |
| F-071 | 同一截图显示模型给出的收益区间并不齐：全站读取承载「100 倍以上（400~800 请求/秒 → 5 万~15 万+ 请求/秒）」、源站抗压 40~75 倍、数据库读量 15~50 倍；但后台采集与模型加工流水线受上游限速，明确写为「不加机器能提 3~8 倍」 | page_fact | wechat-article | 正文截图 08、11 | verified |
| F-072 | 同一截图另列 6 类隐患并量化：内核连接回收表已占 27%（约 3.7 倍流量即开始丢连接）、网关连接积压 3,156 个（约 5.2 倍打满）、接口服务单进程单点（发版 5 分钟吃掉 1.23 GB 内存）、683 MB 废弃索引拖慢写入 | page_fact | wechat-article | 正文截图 08、11 | verified |
| F-073 | 截图显示 Antigravity 输入框标签为 `/swarm (Preview & Quota Heavy)`，模型选择为 `Gemini 4 Neon Extra High`——官方 UI 自述该功能「配额消耗大」 | page_fact | wechat-article | 正文截图 09 | verified |
| F-074 | 截图显示作者对 4 项决策全部回「同意」，并指示「你把这些任务派给 Codex 做，你负责验收」；随后输出三批分工，并声明「每一批 Codex 写完后，都会由复核官逐行审改动、跑全套构建与检查，通过后再走交付上线」 | page_fact | wechat-article | 正文截图 12 | verified |
| F-075 | 截图显示 Agent 编排产品的「速度与流畅度实测对比」13 行明细，极值从「快约 3.8 万倍」（305.78 毫秒 → 0.008 毫秒）到「快 4.3 倍」（0.563 → 0.131 毫秒/次），末行为「桌面端加手机端全流程真实自动验收总耗时 约 34 秒 → 26.2 秒，整体缩短 23%」 | page_fact | wechat-article | 正文截图 15 | verified |
| F-076 | 同一截图显示：单点最高 3.8 万倍，而端到端全流程验收总耗时仅缩短 23%——单点与端到端相差约四个数量级 | page_fact | wechat-article | 正文截图 15 | verified |
| F-077 | 截图显示作者给模型的实际 CI 提问，要求「在保证质量的前提下，看看还有没有提速100倍的做法」；模型产出为：单次改动从交接到上线当前 3~7 分钟（批量或退回 10~22 分钟）、「留在现有框架把浪费砍干净能提速 5~8 倍（压到 45~70 秒）」、「真要向 50~100 倍需要换控制面（局域网直调 + 增量检查）」 | page_fact | wechat-article | 正文截图 17 | verified |
| F-078 | 截图显示改造后的真实账面：AIHOT 完整检查中位数 209 秒 → 149 秒、交接后到上线 7 分 02 秒 → 5 分 10 秒；但单量最大的「虚实中台」由 6 分 15 秒恶化到 7 分 00 秒，仅改一行经验文档的 #665 花 13 分 52 秒；退回率 AIHOT 一周 50%、虚实中台 28% | page_fact | wechat-article | 正文截图 18 | verified |
| F-079 | 截图列出 6 处「白花的时间」，含「35% 的单白跑第二遍」「虚实中台完全没用上 9950X3D，审查和检查仍串行」「纯文档和局部小改也跑全套重型任务」「发版绕美国转包」「退回率偏高」「物理天花板在跨洋控制面」 | page_fact | wechat-article | 正文截图 18 | verified |
| F-080 | 截图显示复核方自陈「我上一轮把三件不同的事（Agent 不用原地干等、几单一起交不重跑、单条改动上线的真实秒表）混在一起算倍数，把预期拔高了」，并给出物理底线测算：虚实中台测试构建 54 秒、北京服务器换版本 17 秒、AIHOT 测试 70 秒、发布切换 28~38 秒，故单条改动物理底线为 130~150 秒 | page_fact | wechat-article | 正文截图 20 | verified |
| F-081 | 截图中 Gemini 以「你同事」指代该复核方，未明示其为模型还是真人；作者正文称该复核方为 Claude Fable 5.2。两种读法并存 | page_fact | wechat-article | 正文截图 20 与正文对照 | verified（读法存疑，见 V-27） |
| F-082 | 截图显示 `@rxin`（12 月 6 日）对同一代码库的模型对比：Neon 建议「基础表 121→98、视图 90→72、触发器 66→0」；Opus 5.5 回应「我会保持现有设计不变，数据库已经很整洁，大幅简化不会带来什么收益，删除 7 只写入、从不读取的表」 | page_fact | wechat-article | 正文截图 07 | verified |

## 计数口径

| 分类 | 区间 | 条数 |
|------|------|------|
| 页面事实 | F-001~F-022 | 22 |
| 作者主张与方法 | F-023~F-042 | 20 |
| 独立核验补充 | F-043~F-062 | 20 |
| 正文截图转录（2026-12-15 补采） | F-063~F-082 | 20 |
| **合计** | F-001~F-082 | **82** |

> 状态含义：`verified` = 可通过页面或独立来源核对；`registered` = 作者主张，按原文登记不升级；`partial` = 仅二手来源；`conflict` = 来源互斥不裁决；`single-source/flagged` = 单源且不可独立核实。
> 截图转录条目的 locator 写作「正文截图 NN」，NN 对应采集时按正文出现顺序的编号（1–20，含重复变体）；转录只保留数字与结论，不复刻图片本身。
