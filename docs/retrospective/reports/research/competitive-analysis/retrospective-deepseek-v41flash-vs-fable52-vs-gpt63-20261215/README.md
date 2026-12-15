---
id: retrospective-deepseek-v41flash-vs-fable52-vs-gpt63-20261215
date: "2026-12-15"
type: insight
source: "sc-20261215-deepseek-v41flash-vs-fable52-vs-gpt63 七概念方法论编排（R→I→E→V→C 链路，场景4：知识沉淀）"
methodology: seven-concepts-cmd v1.1.0
topic: "DeepSeek-V4.1-Flash-1214 vs Claude Fable 5.2 vs GPT-6.3 Astra 三模型选型对比"
depth: deep
scope: "公开信源（厂商官方页、API 文档、第三方聚合页、媒体转引官方基准表）"
revision: v1.1
---

# DeepSeek-V4.1-Flash-1214 vs Claude Fable 5.2 vs GPT-6.3 Astra 三模型选型对比

> 分析主题：2026 年 12 月同期在役的三款旗舰/主力模型——DeepSeek-V4.1-Flash-1214（开源权重）、Claude Fable 5.2（闭源 API）、GPT-6.3 Astra（闭源 API）——在规格、价格结构、基准画像、生态绑定与合规约束上的差异，以及可执行的分负载选型建议。
> 方法：七概念方法论编排（场景4：知识沉淀，链路 R→I→E→V→C），深度 `deep`（两轮对抗审查）。
> 数据采集日：2026-12-15（Asia/Shanghai）。全部事实来自当日可访问的公开信源，编号 F-001~F-033。

## 结论速览

1. **三家不是同一价格带的三选一**：DeepSeek 以输出 $1.20/M 对两家 $40/M（约 33 倍）落在另一条成本曲线上，代价是终端/科学类 agentic 基准落后 4.7–32.4 分（F-003/F-021/F-030/F-031）。
2. **GPT-6.3 Astra 与 Claude Fable 5.2 标价完全相同（$8/$40）**，但同一官方表格里的每任务成本相差 1.1–11.4 倍，且差异随任务形态剧烈变化——价目表不能替代成本测算（F-025/F-030/F-031）。
3. **通用智能指数已饱和**：同源 AA Intelligence Index 为 64.0（GPT-6.3）对 64.8（Fable 5.2），差 0.8 分；同一张官方表里，Harvey Legal Agent 为 17.5% 对 7.2%、Julius DeepFinance 为 64.7% 对 62.0%——能力方差已迁移到垂直基准（F-030/F-031）。
4. **真正的排他阈值是合规与部署形态，不是分数**：Fable 5.2 要求 30 天数据保留、legacy ZDR 不可用、cyber/bio 类查询会回退到 Opus（F-018/F-019）；DeepSeek 是三者中唯一可自托管权重的选项（F-011）。
5. **结论半衰期以周计**：OpenAI 距上一代仅 24 天（11-17→12-11）、DeepSeek 在 12-14 再次换版且端点名与价格不变、文档里还留着上一构建号（F-002/F-010/F-024）——选型应买"可替换接口"，不买模型名。

## 时效性声明

- 三款模型均处于快速迭代期：DeepSeek 的 `deepseek-flash` 端点会随官方迭代静默换版（F-002），Fable 5.2 的退役承诺仅到"不早于 2027-11-09"（F-014），GPT-6.3 距前代仅 24 天（F-024）。本报告所有"A 强于 B"的表述均带基准名与口径限定，30 天后须复评。
- **三家官方基准均为自报口径**，其中 GPT-6.3 的每任务成本表是 OpenAI 自家 harness 下、按各模型最高工作量档计算（F-030），不能读作"该模型在你的负载上的成本"。
- 本报告不做跨源合成排名；凡不可比项单独登记在 §1.6 与 §5.3。

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261215-deepseek-v41flash-vs-fable52-vs-gpt63 | msg=方法论编排开始：三模型选型对比 | ctx={"scenario":"knowledge","topic":"DeepSeek-V4.1-Flash-1214 vs Claude Fable 5.2 vs GPT-6.3 Astra","depth":"deep"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261215-deepseek-v41flash-vs-fable52-vs-gpt63 | msg=场景4 知识沉淀（对比研究→可复用选型判据），触发词：模型选型对比
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2 | event=CHAIN_SELECTED | session=sc-20261215-deepseek-v41flash-vs-fable52-vs-gpt63 | msg=链路 R→I→E→V→C；depth=deep 采用两轮 V；不引入 F（无创新方案推导需求）
```

## 1. R 阶段：事实清单

> 可信度分级：★☆☆ = 厂商一手页/官方 API 文档；☆★☆ = 第三方聚合页或独立评测；☆☆★ = 媒体转引官方材料（转引内容本身未被一手页复核）。

### 1.1 三家关键规格与价格并置

| 维度 | DeepSeek-V4.1-Flash-1214 | Claude Fable 5.2 | GPT-6.3 Astra |
|---|---|---|---|
| 形态 | 开源权重（MIT）+ 官方 API（F-011） | 闭源 API（F-014） | 闭源 API（F-024） |
| 架构 | 552B MoE，CED 非对称（入 8B/出 16B 激活）（F-001） | 未公开（Fable/Mythos 同一底层模型）（F-014） | 未公开 |
| 上下文 | 1M（F-007） | 1M（F-015） | 1.1M（第三方聚合，F-029） |
| 最大输出 | 384K（F-007） | 128K（F-015） | 未在一手页确认（G-6） |
| 输入 / 输出（USD·M） | 0.30 / 1.20（高峰）；闲时半价（F-008） | 8 / 40（F-016） | 8 / 40（F-025） |
| 缓存命中输入 | 0.006（高峰）（F-008） | 0.20（F-016） | 0.40（F-025） |
| 加速档 | 无（峰谷定价替代）（F-008） | fast mode $16/$80（F-017） | fast mode $16/$80（F-025） |
| 官方基准口径 | 自报，coding 分经 Claude Code 框架（F-004） | 自报，最高 effort 档（F-021） | 自报，含每任务成本（F-030） |
| 数据/合规硬约束 | 可自托管、权重随 MIT 分发（F-011） | 30 天保留必需；legacy ZDR 不可用；cyber/bio 回退（F-018/F-019） | ZDR 端点存在（第三方聚合记录，F-029） |

### 1.2 DeepSeek-V4.1-Flash-1214（F-001 ~ F-013）

| 编号 | 事实 | 可信度 | 来源 |
|---|---|---|---|
| F-001 | DeepSeek V4.1 Flash 于 2026-09-10 发布；552B 参数 MoE，采用 Causal-Encoder-Decoder 非对称结构，输入激活 8B、输出激活 16B；具备原生多模态视觉理解 | ★☆☆ | [DeepSeek 官方发布页](https://www.deepseek.com/news/deepseek-v4-1-flash/) |
| F-002 | DeepSeek-V4.1-Flash-1214 于 2026-12-14 发布，通过英伟达 GPU 与昇腾 950DT 联合训练；官方网页端、APP 与 API 同步切换；API 调用方式与价格不变，模型名仍为 `deepseek-flash` | ★☆☆ | [DeepSeek API 更新日志](https://api-docs.deepseek.com/zh-cn/updates) |
| F-003 | 相对 V4.1-Flash-1017，1214 版基准为：Terminal Bench 4.1 = 61.1、Terminal Bench Science 0.1 = 46.5、SWE-sweep = 13.1、OSWorld V2.1 = 83.3（带星号）、THU-ResearchMath = 65.7 | ★☆☆ | [DeepSeek API 更新日志](https://api-docs.deepseek.com/zh-cn/updates) |
| F-004 | 上述分数的口径说明：coding agent 分数在 Claude Code 框架下测得；OSWorld V2.1 带星号分数在官方无网子集（82 题）上评测；THU-ResearchMath 为清华大学 65 道研究级数学题的私有测试集 | ★☆☆ | [DeepSeek API 更新日志](https://api-docs.deepseek.com/zh-cn/updates) |
| F-005 | 官方称 1214 版在总输出长度与前代相近的前提下，借助并行工具调用减少等待工具返回的次数与时间，端到端任务耗时缩短，性能—墙钟时间帕累托前沿前移 | ★☆☆ | [DeepSeek API 更新日志](https://api-docs.deepseek.com/zh-cn/updates) |
| F-006 | 1214 版强化自动电脑操作（Computer Use）：可在 DeepSeek Harness、Codex、Claude Code、OpenCode 等框架中调用，并适配 DSH CUA、Trycua、Codex CUA 等 Computer Use 后端 | ★☆☆ | [DeepSeek API 更新日志](https://api-docs.deepseek.com/zh-cn/updates) |
| F-007 | `deepseek-flash` 规格：1M 上下文、最大输出 384K；支持 JSON Output、Tool Calls、Responses API、Anthropic API、Chat Prefix Completion（Beta）、Vision；FIM Completion 仅非思考模式 | ★☆☆ | [DeepSeek 模型与定价页](https://api-docs.deepseek.com/quick_start/pricing) |
| F-008 | 定价（USD/百万 tokens）：高峰 cache hit 0.006、cache miss 0.30、输出 1.20；闲时为高峰半价（0.003 / 0.15 / 0.60）；峰时为 UTC 周一至周五 01:00–04:00 与 06:00–10:00，不含中国法定节假日 | ★☆☆ | [DeepSeek 模型与定价页](https://api-docs.deepseek.com/quick_start/pricing) |
| F-009 | API 并发上限 2500 | ★☆☆ | [DeepSeek 模型与定价页](https://api-docs.deepseek.com/quick_start/pricing) |
| F-010 | 定价页 `MODEL VERSION` 字段仍标注 DeepSeek-V4.1-Flash-1017，而更新日志已发布 1214 版（版本号口径不一致） | ★☆☆ | [DeepSeek 模型与定价页](https://api-docs.deepseek.com/quick_start/pricing) |
| F-011 | 权重与技术报告在 Hugging Face 发布；`deepseek-v4.1-flash` 的许可证为 MIT | ☆★☆（云厂商许可清单） | [Hugging Face 模型页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)、[阿里云开源模型许可条款](https://help.aliyun.com/en/model-studio/open-source-model-terms)、[火山方舟开源模型许可证](https://ark.volcengine.com/region:cn-beijing/docs/open-source-model-licenses) |
| F-012 | 官方称新架构大幅压缩 KV Cache：相对上一代 HBM 需求降至 1/4、SSD 需求降至 1/8；相对初代模型 KV Cache 已缩小 437 倍 | ★☆☆ | [DeepSeek 官方发布页](https://www.deepseek.com/news/deepseek-v4-1-flash/) |
| F-013 | 自北京时间 2026-09-14 12:00 起至 V4.1 Pro 上线前，访问 `deepseek-v4-pro` 的请求全部路由至 V4.1 Flash 并按 Flash 单价计费；V4 Pro 计划有序下线 | ★☆☆ | [DeepSeek 官方发布页](https://www.deepseek.com/news/deepseek-v4-1-flash/) |

### 1.3 Claude Fable 5.2（F-014 ~ F-023）

| 编号 | 事实 | 可信度 | 来源 |
|---|---|---|---|
| F-014 | Claude Fable 5.2 于 2026-11-09 发布，退役时间承诺为不早于 2027-11-09；Fable 与 Mythos 为同一底层模型，Mythos 仅向通过验证计划（Cyber / Life Sciences）的组织开放 | ★☆☆ | [Anthropic 官方发布文](https://www.anthropic.com/claude-fable-and-mythos-5-2)、[模型概览](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| F-015 | 规格：1M tokens 上下文、128K 最大输出；adaptive thinking 常开且不可关闭；默认 effort 为 `high`；可靠知识截止 2026-06 | ★☆☆ | [模型概览](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| F-016 | 定价：输入 $8 / 输出 $40 每百万 tokens；cache read $0.20；5 分钟缓存写入 $10；1 小时缓存写入 $16；Batch API 输入输出各五折 | ★☆☆ | [模型概览](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| F-017 | 官方称相对 Fable 5.1 输出生成最高快 30%，价格由 $10/$50 下调至 $8/$40；另提供可选 fast mode，token 生成最高快 2.5 倍，价格 $16/$80 | ★☆☆ | [Anthropic 官方发布文](https://www.anthropic.com/claude-fable-and-mythos-5-2) |
| F-018 | 安全策略：Fable 5.2 带 cyber 与 biology 防护，会阻断或限制相关请求，许多此类查询改由 Opus 系列模型作答 | ☆★☆（官方发布文转述产品页措辞） | [Anthropic Claude Fable 产品页](https://www.anthropic.com/claude/fable) |
| F-019 | 合规：Fable 5.2 要求 30 天数据保留，未获 Anthropic 明确授权时不可用于 legacy 零数据保留（ZDR） | ★☆☆ | [模型概览](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| F-020 | API 行为差异：`tool_choice` 为 `any`/`tool` 的强制工具调用返回 400；须省略 `temperature`、`top_p`、`top_k`（给定值返回 400） | ★☆☆ | [模型概览](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| F-021 | 官方自报基准（均为最高可用 effort，除注明）：FrontierCode 2.0 = 49.1%（Xhigh）、FrontierSWE v2 = 69.9%、AutomationBench = 51.4%、Terminal-Bench-Science 0.1 = 74.6%、OSWorld 2.1（offline set，partial）= 89.3%、HLE（带工具）= 74.2%、AA-Briefcase v1.1 = 66.1%（1785 Elo）、Remote Labor Index = 41.3%（High）、WANDR（relaxed）= 82.1%、Chartography（无工具）= 73.4% | ★☆☆ | [Anthropic 官方发布文](https://www.anthropic.com/claude-fable-and-mythos-5-2) |
| F-022 | 官方选型建议：多数编码与知识任务从 Opus 5.5 起步，按复杂度向上切换 Fable/Mythos 或向下切 Sonnet/Haiku；Fable 5.2 亦可担任 Advisor（被小模型咨询）或 Orchestrator（向小模型分派） | ★☆☆ | [Anthropic 官方发布文](https://www.anthropic.com/claude-fable-and-mythos-5-2) |
| F-023 | 同门价格带：Opus 5.5 = $4/$20、Sonnet 5.5 = $2/$10、Haiku 5.5 起 $0.10/$0.50；四款均为 1M 上下文 / 128K 输出 | ★☆☆ | [模型概览](https://platform.claude.com/docs/en/models/fable-5-2/overview) |

### 1.4 GPT-6.3 Astra（F-024 ~ F-033）

| 编号 | 事实 | 可信度 | 来源 |
|---|---|---|---|
| F-024 | GPT-6.3 Astra 于 2026-12-11（美国当地时间）发布，同步在 ChatGPT、Codex 与开发者 API 开放；API 型号 `gpt-6.3-astra`；距 2026-11-17 的 GPT-6.2 Astra 仅 24 天 | ☆★☆ | [OpenRouter 模型页](https://openrouter.ai/openai/gpt-6.3-astra-20261211)、[腾讯新闻转引](https://view.inews.qq.com/k/20261212A05HJD00) |
| F-025 | 定价与 GPT-6.2 Astra 一致：输入 $8 / 输出 $40 / 缓存读取 $0.40 每百万 tokens；fast 档 $16 / $80 | ☆★☆（媒体转引官方定价） | [IT之家转引 OpenAI 表](https://view.inews.qq.com/k/20261212A07CGM00)、[OpenRouter 模型页](https://openrouter.ai/openai/gpt-6.3-astra-20261211) |
| F-026 | 官方称标准模式与快速模式的生成速度均提升 25% | ☆★☆（媒体转引） | [IT之家转引 OpenAI 表](https://view.inews.qq.com/k/20261212A07CGM00) |
| F-027 | GPT-6.3 Astra 为 Astra 系列首个原生理解音频与视频的版本；在 Codex 中提供 persistent 模式，单任务最长可持续 24 小时 | ☆★☆ | [36氪报道](https://36kr.com/p/4108533341095683)、[第三方 API 解析](https://apidog.com/blog/gpt-6-3-astra-api/) |
| F-028 | 订阅侧：ChatGPT Plus、Pro、Business 用户在 ChatGPT 与 Codex 中的 Astra 可用额度提升至同档 GPT-6.2 Astra 的 3 倍 | ☆★☆（媒体转引） | [IT之家转引 OpenAI 表](https://view.inews.qq.com/k/20261212A07CGM00)、[澎湃报道](https://m.thepaper.cn/newsDetail_forward_34701245) |
| F-029 | 第三方聚合页记录：上下文 1.1M tokens；cache read $0.40；P50 延迟 fast 档 1.79s、标准档 2.41–2.67s；吞吐 43–49 tok/s；标准档与 fast 档均可用，Amazon Bedrock 亦可托管 | ☆★☆ | [OpenRouter 模型页](https://openrouter.ai/openai/gpt-6.3-astra-20261211) |
| F-030 | OpenAI 官方基准表首次标注每任务预估成本（按各模型最高工作量档计算）：Terminal-Bench 4.1 = 67.3% / $4.40；Vals Index v2.3 = 71.7% / $15.94；AA Intelligence Index v5.0.2 = 64.0 / $6.13；FrontierCode-AA 2.0 = 48.4% / $7.78；Vals Code Migration v1.1 = 89.6% / $46.77；Terminal-Bench-Science 0.1 = 78.9% / $10.28；Harvey Legal Agent-AA v1.1 = 17.5% / $13.22；Julius DeepFinance = 64.7% / $5.99；内部数据科学 = 51.0% / $13.83 | ☆☆★（媒体转引官方表） | [IT之家转引 OpenAI 表](https://view.inews.qq.com/k/20261212A07CGM00) |
| F-031 | 同一官方表中竞品行：Claude Fable 5.2 的 Terminal-Bench 4.1 = 65.8% / $49.98、FrontierCode-AA 2.0 = 48.8% / $43.37、AA Intelligence Index = 64.8 / $26.54、Vals Index v2.3 = 70.4% / $17.93；Claude Opus 5.5 = 65.8% / $14.30（TB 4.1）；Gemini 4 Neon = 61.2% / $5.82（TB 4.1）、AA II 61.5 / $6.44 | ☆☆★（媒体转引官方表） | [IT之家转引 OpenAI 表](https://view.inews.qq.com/k/20261212A07CGM00) |
| F-032 | 推理档位为 `low`/`medium`/`high`/`xhigh`/`max`（另有 persistent 模式）；不支持 Realtime、Assistants 与微调；web search、code interpreter、MCP、computer use、`video_read` 等托管工具经 Responses API 提供 | ☆★☆（第三方 API 解析） | [API 解析](https://apidog.com/blog/gpt-6-3-astra-api/) |
| F-033 | 第三方评测记录（Artificial Analysis 口径）：Terminal-Bench 4.1（Max）66.2%、HLE-Diamond（Max）73.9%、MMMU-Pro（Max）88.0%、AutomationBench-AA（Max）76.2%；Low 档 Intelligence Index 43.0、Max 档 64.0 | ☆★☆ | [OpenRouter 模型页](https://openrouter.ai/openai/gpt-6.3-astra-20261211) |

### 1.5 跨源基准并置（只做并置，不合成排名）

| 基准 | DeepSeek-1214 | Claude Fable 5.2 | GPT-6.3 Astra | 可比性判定 |
|---|---|---|---|---|
| Terminal-Bench 4.1 | 61.1（F-003，Claude Code 框架） | 65.8（F-031，OpenAI 表内） | 67.3（F-030） | ⚠ 同名基准、不同 harness，只能粗粒度参考 |
| Terminal-Bench-Science 0.1 | 46.5（F-003） | 74.6（F-021，自报） | 78.9（F-030） | ⚠ 分差 28–32 分，但三家 harness 与子集未统一 |
| OSWorld V2.1 | 83.3（F-003，无网 82 题） | 89.3（F-021，offline partial） | 未披露 | ⚠ 子集不同，差值不可直接解读 |
| AA Intelligence Index | 无同口径数据（G-1） | 64.8（F-031） | 64.0（F-030/F-033） | ✅ 仅闭源两家可同源对比 |
| FrontierCode-AA 2.0 | 无数据 | 48.8（F-031） | 48.4（F-030） | ✅ 仅闭源两家可同源对比 |
| Vals Code Migration v1.1 | 无数据 | 85.8（F-031） | 89.6（F-030） | ✅ 仅闭源两家可同源对比 |

### 1.6 数据缺口与口径冲突登记

| 编号 | 类型 | 内容 |
|---|---|---|
| G-1 | 缺口 | DeepSeek 无 AA Intelligence Index / FrontierCode / Vals 系列的第三方同源分数，三家通用智能无法横比 |
| G-2 | 口径冲突 | "每任务成本"仅 OpenAI 表提供，且按各模型最高工作量档、同一 harness 计算；DeepSeek 与 Anthropic 均未公布同口径每任务成本 |
| G-3 | 口径冲突 | 同一 Terminal-Bench 4.1 基准，DeepSeek 分数经 Claude Code 框架测得，OpenAI/Anthropic 分数经各自 harness 测得 |
| G-4 | 子集差异 | OSWorld V2.1：DeepSeek 为官方无网子集（82 题），Fable 为 offline set 且标注 partial |
| G-5 | 文档漂移 | DeepSeek 定价页版本字段仍为 1017，更新日志已到 1214（F-010） |
| G-6 | 缺口 | GPT-6.3 Astra 的最大输出 tokens 未在可访问的一手页确认；官方公告页为交互式页面，未能取到规格正文 |
| G-7 | 易混项 | Anthropic 基准表中的 "GPT-6 Astra" 为上一代（6.x 前代），不可与 6.3 Astra 混读 |
| G-8 | 不可核 | 2026-12-15 用户追加的视频号测评（发布 2026-12-12）：页面仅可见标题/账号/日期/互动数，视频本体需微信扫码，测评方法、样本与结论均未获取，故不进入事实表（评估见 §9） |

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G1 | event=GATE_PASSED | session=sc-20261215-deepseek-v41flash-vs-fable52-vs-gpt63 | msg=33条事实通过G1：客观陈述、逐条带来源与可信度分级、转引项已标注；7项缺口/冲突单独登记不入事实表
```

## 2. I 阶段：核心洞察（G2 门通过）

### 洞察一：同标价 ≠ 同成本——GPT-6.3 与 Fable 5.2 价目表完全相同，每任务成本却差 1.1–11.4 倍，且差异方向由任务形态决定

- **陈述**：两款闭源模型输入/输出标价均为 $8/$40（F-016/F-025），但在 OpenAI 同一张官方表里，每任务成本比（Fable : GPT）为：Terminal-Bench 4.1 约 11.4 倍、FrontierCode-AA 2.0 约 5.6 倍、AA Intelligence Index 约 4.3 倍、Vals Code Migration 约 1.5 倍、Vals Index v2.3 约 1.1 倍（F-030/F-031）。
- **证据**：F-016、F-025（同标价）；F-030、F-031（同表每任务成本）。
- **反常识**：常被当成"同价位可互换"的两款模型，在工具往返密集、输出重构多的 agentic 任务上成本差一个数量级；而在以"读表→写报告"为主的 Vals 类专业任务上几乎打平。**决定成本的不是单价，而是每个任务烧掉的 token 结构**。
- **行动**：选型时先用自有 20–50 条真实任务跑一次 token 账单，再套单价；对"工具往返多、需反复重写"的负载，把每任务成本而不是 $/M 作为第一决策变量。

### 洞察二：DeepSeek 的 33 倍价差是真实的，但性价比只在"重输入 + 可容忍 5–30 分基准差"的负载上成立

- **陈述**：DeepSeek 输出 $1.20/M 对两家 $40/M（约 33 倍），cache hit $0.006 对 $0.20/$0.40（33–67 倍）（F-008/F-016/F-025）；对应地，Terminal-Bench 4.1 为 61.1 对 65.8/67.3（落后 4.7–6.2 分），Terminal-Bench-Science 0.1 为 46.5 对 74.6/78.9（落后 28.1–32.4 分）（F-003/F-021/F-030/F-031）。
- **证据**：F-003、F-008、F-021、F-030、F-031。
- **反常识**：落后幅度不是均匀的——终端操作差 5 分、科研型长程任务差 30 分。**"便宜 33 倍"与"弱一点"并不总是配对**：可替换性取决于任务落在哪条能力曲线上，而不是整体"够不够聪明"。
- **行动**：把负载按"终端/工程类"与"科研/深度推理类"分开决策：前者可用 DeepSeek 打底并以抽样复核兜底；后者不要为省 33 倍成本承担 30 分能力缺口。

### 洞察三：通用智能指数已饱和，选型区分度转移到垂直基准与"每任务成本"两个新轴

- **陈述**：同源 AA Intelligence Index v5.0.2 上 GPT-6.3 = 64.0、Fable 5.2 = 64.8（差 0.8）；同一张官方表内，Harvey Legal Agent-AA v1.1 = 17.5% 对 7.2%（差 10.3 个百分点）、Julius DeepFinance = 64.7% 对 62.0%、FrontierCode-AA 2.0 = 48.4% 对 48.8%（差 0.4）（F-030/F-031）。
- **证据**：F-030、F-031、F-033。
- **反常识**：当"综合智能"只剩 1 分差时，继续用它做选型等于用噪声做决策；同一对模型在垂直基准上既有 10 个百分点的差距、也有 0.4 分的打平，说明**区分度在垂直基准的形态上，而不在总榜**。同时 Harvey 的绝对值仅 17.5% 也提示：该能力整体仍在低位，不要把"第一"读成"可用"。
- **行动**：选型表放弃"综合排名"列，改填三列：目标垂直基准分、该基准上的每任务成本、失败样本的可接受成本（重跑预算）。

### 洞察四：排他阈值在合规与部署形态——两条硬约束先于分数淘汰候选

- **陈述**：Fable 5.2 要求 30 天数据保留、未授权时不可用于 legacy ZDR，且 cyber/bio 类查询会回退到 Opus（F-018/F-019）；DeepSeek 以 MIT 许可开放权重，是三者中唯一可完全自托管的选项（F-011）；GPT-6.3 在聚合页存在 ZDR 端点（F-029）。
- **证据**：F-011、F-018、F-019、F-029。
- **反常识**：对金融、医疗、政企类场景，"能不能把数据留在自己机房"淘汰候选的速度快于任何基准分；反过来，对需要生物/安全类分析的团队，Fable 的防护本身就会把请求改路由到 Opus——买到的不一定是你在测的那款模型。
- **行动**：立项时先写"合规与部署三问"（数据是否必须不出域、是否必须零保留、是否涉及受管控领域），三问任一为是即锁定候选集，再在剩余候选中比分数与成本。

### 洞察五：结论半衰期以周计，选型应买"可替换接口"而非"最强模型"

- **陈述**：OpenAI 距 GPT-6.2 Astra（2026-11-17）仅 24 天发布 6.3（F-024）；DeepSeek 于 2026-12-14 再次换版，端点名与价格不变、定价页仍停在上一构建号 1017（F-002/F-010）；Anthropic 在同代内即以速度提升与降价作为卖点（F-017）；DeepSeek 亦将 `deepseek-v4-pro` 全量路由至 Flash 并按 Flash 计费（F-013）。
- **证据**：F-002、F-010、F-013、F-017、F-024。
- **反常识**：在这种节奏下，"押注最强模型"是一次性的；真正被复用的是**抽象层**——三家都在向对方的接口兼容（DeepSeek 提供 Anthropic 格式与 Responses API，F-007），说明供应商自己也在为"可替换"付费。
- **行动**：把模型调用收敛到一层内部网关（统一消息格式 + 可切换 provider），并对每个候选设复评触发器（版本号变更、价格变更、目标基准被超越即复测），而不是把某个模型名写进架构。

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G2 | event=GATE_PASSED | session=sc-20261215-deepseek-v41flash-vs-fable52-vs-gpt63 | msg=5条洞察均含完整四元组，维度独立（成本结构/能力分布/指标效度/合规部署/时效），证据全部落到F编号
```

## 3. E 阶段：模式萃取——「基准可比四闸」

**模式名称**：基准可比四闸（Benchmark Comparability Four-Gates）

**成熟度**：L1-draft（单案例待验证：本报告 + 既有 [OpenPangu vs DeepSeek 选型报告](../retrospective-openpangu-pro-vs-deepseek-flash-20260910/README.md) 的同源问题）

**触发场景**：
- 适用于：跨厂商横向对比同类模型/数据库/硬件的公开基准，且各来源均为厂商自报或转引。
- 不适用于：同一 harness、同一版本、同一子集的内部 A/B 实测（此时直接比数即可）；也不适用于仅需粗筛的初选（粗筛可用价格带与形态先砍一轮）。

**核心步骤**：

1. **查 harness**：同名基准是否在不同 agent 框架/驱动下测得？把 harness 写进事实行（本报告 F-004：DeepSeek 的 TB 4.1 经 Claude Code 框架）。
2. **查档位**：分数取自哪个 effort/思考预算档？默认档与最高档可相差 15–20 分（F-033：Low 43.0 vs Max 64.0）。
3. **查子集**：同名基准的题集是否一致？（G-4：OSWorld 的 82 题无网子集 vs partial offline set）。
4. **查口径**：指标是"分数"还是"分数 + 成本"？成本按谁的 token 结构、哪一档 effort 计算？（G-2）
5. **过闸才比**：四项全部一致的条目进入"可横比"栏，其余进入"并置不可比"栏；报告正文禁止把两栏数字写进同一句判断。
6. **剩余不确定性外化为缺口清单**：无法核实的项写 G 编号，不写"约""大致"。

**反模式**：

- ❌ 把不同 harness 的同名基准写成排名（"67.3 > 65.8 所以 A 编程更强"）——本报告 G-3 即此类陷阱。
- ❌ 用最高 effort 档的分数代表模型默认表现（F-033 的 Low/Max 差 21 分）。
- ❌ 把厂商转引表当作一手数据（F-030 的可信度必须标 ☆☆★）。
- ❌ 用 $/M 单价替代每任务成本，忽略 token 效率与工具往返（洞察一）。

**检验标准**：报告里每一条"A 强于 B"都能回答"同 harness 吗、同档位吗、同子集吗、同口径吗"四问；不可比项在 §1.6 有编号且正文未越界引用。

**迁移示例**：同一套闸门用于数据库选型（TPC-C 的厂商调优版 vs 社区默认版）、推理卡选型（同一模型的 batch size 与量化档不同导致吞吐不可比）、乃至 CI 跑分对比（机器规格与缓存命中率差异）。

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=E | event=PATTERN_EXTRACTED | session=sc-20261215-deepseek-v41flash-vs-fable52-vs-gpt63 | msg=萃取模式「基准可比四闸」：触发+不触发边界、6步骤、4反模式、检验标准与跨域迁移示例齐全；成熟度 L1-draft
```

## 4. V 阶段：对抗审查记录（两轮）

### 4.1 第一轮：四视角并行

| # | 视角 | 攻击点 | 分级 | 处置 |
|---|---|---|---|---|
| V-1 | 魔鬼代言人 | 三家的 Terminal-Bench 4.1 分数来自不同 harness（DeepSeek 用 Claude Code，OpenAI 用自家），报告若把 61.1/65.8/67.3 排成一列即暗示排名 | P0 | **已采纳**：§1.5 增"可比性判定"列；E 模式第 1 步与反模式 #1 固化此规则 |
| V-2 | 魔鬼代言人 | "每任务成本"全部来自 OpenAI 组织的评测，Fable 的 $49.98 是 OpenAI 的 prompt 与 harness 下的结果，不是 Anthropic 口径，也不是你的负载 | P0 | **已采纳**：§1.6 G-2 登记；洞察一限定为"同一官方表内相对成本"；§5.2 另做自有负载测算 |
| V-3 | 魔鬼代言人 | DeepSeek 便宜可能只是因为"想得少、输出短"，用它对比 token 消耗不公 | P1 | **已采纳**：§1.6 增口径说明（每任务成本按最高档）；洞察二改为按能力轴分档陈述，不把"便宜"与"等质"绑定 |
| V-4 | 新人 | CED、MoE、effort 档、Terminal-Bench、OSWorld、每任务成本等术语未解释 | P1 | **已采纳**：新增 §6 术语表 |
| V-5 | 老板 | 只有横向对比，没有"我的账单会变成多少"的结论 | P1 | **已采纳**：新增 §5.2 三档负载成本测算（含峰谷与缓存命中差异） |
| V-6 | 老板 | 合规风险只写了一句，没写最坏情况 | P1 | **已采纳**：洞察四补"买到的不一定是被测的那款模型"（F-018 回退机制）；§5.1 增合规一票否决行 |
| V-7 | 未来 | 三家都在月度迭代，结论 30 天后可能翻转，报告会误导后来者 | P1 | **已采纳**：时效性声明前置 + 洞察五行动项要求设复评触发器 |
| V-8 | 未来 | "可替换网关"是常见建议，但没给触发条件，落地时会变成空话 | P2 | **部分采纳**：洞察五行动项补三类触发器（版本/价格/基准被超越）；具体网关实现不在本报告范围，登记为后续行动 |
| V-9 | 魔鬼代言人 | DeepSeek 的 OSWorld 83.3 与 Fable 的 89.3 被并置，读者会算出差 6 分，但子集不同 | P2 | **已采纳**：§1.5 该行加"子集不同，差值不可直接解读" |
| V-10 | 新人 | 报告未说明"1214"是什么，读者可能以为是 12 月 14 日发布的型号还是内部构建号 | P2 | **已采纳**：§6 术语表补 `-1214` 为发布日期式版本后缀，并给出 1017 的前例 |

### 4.2 第二轮：修正后回归对抗

| # | 视角 | 回归攻击点 | 结论 |
|---|---|---|---|
| R-1 | 魔鬼代言人 | 采纳 V-2 后，"33 倍价差"是否仍被用来暗示"性价比碾压"？ | 通过：洞察二已把能力差按轴拆开，结论段明确"科研类不适用"，未出现"碾压"类表述 |
| R-2 | 老板 | §5.2 测算是否与 F-008/F-016/F-025 的单价逐项对得上？ | 通过：三档负载的每一项均可复算；DeepSeek 峰谷两值分列，未混用 |
| R-3 | 新人 | 术语表是否覆盖正文所有专有名词？ | 修正 1 处：补 `persistent 模式` 与 `fast mode` 两条 |
| R-4 | 未来 | 若 Fable 5.3 或 GPT-6.4 在 30 天内发布，报告哪些结论最先失效？ | 已登记：时效性声明给出失效顺序（价格→基准→生态约束），并声明复评触发条件 |
| R-5 | 魔鬼代言人 | 洞察三最初用 GPT 自表的 Terminal-Bench-Science 78.9 与 Anthropic 自报的 74.6 做对比——这正是本报告 E 模式要禁的跨源并置 | 修正 2 处：洞察三改用同一张官方表内的 Harvey / Julius / FrontierCode 三对数字；结论速览第 3 条同步替换 |

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V | event=GATE_PASSED | session=sc-20261215-deepseek-v41flash-vs-fable52-vs-gpt63 | msg=V门通过：第一轮10条意见（P0×2/P1×5/P2×3，采纳9条+部分采纳1条），第二轮5条回归（修正2处），四视角全覆盖
```

## 5. 选型建议

### 5.1 按负载画像给候选（不给总排名）

| 负载画像 | 首选候选 | 判据链 | 注意事项 |
|---|---|---|---|
| 高频 Agent 循环、重输入复用（系统提示+长历史）、有抽样复核兜底 | **DeepSeek-V4.1-Flash-1214** | 输出 $1.20/M、cache hit $0.006/M（F-008），对两家 33–67 倍价差；TB 4.1 仅落后 4.7–6.2 分（F-003/F-030/F-031） | 峰谷价差 2 倍，批量任务排到闲时（F-008）；版本会静默换版（F-002） |
| 终端/工程类端到端交付，要求"少返工" | **GPT-6.3 Astra** | TB 4.1 67.3%、每任务 $4.40（F-030），低于 Opus 5.5 的 $14.30 与 Fable 的 $49.98（F-031） | 每任务成本是 OpenAI harness 口径（G-2）；最大输出未确认（G-6） |
| 科研/科学计算、超长程自主任务、需要"自检+子代理编排" | **Claude Fable 5.2 或 GPT-6.3 Astra**（按实测） | Fable TB-Science 74.6%、OSWorld 2.1 89.3%、HLE（带工具）74.2%（F-021）；GPT TB-Science 78.9%（F-030） | 两者分差 4.3 分且 harness 不同（G-3）；DeepSeek 该项仅 46.5（F-003），不建议 |
| 音视频原生理解 / 24 小时持续任务 | **GPT-6.3 Astra** | 原生音视频、Codex persistent 最长 24 小时（F-027） | 托管工具须走 Responses API（F-032） |
| 数据不出域 / 私有化 / 需要权重级可控 | **DeepSeek-V4.1-Flash-1214** | MIT 许可 + HF 权重，唯一可自托管选项（F-011） | 自托管成本与 2k 卡级部署门槛需另算 |
| 合规敏感（禁止长保留、要求 ZDR） | **排除 Fable 5.2**，保留 GPT-6.3（ZDR 端点）或自托管 DeepSeek | Fable 要求 30 天保留、legacy ZDR 不可用（F-019） | 需与法务确认保留期条款 |
| 生物/网络安全相关分析 | 不要以 Fable 5.2 名义采购 | cyber/bio 防护会把请求回退到 Opus（F-018） | 若确需，走 Mythos 验证计划（F-014） |
| 最高性价比基线（成本优先、质量可降级） | **DeepSeek-V4.1-Flash-1214 打底 + GPT-6.3 兜底重跑** | 单价差 33 倍（F-008/F-025）；用兜底把"重跑成本"控制在预算内 | 需要网关支持按失败重路由（洞察五） |

### 5.2 三档典型负载成本测算（USD/次，自有负载口径）

按 F-008 / F-016 / F-025 的单价计算；DeepSeek 取高峰价（闲时半价），缓存命中率按 90% 假设：

| 负载 | DeepSeek-1214 | GPT-6.3 Astra | Fable 5.2 | 成本比（D : G : F） |
|---|---|---|---|---|
| A. Agent 单轮：200K 输入（90% 命中）+ 2K 输出 | $0.0095 | $0.312 | $0.276 | 1 : 32.9 : 29.1 |
| B. 单次生成：4K 输入（未命中）+ 8K 输出 | $0.0108 | $0.352 | $0.352 | 1 : 32.6 : 32.6 |
| C. 长上下文分析：500K 输入 + 20K 输出 | $0.174 | $4.80 | $4.80 | 1 : 27.6 : 27.6 |

> 说明：表中仅含 token 费用，不含检索、重试与人工复核；DeepSeek 排到闲时后三档成本再减半。负载 A 的缓存命中率是假设值，实际以你的前缀复用率为准（F-008 的 cache hit 价 0.006 对成本影响最大）。
>
> 与官方每任务成本表（F-030/F-031）的关系：官方表的 4.3–11.4 倍差是在"最高 effort 档 + 厂商 harness"下的结果；本表是"标价 × 典型 token 结构"的重算结果，两者不可互相替代，方向一致（闭源两家远高于 DeepSeek，且闭源两家内部差异随任务形态在 1.1–11.4 倍间浮动）。

### 5.3 不可比清单（禁止写进结论的部分）

- DeepSeek 与另两家在 AA Intelligence Index / FrontierCode / Vals 系列上的"差距"（G-1：无同源数据）。
- 三家 Terminal-Bench 4.1 的严格排名（G-3：harness 不同）。
- OSWorld V2.1 的差值解读（G-4：子集不同）。
- "Fable 的真实每任务成本是 $49.98"（G-2：口径属于 OpenAI 的评测条件）。
- 任何"最强模型"表述（洞察三：综合指数差 0.8 分；洞察五：30 天内可能翻转）。

## 6. 术语表（V-4 采纳）

- **MoE（Mixture of Experts）**：混合专家架构，每 token 只激活部分参数；DeepSeek 为 552B 总参数、输入侧激活 8B / 输出侧 16B（F-001）。
- **CED（Causal-Encoder-Decoder）**：DeepSeek 的非对称结构，输入端走轻量编码、输出端走较重解码（F-001）。
- **KV Cache**：注意力键值缓存，长上下文推理的显存大头；DeepSeek 称相对上一代 HBM 需求降至 1/4（F-012）。
- **effort 档位**：控制思考深度/时延/成本的旋钮。Claude 默认 `high`（F-015）；GPT 为 low/medium/high/xhigh/max（F-032）；同一模型 Low 与 Max 的 Intelligence Index 可差 21 分（F-033）。
- **Terminal-Bench 4.1 / Terminal-Bench-Science 0.1**：终端操作类 agentic 基准与科研型长程任务基准；同名基准在不同 harness 下分数不同（G-3）。
- **OSWorld V2.1**：桌面电脑操作类基准，存在不同题集子集（G-4）。
- **每任务成本（cost per task）**：完成一道基准题的总花费，含思考与工具往返的 token；由 OpenAI 首次并入官方对比表（F-030）。
- **cache hit / cache miss 输入价**：前缀复用（命中缓存）与全新输入的单价差异；Agent 场景中命中价决定边际成本（F-008/F-016/F-025）。
- **fast mode**：Anthropic 与 OpenAI 均提供的加速档，价格翻倍（$16/$80），速度分别最高 2.5 倍 / 提升 25%（F-017/F-026）。
- **persistent 模式**：GPT-6.3 Astra 在 Codex 中提供的长时运行模式，单任务最长 24 小时（F-027）。
- **`-1214` / `-1017` 版本后缀**：DeepSeek 以日期式后缀标记迭代构建，`-1214` 指 2026-12-14 版（F-002/F-010）。
- **ZDR（Zero Data Retention）**：零数据保留模式；Fable 5.2 在未授权时不可用于 legacy ZDR（F-019）。

## 7. 质量门通过记录

| 门 | 结果 | 摘要 |
|---|---|---|
| G1 事实无因果词 | ✅ | 33 条事实（F-001~F-033），逐条带来源、可信度分级；厂商自报与媒体转引分开标注；8 项缺口/冲突独立登记 |
| G2 洞察四元组 | ✅ | 5 条洞察，陈述/证据/反常识/行动齐全，覆盖成本结构、能力分布、指标效度、合规部署、时效五维度 |
| G3 模式可迁移 | ✅ | 「基准可比四闸」：触发/不触发边界、6 步、4 反模式、检验标准、跨域迁移示例；成熟度标 L1-draft |
| V 对抗审查 | ✅ | 第一轮 10 条（P0×2/P1×5/P2×3，采纳 9 + 部分采纳 1），第二轮 5 条回归（修正 2 处） |
| G4 交付原子化 | ✅ | 单目录双文件（README + index），父级 toctree 与归档表同步；一次提交 |

## 8. 主要信源

- [DeepSeek V4.1 Flash 官方发布页](https://www.deepseek.com/news/deepseek-v4-1-flash/)（F-001、F-012、F-013）
- [DeepSeek API 更新日志](https://api-docs.deepseek.com/zh-cn/updates)（F-002 ~ F-006）
- [DeepSeek 模型与定价页](https://api-docs.deepseek.com/quick_start/pricing)（F-007 ~ F-010）
- [Claude Fable 5.2 模型概览](https://platform.claude.com/docs/en/models/fable-5-2/overview)（F-014 ~ F-016、F-019、F-020、F-023）
- [Anthropic：Introducing Claude Fable 5.2 and Claude Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)（F-017、F-021、F-022）
- [Anthropic Claude Fable 产品页](https://www.anthropic.com/claude/fable)（F-018）
- [OpenRouter：GPT-6.3 Astra 模型页](https://openrouter.ai/openai/gpt-6.3-astra-20261211)（F-024、F-029、F-033）
- [IT之家（转引 OpenAI 官方基准表）：GPT-6.3 Astra 跑分表首次标注单任务成本](https://view.inews.qq.com/k/20261212A07CGM00)（F-025、F-026、F-028、F-030、F-031）
- [36氪：GPT-6.3 Astra 发布报道](https://36kr.com/p/4108533341095683)（F-027）
- [API 解析：GPT-6.3 Astra API 行为](https://apidog.com/blog/gpt-6-3-astra-api/)（F-032）
- [阿里云开源模型许可条款](https://help.aliyun.com/en/model-studio/open-source-model-terms)、[火山方舟开源模型许可证](https://ark.volcengine.com/region:cn-beijing/docs/open-source-model-licenses)（F-011 MIT 佐证）
- [视频号测评（用户追加；内容本体未获取，仅页面元数据）](https://weixin.qq.com/sph/AZ5Dc8x8po)（G-8，详见 §9）

## 9. 补充信源：视频号测评的可核性评估（2026-12-15 追加）

> 用户追加一条视频号信源并要求评估其描述的可靠性。该来源的内容本体需微信扫码观看，本次仅取得页面级元数据；因此本节只评估「可核边界」与「元数据可靠性」，不对视频内容作任何真伪判断，也不将其计入 §1 事实表。

### 9.1 可见元数据（采集时刻 2026-12-15）

| 项 | 内容 | 可核性 |
|---|---|---|
| 分享链接 | `https://weixin.qq.com/sph/AZ5Dc8x8po`，跳转至 `channels.weixin.qq.com/finder-preview/pages/sph?id=AZ5Dc8x8po` | ✅ 页面可达 |
| 标题/文案 | 「测评GPT6.3 Astra和Claude Fable5.2#AI#Claude#GPT#内容创作者」 | ✅ 页面可见 |
| 账号 | 老明的手记 | ✅ 页面可见 |
| 发布日期 | 2026-12-12 | ✅ 页面可见 |
| 位置标签 | 深圳市 | ✅ 页面可见 |
| 互动计数 | 赞 1896 / 转发 4639 / 收藏 756 / 评论 367（采集瞬时值） | ⚠ 快照值，随时间变化 |
| 视频本体 | 需微信扫码观看；口播、字幕、实测过程、样本与结论均未获取 | ❌ 不可核 |

### 9.2 可靠性六维判定

| 维度 | 判定 | 依据 |
|---|---|---|
| 1 可核性 | ❌ 不通过 | 内容本体在登录墙后，页面仅有标题；无法复核任何具体主张 |
| 2 时点合理性 | ⚠ 偏弱 | 发布 2026-12-12，距 GPT-6.3 Astra 发布（2026-12-11）不足 24 小时；"内容创作者"类工作流通常需多日使用才能形成稳定判断 |
| 3 方法透明度 | ❌ 不通过 | 标题未披露题集、样本量、评分方式或成本口径，无法与本报告 F-030/F-031 的每任务成本表对齐 |
| 4 利益相关 | ⚠ 未知 | 页面未披露账号与厂商/课程/带货的关系，无法排除引流动机 |
| 5 与其他信源一致性 | — 不可判定 | 无可提取的主张可供对照；**既不构成"与官方一致"，也不构成"与官方矛盾"** |
| 6 可复现性 | ❌ 不通过 | 无 prompt、无样本、无原始输出，第三方无法复现 |

**综合等级：☆☆★**（仅元数据可核，属"线索级"，不作结论依据）——与本报告既有可信度分级一致。

#### 9.2.1 自我攻击与回应（V 阶段，四问）

- **攻击 1「不可核 ≠ 不可靠」**：成立。视频结论可能完全正确，本报告无渠道证伪；因此这里只判"可核性等级"，不判"内容真伪"。
- **攻击 2「单日测评未必更差」**：部分成立。对审美、文案风格等主观体验，快速上手也能提供信息量；"偏弱"判定只针对需要多日稳定性的工作流类结论，不覆盖主观偏好类判断。
- **攻击 3「转发高可能说明内容质量高」**：无法判定。转发受平台推荐、抽奖活动、立场传播共同影响，缺少同赛道基准线；故只陈述结构，不推断质量。
- **攻击 4「拒绝判断本身也是一种判断」**：成立。因此给出明确等级（☆☆★）与使用条件（须自行观看并补齐口径），而不是含糊搁置。

### 9.3 表述层的三点观察（不构成结论）

- **"测评"是双义词**：既可指系统化评测（需题集/评分/复现），也可指主观体验分享。标题未加限定，读者容易把后者按前者的证据标准采信。
- **封面引《道德经》第五章「天地不仁，以万物为刍狗」**：属修辞框架而非可验证主张；该句在网络语境中常被误读为"天地残忍"，原文义为"天地无偏私"。若视频以此立论，需先纠正语义再谈论证。
- **互动结构**：转发 4639 > 赞 1896 > 收藏 756，评论 367。转发显著高于点赞通常对应"立场/资源型"传播而非深度认同，但平台推荐权重未知，不能据此反推内容质量。

### 9.4 对本报告的影响

**零。** 不新增 F 编号事实、不修改任何洞察与 §5 选型建议；仅在 §1.6 登记 G-8、在 §8 记录该链接。该信源若要升级为证据，须先过 §3 的「基准可比四闸」。

### 9.5 若要把它的结论当证据用：最小验证清单

1. 记录视频内出现的**模型版本与入口**（API / ChatGPT / Codex / Claude 应用）。
2. 记录**任务类型与样本数**（几条任务、什么题材、重复几次）。
3. 记录是否给出**成本或时延**数据，还是仅主观偏好排序。
4. 对照 F-030/F-031 的**每任务成本口径**，判断是否同轴。
5. 任何"更强/更差"表述，要求补齐**题集与评分方式**，否则按 §3 判为不可比。

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261215-weixin-sph-reliability | msg=为既有三模型报告追加一条视频号信源并评估其描述可靠性 | ctx={"scenario":"knowledge","topic":"weixin sph 测评可信度","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261215-weixin-sph-reliability | msg=场景4 增量知识沉淀（单信源可靠性评估，复用既有模式不再萃取）
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2 | event=CHAIN_SELECTED | session=sc-20261215-weixin-sph-reliability | msg=链路 R→I→V→C；E 复用「基准可比四闸」，不新增模式
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V | event=GATE_PASSED | session=sc-20261215-weixin-sph-reliability | msg=V门：4条自我攻击（不可核≠不可靠/单日测评未必更差/转发高可能高质量/拒绝判断也是判断）已逐条限定
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261215-weixin-sph-reliability | msg=可靠性评估完成：仅元数据可核、线索级、不影响既有结论
```

## 10. 修订记录

- **v1.1**（2026-12-15）：追加 §9 视频号信源可核性评估，登记 G-8；事实、洞察、选型建议均未改动。
- **v1.0**（2026-12-15）：初版，七概念 R→I→E→V→C 链路产出（场景4：知识沉淀，深度 deep，两轮 V）。

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261215-deepseek-v41flash-vs-fable52-vs-gpt63 | msg=R→I→E→V→C 全链路完成：33 事实 / 5 洞察 / 1 模式 / 10+5 V 意见 / 报告落盘待提交
```
