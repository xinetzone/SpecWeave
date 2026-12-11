---
id: "ai-compute-and-inference-facts"
type: Reference
title: "AI 算力栈与推理工程教程 事实清单（Facts）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/references/facts.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: openai-docs
    - id: openai-pricing
    - id: llmapi-prices
    - id: google-cloud-tpu
    - id: google-cloud-next-26
    - id: nvidia-cosmos
---

# AI 算力栈与推理工程教程 事实清单（Facts）

> 采集协议：`wechat-public-okf` 的 R 阶段。连续 F 编号；`page_fact` = 可核验页面事实（标题、结构、参数、出处），`author_claim` = 作者判断、因果表述或评价。执行者解读不入本表，见 [knowledge-map.md](knowledge-map.md)。
> 编号区间：**F-001~F-139**（公众号登记 119 条 + 独立源核验补充 20 条）。计数口径见文末对账表。

## 一、智能的定义与两条路径（F-001~F-008）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-001 | 文章标题《智能从哪来？"具身智能" vs "物理 AI"》，发布地标注「上海」，2026-07-07，无 `Source` 标注 | page_fact | wx-01-embodied-vs-physical | 标题与文末元信息 | verified |
| F-002 | 文章把「智能 = 推理能力」称为一种傲慢的偏见，并称下棋、数学分析被习惯性视为高级智能 | author_claim | wx-01-embodied-vs-physical | 第 1–2 段 | registered |
| F-003 | 文章称 AI 最先学会的是进化史上最新的能力，学不会的是最古老的能力 | author_claim | wx-01-embodied-vs-physical | 第 6 段 | registered |
| F-004 | 文章给具身 AI（Embodied AI）的定义是：通过传感器感知、通过执行器行动，形成「感知-决策-行动」闭环，视角为第一人称 | author_claim | wx-01-embodied-vs-physical | 第 8 段 | registered |
| F-005 | 文章称具身 AI 认为智能不是被计算出来的，而是「涌现」出来的，依赖与环境持续互动、试错并承担后果 | author_claim | wx-01-embodied-vs-physical | 第 9 段 | registered |
| F-006 | 文章给物理 AI（Physical AI）的定义是：AI 对现实世界物理定律的内在理解与建模，构建符合客观规律的世界模型，视角为上帝视角 | author_claim | wx-01-embodied-vs-physical | 第 10 段 | registered |
| F-007 | 文章称物理 AI 把物理知识通过外部赋予的方式给 AI，以达成快速可用 | author_claim | wx-01-embodied-vs-physical | 第 11 段 | registered |
| F-008 | 文章称具身 AI 与物理 AI「目前处于重叠交叉关系，但会逐渐走向嵌套关系」，高级阶段物理 AI 成为具身 AI 的核心子集 | author_claim | wx-01-embodied-vs-physical | 第 13–14 段 | registered |

## 二、术语底座（F-009~F-014）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-009 | 文章给出 5 个术语：智能体 AI、大型推理模型、向量数据库、检索增强生成、模型上下文协议，并标注 `Source: ByteByteGO` | page_fact | wx-03-glossary | 全文与文末标注 | verified |
| F-010 | 文章称智能体 AI 是描述整个系统行为的 AI 系统，能解读目标、制定计划、调用工具与 API、评估结果并纠正错误 | author_claim | wx-03-glossary | 第 1 条 | registered |
| F-011 | 文章称大型推理模型会把复杂问题拆成更小问题分别推理再得答案 | author_claim | wx-03-glossary | 第 2 条 | registered |
| F-012 | 文章称向量数据库存储的向量是一组数字，用于表示文本、音频、视频的语义信息与特征 | author_claim | wx-03-glossary | 第 3 条 | registered |
| F-013 | 文章称 RAG 的相关信息通常存于向量数据库，也可通过 API、SQL 查询或混合搜索获取 | author_claim | wx-03-glossary | 第 4 条 | registered |
| F-014 | 文章称 MCP 通过 AI 应用内部的 MCP 客户端与 MCP 服务器交互，为连接外部工具提供标准化接口 | author_claim | wx-03-glossary | 第 5 条 | registered |

## 三、GPT 五代演进（F-015~F-026）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-015 | 文章把 GPT-2（2019）定位为验证 decoder-only Transformer 潜力的原型，15 亿参数，仅做下一词元预测预训练 | author_claim | wx-04-gpt-lineage | 第 1 节 | registered |
| F-016 | 文章称 GPT-3（2020）1750 亿参数，规模是 GPT-2 的 100 多倍，仍只做预训练 | author_claim | wx-04-gpt-lineage | 第 2 节 | registered |
| F-017 | 文章称 GPT-3 的规模扩展使其展现出上下文学习能力（看几个示例即可理解任务） | author_claim | wx-04-gpt-lineage | 第 2 节 | registered |
| F-018 | 文章称 GPT-4（2023）经 RLHF 微调后具备真正回答问题能力，支持图像输入，上下文最高 32K | author_claim | wx-04-gpt-lineage | 第 3 节 | registered |
| F-019 | 文章称 GPT-5（2025）是首个内置推理能力的 GPT 系列模型，先产生推理词元再输出答案，上下文 40 万 | author_claim | wx-04-gpt-lineage | 第 4 节 | registered |
| F-020 | 文章称 ChatGPT 在 GPT-5 阶段引入 Router，用于判断提示词是否需要进入思考模式 | author_claim | wx-04-gpt-lineage | 第 4 节 | registered |
| F-021 | 文章称 GPT-6（2026）上下文达 105 万 Tokens，支持异步工具调用，并提出「中途引导」（Mid-turn Steering） | author_claim | wx-04-gpt-lineage | 第 5 节 | verified |
| F-022 | OpenAI 官方称轮次中途引导通过 Responses WebSocket API 发送纠正信息，更新进入队列，不取消正在运行的工具，也不撤销已完成操作 | page_fact | openai-docs | 「在运行过程中更新指令」段 | verified |
| F-023 | OpenAI 官方称异步工具调用让模型在应用执行慢任务时继续处理其他独立工作，依赖该结果的工作须等结果返回 | page_fact | openai-docs | 「工具运行期间继续工作」段 | verified |
| F-024 | 官方价目表列出 `gpt-6-astra`、`gpt-6.1-sol`、`gpt-6.2-astra`、`gpt-6.2-sol`、`gpt-6-luna` 在列，均为 1M 级上下文档位 | page_fact | openai-pricing | Pricing 页模型行 | verified |
| F-025 | 第三方价目汇总给出各 SKU 上下文长度均为 1.1M、GPT-6 Astra 上线约 99 天、GPT-6.2 Astra 约 25 天 | page_fact | llmapi-prices | 表格 Days online / Context 列 | verified |
| F-026 | 官方文档称 GPT-6.1 Sol 上下文窗口 1,050,000 Token，最大输出 128,000，知识截止 2026-04-30 | page_fact | openai-docs | 模型卡参数行 | verified |

## 四、模型选择与价目（F-027~F-038）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-027 | 文章用一句话给出四档口径：疑难用 Astra、日常用 Sol、图文创作找 Terra、量大繁琐交给 Luna | author_claim | wx-25-gpt6-selection | 首段 | registered |
| F-028 | 文章称 GPT-6.2 Astra 的 API 价格为输入 8 美元 / 输出 40 美元（每百万 Token） | page_fact | wx-25-gpt6-selection | 第 1 节 | verified |
| F-029 | 第三方价目汇总记录 GPT-6.2 Astra：输入 $8.00、输出 $40.00、上下文 1.1M | page_fact | llmapi-prices | 表格 GPT-6.2 Astra 行 | verified |
| F-030 | 文章称 GPT-6.2 Sol 价格为输入 2 美元 / 输出 10 美元，约为 Astra 的四分之一 | page_fact | wx-25-gpt6-selection | 第 2 节 | verified |
| F-031 | 第三方价目汇总记录 GPT-6.2 Sol：输入 $2.00、输出 $10.00；GPT-6.1 Sol 同为 $2.00 / $10.00 | page_fact | llmapi-prices | 表格 Sol 行 | verified |
| F-032 | 官方文档确认 GPT-6.1 Sol 标准价：输入 $2.00 / 缓存输入 $0.10 / 缓存写入 $2.50 / 输出 $10.00（每 1M Token） | page_fact | openai-docs | 定价段 Text tokens | verified |
| F-033 | 官方文档称输入 Token 超过 272K 时，整个请求的输入与缓存费用按 2 倍计，输出按 1.5 倍计 | page_fact | openai-docs | 定价段长上下文规则 | verified |
| F-034 | 文章称 GPT-6.1 Terra 价格为输入 1 美元 / 输出 5 美元，速度为「4 个闪电」，具备视觉与电脑操作能力 | author_claim | wx-25-gpt6-selection | 第 3 节 | single-source/flagged |
| F-035 | 官方价目表在后台批处理说明中提到 GPT-6.1 Terra，确认该型号存在，但未在标准档列表中给出单价 | page_fact | openai-pricing | 后台请求折扣说明段 | verified |
| F-036 | 文章称 GPT-6 Luna 价格为输入 0.10 美元 / 输出 0.50 美元，Plus 每 5 小时可用 350–3000 条 | page_fact | wx-25-gpt6-selection | 第 4 节 | verified |
| F-037 | 第三方价目汇总记录 GPT-6 Luna：输入 $0.10、输出 $0.50 | page_fact | llmapi-prices | 表格 Luna 行 | verified |
| F-038 | 文章给开发者的路由策略：先用 Luna 处理 80% 的格式整理与基础提取，失败切 Sol，Sol 也解决不了才调 Astra | author_claim | wx-25-gpt6-selection | 高阶选择策略段 | registered |

## 五、LLM 生产线与软件栈（F-039~F-044）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-039 | 文章把 LLM 从零到生成回答分为 5 个主要阶段：数据收集与分词、Transformer 预训练、特定任务微调、优化与部署、推理与响应生成 | page_fact | wx-14-llm-pipeline | 五阶段标题 | verified |
| F-040 | 文章称微调阶段包含 SFT、RLHF 与 LoRA，并把预训练后的模型比作「懂很多但不懂规矩」的学者 | author_claim | wx-14-llm-pipeline | 第 3 阶段 | registered |
| F-041 | 文章称优化与部署阶段用量化、剪枝、知识蒸馏压缩模型，并在部署前加护栏 | author_claim | wx-14-llm-pipeline | 第 4 阶段 | registered |
| F-042 | 文章提出两条路径：生产路径（主干顺流至服务）与验证/测试路径（从推理阶段绕回微调阶段形成迭代闭环） | author_claim | wx-14-llm-pipeline | 「整体分为两条路径」段 | registered |
| F-043 | 文章称 Python 先把源码编译为字节码，再由 PVM 解释执行，并非「纯解释」；`import` 时字节码写入 `.pyc` 缓存 | author_claim | wx-17-python-runtime | 首段与第 2–3 步 | registered |
| F-044 | 文章称导入系统按项目目录、标准库（stdlib）、第三方包（site-packages）顺序查找并执行模块初始化代码 | author_claim | wx-17-python-runtime | 第 4 步 | registered |

## 六、专用芯片的物理理由（F-045~F-054）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-045 | 文章称 AI 的本质运算是「输入张量 × 权重 = 输出」的矩阵乘法 | author_claim | wx-13-why-gpu-tpu | 首段 | registered |
| F-046 | 文章给出量级对照：CPU 顺序逐条执行为秒级、GPU 线程块并行为毫秒级、TPU 脉动阵列为微秒级 | author_claim | wx-13-why-gpu-tpu | 第 1 段列表 | single-source/flagged |
| F-047 | 文章称 CPU 执行任何计算都要取指令、取数据、执行、写回，处理器与内存之间的持续传输效率不高 | author_claim | wx-13-why-gpu-tpu | 第 2 段 | registered |
| F-048 | 文章称 TPU 的每个单元把自身权重与传入数据相乘、累加进垂直流动的累加和，并把两个值传给相邻单元 | author_claim | wx-13-why-gpu-tpu | 末段 | registered |
| F-049 | 文章称 GPU 诞生于 5 个条件：交互式图形需求、严格渲染预算、早期渲染流水线依赖 CPU、吞吐型处理器设计、作为图形到通用计算的桥梁 | author_claim | wx-27-why-gpu-exists | 5 个关键点 | registered |
| F-050 | 文章给出渲染预算的算术：目标 60FPS 时，系统约有 16 毫秒生成一帧 | page_fact | wx-27-why-gpu-exists | 第 2 点 | verified |
| F-051 | 文章称一帧游戏画面可能包含数百万个三角形，每个像素还要经过纹理采样、光照计算才得到 RGB 颜色 | author_claim | wx-27-why-gpu-exists | 末段 | registered |
| F-052 | 文章称 CPU 面向通用计算，为低延迟与复杂控制流而生（分支、系统调用、中断），适合操作系统、数据库与依赖大量决策的代码 | author_claim | wx-11-cpu-gpu-tpu | CPU 段 | registered |
| F-053 | 文章称 GPU 把任务分摊到数千核心，对海量数据执行同一指令（SIMT/SIMD），适合矩阵运算、像素着色、张量操作 | author_claim | wx-11-cpu-gpu-tpu | GPU 段 | registered |
| F-054 | 文章称 TPU 架构围绕矩阵乘法设计，采用脉动阵列、编译器控制的数据流与片上缓冲区存放权重和激活值 | author_claim | wx-11-cpu-gpu-tpu | TPU 段 | registered |

## 七、GPU 内部结构（F-055~F-060）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-055 | 文章称 GPU 顶层由大量流式多处理器（SM）组成，每个 SM 是独立的小型并行计算引擎 | page_fact | wx-05-gpu-how | 第 2–3 段 | verified |
| F-056 | 文章列出 SM 内部 6 个组成部分：线程束调度器、数十个 CUDA 核心、寄存器堆、加载/存储单元、纹理单元、一级缓存 | page_fact | wx-05-gpu-how | SM 内部列表 | verified |
| F-057 | 文章称各 SM 独立运行，通过片上网络互相连通；其下为所有 SM 共享的二级缓存 | page_fact | wx-05-gpu-how | 第 7–8 段 | verified |
| F-058 | 文章称 L1 未命中时先查 L2，之后才访问全局内存；内存控制器负责对接全局内存 | page_fact | wx-05-gpu-how | 第 9 段 | verified |
| F-059 | 文章称全局内存带宽极高但访问延迟远高于片上内存 | page_fact | wx-05-gpu-how | 全局内存两特点 | verified |
| F-060 | 文章把 GPU 依赖大规模并行的理由归结为：一部分线程等内存数据时，成千上万其他线程可继续执行 | author_claim | wx-05-gpu-how | 末段 | registered |

## 八、TPU 架构与第八代双芯片（F-061~F-074）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-061 | 文章称 Google 在 Cloud Next '26 发布第八代 TPU，并首次提供两种版本：8t 面向训练、8i 面向推理 | page_fact | wx-06-tpu-arch | 开头两段 | verified |
| F-062 | 官方称 Cloud Next 2026 推出同代两款专用 TPU：用于大规模训练的 TPU 8t 与用于实时推理的 TPU 8i | page_fact | google-cloud-tpu | TPU 版本段 | verified |
| F-063 | 官方称 TPU 8t 单个 Superpod 含 9,600 颗芯片，每 Pod 算力接近上代 3 倍 | page_fact | google-cloud-tpu | TPU 8t 卡 | verified |
| F-064 | 官方称 TPU 8i 面向训练后与推理优化，性价比较上代提升 80%，服务大型 MoE 低延迟推理 | page_fact | google-cloud-tpu | TPU 8i 卡 | verified |
| F-065 | 官方称第八代已扩展为四款系统，新增 TPU 8tx（安全机密推理）与 TPU 8i Max（超长上下文、最高单机架密度），为首次同年推出四款 | page_fact | google-cloud-tpu | 首段 | verified |
| F-066 | 官方称 TPU 8t/8i/8tx/8i Max 状态均为「即将推出」，第七代 Ironwood 为「已全面推出」 | page_fact | google-cloud-tpu | 各卡状态行 | verified |
| F-067 | 文章称 8t 与 8i 虽分开设计，但共享软件栈、共用主机与冷却方案，开发者不用改代码 | author_claim | wx-06-tpu-arch | 第 1 节 | registered |
| F-068 | 文章称共同底座为 Axion ARM 主机以替代 x86、第四代液冷、以及 Pallas/MOSAIC/PyTorch/JAX/Keras 软件栈（底层 XLA） | page_fact | wx-06-tpu-arch | 第 2 节 | verified |
| F-069 | 官方称 TPU 软件栈包含 JAX、TorchTPU/PyTorch、OpenXLA、MaxText、Tunix、vLLM、SGLang | page_fact | google-cloud-tpu | 软件栈段 | verified |
| F-070 | 文章称 8t 有 5 项改进：SparseCore 卸载集合通信、TPU/MXU 重叠、原生 FP4、Virgo 扁平两层交换拓扑、经 RDMA 直连 NIC 与存储 | author_claim | wx-06-tpu-arch | 第 3 节 | registered |
| F-071 | 官方称 TPU 8t 使用 Virgo 网络横向扩展，并结合快速存储访问与 Axion 驱动的 NUMA 隔离 | page_fact | google-cloud-tpu | 「运行大规模 AI 训练」段 | verified |
| F-072 | 文章称 8i 有三项改进：片上 SRAM 增至 3 倍、Chiplet 上的 CAE 替代 4 个 SparseCore 使集合通信延迟降 5 倍、Boardfly ICI 支持最多 1152 芯片 | author_claim | wx-06-tpu-arch | 第 4 节 | registered |
| F-073 | 官方称 TPU 8i 单 Pod 可连接 1,152 颗 TPU，片上 SRAM 为上代 3 倍 | page_fact | google-cloud-next-26 | 第八代 TPU 段 | verified |
| F-074 | 官方称 TPU 8i 集成 288GB 高带宽内存与 384MB 内置 SRAM，容量较上代提升 3 倍 | page_fact | google-cloud-next-26 | 「推理引擎」段 | verified |

## 九、五种芯片架构的光谱（F-075~F-081）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-075 | 文章称五种硬件架构（CPU/GPU/TPU/NPU/LPU）在灵活性、并行能力与内存访问方式上做出根本不同的取舍 | page_fact | wx-18-five-arch | 首段 | verified |
| F-076 | 文章称 TPU 的核心计算单元是 MAC 单元网格，数据以波的形式流动，执行由编译器控制而非硬件调度 | author_claim | wx-18-five-arch | 第 3 节 | registered |
| F-077 | 文章称 NPU 围绕神经计算引擎构建，内置 MAC 阵列与片上 SRAM，使用低功耗系统内存而非 HBM，目标在个位数瓦特功耗预算内跑推理 | author_claim | wx-18-five-arch | 第 4 节 | registered |
| F-078 | 文章称 Apple Neural Engine 与 Intel 的 NPU 采用这一思路，适用于手机、可穿戴与 IoT | author_claim | wx-18-five-arch | 第 4 节 | registered |
| F-079 | 文章称 LPU 是 Groq 推出的架构，权重全部存放于片上 SRAM，片外内存移出关键路径，执行完全确定且由编译器调度 | author_claim | wx-18-five-arch | 第 5 节 | registered |
| F-080 | 文章称 LPU 的代价是单芯片容量有限，运行大型模型可能需要连接数百颗芯片，但在延迟上有优势 | author_claim | wx-18-five-arch | 第 5 节 | registered |
| F-081 | 文章称 AI 计算正从 CPU 的通用灵活性走向 LPU 的高度专用化，每步专用化都以牺牲通用性换取效率 | author_claim | wx-18-five-arch | 末段 | registered |

## 十、推理两阶段与显存经济学（F-082~F-095）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-082 | 文章称生成回答分预填充与解码两段，前者吃原始算力，后者卡在内存搬运速度上，两段瓶颈完全相反 | author_claim | wx-12-inference-guide | 第 2 段 | registered |
| F-083 | 文章称自建模型是为了延迟、稳定性和成本三件事，可用性能做到四个九，规模上来后成本可降八成 | author_claim | wx-12-inference-guide | 第 1–2 段 | registered |
| F-084 | 文章称批处理能多接请求但单用户等待更久；前缀缓存只认开头相同部分；量化提速三到五成但压狠了质量会掉 | author_claim | wx-12-inference-guide | 优化技术段 | registered |
| F-085 | 文章提到投机解码、并行与分离部署，并给出判断：产品早期用现成 API，账单高到肉疼再自建 | author_claim | wx-12-inference-guide | 末段 | registered |
| F-086 | 文章称 LLM 推理时 GPU 显存主要消耗在模型权重、KV Cache、临时计算空间三处 | page_fact | wx-20-inference-vram | 首段 | verified |
| F-087 | 文章举例 Llama 3 8B 在 BF16 精度下权重约占 16 GB | page_fact | wx-20-inference-vram | 第 1 条 | verified |
| F-088 | 文章称模型权重决定基础显存需求，KV Cache 决定能支撑多少并发与多长上下文 | author_claim | wx-20-inference-vram | 核心区别段 | registered |
| F-089 | 文章把一个请求拆为 6 段：API 服务器接收、Scheduler 排队、Prefill、采样生成、Decode Loop、停止并清理 | page_fact | wx-20-inference-vram | 「展开来看」段 | verified |
| F-090 | 文章称调度器在 GPU 内存足以容纳该请求所需 KV Cache 时，才把它加入正在运行的 Batch | page_fact | wx-20-inference-vram | 第 2 段 | verified |
| F-091 | 文章称 Prefill 会为 Prompt 中每个 Token 写入 KV Cache，同时生成 Logits 以确定第一个输出 Token | page_fact | wx-20-inference-vram | 第 3 段 | verified |
| F-092 | 文章称 Decode 每步都要重新输入上一个 Token，读取全部权重与当前请求的 KV Cache 才能产出下一个 Token | page_fact | wx-20-inference-vram | 第 5 段 | verified |
| F-093 | 文章称长上下文推理的瓶颈是 GPU 内存带宽而非只是算力；缓存随上下文长度与并发批大小线性增长 | author_claim | wx-16-kv-cache | 首段 | registered |
| F-094 | 文章给出三层优化：架构层 GQA/MLA、模型层 KV 量化/驱逐策略、系统层分页注意力/前缀缓存 | author_claim | wx-16-kv-cache | 中段 | registered |
| F-095 | 文章称 GQA 与分页注意力代价小，激进量化或驱逐可能牺牲准确性 | author_claim | wx-16-kv-cache | 末段 | registered |

## 十一、Token 流经 GPU 与观测量（F-096~F-101）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-096 | 文章称系统先把文字转成 Token，再转成数字向量送入模型，实际切分取决于模型使用的分词器 | page_fact | wx-23-token-through-gpu | 第 2 段 | verified |
| F-097 | 文章把预填充描述为：读取全部输入 Token、经多层计算得到首个回答 Token 所需信息，同时建立 KV 缓存 | page_fact | wx-23-token-through-gpu | 第 4 段 | verified |
| F-098 | 文章称图中 L1/L2/显存是简化的存储层级，并非每个 Token 都机械沿同一条固定路线流动 | page_fact | wx-23-token-through-gpu | 第 5 段 | verified |
| F-099 | 文章把 TTFT 定义为发出请求到看到第一个输出 Token 的等待时间，可能含排队、输入处理与预填充开销 | page_fact | wx-23-token-through-gpu | 末段 | verified |
| F-100 | 文章把 TPOT 定义为后续生成阶段的平均每 Token 耗时 | page_fact | wx-23-token-through-gpu | 末段 | verified |
| F-101 | 文章称前者影响「多久开始回答」，后者影响「回答出来得有多快」 | author_claim | wx-23-token-through-gpu | 末段 | registered |

## 十二、Agent 的形态与记忆（F-102~F-112）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-102 | 文章把 AI Agent 理解为 While 循环：用 LLM 选动作、执行、评估，重复到任务完成 | author_claim | wx-10-agent-arch | 首段 | registered |
| F-103 | 文章把 Agent 拆为五大模块：Brain（LLM 决策）、Memory、Tools、Agent Loop、Guardrails | page_fact | wx-10-agent-arch | 五大核心模块 | verified |
| F-104 | 文章称规划能力包含 CoT、ToT、Reflexion，把模糊任务拆成可执行步骤 | author_claim | wx-10-agent-arch | 第 1 模块 | registered |
| F-105 | 文章把工具调用流程描述为：LLM 输出函数调用 {name, args} → dispatch 分发执行 → 返回 observation | page_fact | wx-10-agent-arch | 第 3 模块 | verified |
| F-106 | 文章称 Guardrails 对每个 action 做三道校验（validate 合法性、scope 范围、budget 预算），不通过直接 reject | page_fact | wx-10-agent-arch | 第 5 模块 | verified |
| F-107 | 文章称 Agent 循环为 Perceive → LLM 规划 → Act → Observe，终止条件为输出最终答案或受最大迭代次数与 token 预算控制 | page_fact | wx-10-agent-arch | 第 4 模块 | verified |
| F-108 | 文章把短期记忆定义为上下文窗口（工作台），长期记忆定义为模型外部存储（数据库或文件），可跨会话保存 | page_fact | wx-26-agent-memory | 首两段 | verified |
| F-109 | 文章把长期记忆分为情景记忆、语义记忆、程序性记忆，并举例「订单周二发货」「客户偏好短信通知」「两次尝试失败后升级处理」 | page_fact | wx-26-agent-memory | 长期记忆段 | verified |
| F-110 | 文章强调长期记忆不会自动等于模型当前知道的内容，相关记录须先被检索并放进上下文才能在本次调用中使用 | author_claim | wx-26-agent-memory | 末段 | registered |
| F-111 | 文章称 Coding Agent 在 Validate 后设 Approve（HITL 人在回路）卡点，复杂或危险操作需人工审批，通过继续、不通过打回 | page_fact | wx-22-coding-agent | 第 6 步 | verified |
| F-112 | 文章称 Curate 会对工具执行后的巨大输出做裁剪，只保留对当前上下文最重要的部分，再与 Recent History 一起进入下一轮提示词组装 | page_fact | wx-22-coding-agent | 第 8–9 步 | verified |

## 十三、上下文装配的九层（F-113~F-120）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-113 | 文章称 Claude Code 每次调用模型前从 9 个不同来源组装上下文窗口，并用「汉堡」比喻逐层叠加 | page_fact | wx-07-claude-code-burger | 首两段 | verified |
| F-114 | 第 1 层系统提示定义 Claude 的角色、行为与语气，是整套装配的基础 | page_fact | wx-07-claude-code-burger | 第 1 层 | verified |
| F-115 | 第 2 层环境信息含 Git 状态、分支信息与当前日期，通过 `getSystemContext()` 拉取注入 | page_fact | wx-07-claude-code-burger | 第 2 层 | verified |
| F-116 | 第 3 层 CLAUDE.md 分四个层级：受管 → 用户 → 项目 → 本地；纯文本 Markdown，可读可编辑可入版本控制 | page_fact | wx-07-claude-code-burger | 第 3 层 | verified |
| F-117 | 第 4 层自动记忆为异步预取的记忆条目，由 LLM 扫描记忆文件头部、按需浮现最多 5 个相关文件 | page_fact | wx-07-claude-code-burger | 第 4 层 | verified |
| F-118 | 第 5 层路径范围规则为带条件的规则，在 Agent 读取文件时按需懒加载；作者自注为原意直译、底层加载行为可能不同 | page_fact | wx-07-claude-code-burger | 第 5 层 | verified |
| F-119 | 第 7 层工具元数据含技能描述、MCP 工具名称与延迟加载的工具定义 | page_fact | wx-07-claude-code-burger | 第 7 层 | verified |
| F-120 | 第 9 层压缩摘要：历史过长时较旧片段被模型生成的摘要替换 | page_fact | wx-07-claude-code-burger | 第 9 层 | verified |

## 十四、图像生成的两条路线（F-121~F-124）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-121 | 文章称现代图像生成主要有两种方式：自回归与扩散 | page_fact | wx-08-image-gen | 首段 | verified |
| F-122 | 自回归把图像切成 token，训练时最小化图像 token 的下一 token 预测损失，生成时一次预测一个 token | page_fact | wx-08-image-gen | 自回归段 | verified |
| F-123 | 扩散从纯噪声开始迭代去噪；训练时对真实图像加噪并让模型预测这些噪声 | page_fact | wx-08-image-gen | 扩散段 | verified |
| F-124 | 文章比喻：自回归像一笔一画按序画狗，扩散像从粗略草图逐步添加细节 | author_claim | wx-08-image-gen | 比喻段 | registered |

## 十五、NVIDIA 的开放模型策略（F-125~F-130）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-125 | 文章称 NVIDIA 是全球最大的开放 AI 模型发布方，模型分三条线：推理模型、世界模型、医疗与气候等专用模型 | author_claim | wx-09-nvidia-open-models | 第 1–3 段 | registered |
| F-126 | 文章称推理线为 Nemotron 家族，从 2023 首代、2024 年 3400 亿参数、2025 混合架构演进到 Nemotron 3（Nano/Super/Ultra） | author_claim | wx-09-nvidia-open-models | 符号一端 | single-source/flagged |
| F-127 | 文章称物理世界一端为 Cosmos，不预测下一个词而预测世界的下一个状态，2026 年统一为全模态 Cosmos 3 并有 Edge 版；GR00T 以 Cosmos 为推理骨干 | author_claim | wx-09-nvidia-open-models | 物理世界一端 | single-source/flagged |
| F-128 | 文章列出专用线：自动驾驶 Alpamayo、药物发现 BioNeMo、量子计算 Ising、天气气候 Earth-2 | author_claim | wx-09-nvidia-open-models | 末段 | registered |
| F-129 | 文章称其技术信条是「最快的模型就是最聪明的模型」：Mamba 层为主体 + 少量注意力 + MoE，且直接用 4 比特 NVFP4 预训练，因 Blackwell 原生为 4 比特而建 | author_claim | wx-09-nvidia-open-models | 技术段 | registered |
| F-130 | 文章称只放出权重不算开放，须连数据集、强化学习环境与训练配方一起发布；商业上形成「免费开放—生态构建—需求拉动」飞轮 | author_claim | wx-09-nvidia-open-models | 开放性与商业段 | registered |

## 十六、Agent 的定义、特征与类型（F-131~F-134）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-131 | 文章把 AI Agent 定义为能与环境交互、收集数据并利用这些数据实现预设目标的软件程序，能选择最合适的行动 | author_claim | wx-19-what-is-agent | 首段 | registered |
| F-132 | 文章列 Agent 五个特征：可自主行动、有记忆、感知并处理环境信息、可使用工具、可与其他智能体或人协作 | page_fact | wx-19-what-is-agent | 特征列表 | verified |
| F-133 | 文章列五种类型：学习型、简单反射型、基于模型的反射型、基于目标的、基于效用的 | page_fact | wx-19-what-is-agent | 类型段 | verified |
| F-134 | 文章列三种系统架构：单智能体、多智能体（协作或竞争）、人机协作 | page_fact | wx-19-what-is-agent | 架构段 | verified |

## 十七、视觉接入的三步（F-135~F-139）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|---------|--------|
| F-135 | 图像通常被切成多个图像块（Patch），每块转换成嵌入向量；Patch 只是输入单位，可能含半个物体或跨越多个物体 | page_fact | wx-21-vlm | 第 2–3 段 | verified |
| F-136 | 视觉编码器通过注意力机制结合各块信息，并利用位置信息理解空间布局，形成形状/纹理/内容特征表示 | page_fact | wx-21-vlm | 第 4 段 | verified |
| F-137 | 连接器或投影层负责调整维度、学习映射，使视觉特征可被语言模型利用；它并非把每个图像向量翻译成一个词 | page_fact | wx-21-vlm | 第 5 段 | verified |
| F-138 | 部分架构把视觉向量与文本向量组成共享输入序列，也有架构用交叉注意力连接两种信息，无须先生成完整图片描述 | page_fact | wx-21-vlm | 第 6 段 | verified |
| F-139 | 图像宽高都翻倍时块数变四倍，但总计算量未必恰好四倍；图片文件大小不能直接代表推理成本，更高分辨率也不保证计数与空间判断正确 | author_claim | wx-21-vlm | 末三段 | registered |

---

## 计数对账表

| 统计口径 | 条数 | 说明 |
|---|---|---|
| `page_fact` | 72 | 页面事实：标题、结构、参数、价目、流程步骤 |
| `author_claim` | 67 | 作者判断、因果表述、量级类比 |
| **合计** | **139** | F-001~F-139，连续无缺号，覆盖全部 24 篇可读文章 |
| 其中「公众号登记」 | 119 | `source_id` 以 `wx-` 开头，去重 **24 个**公众号来源 |
| 其中「独立源核验补充」 | 20 | `openai-*` / `llmapi-prices` / `google-*` / `nvidia-*` |
| `verified`（有独立源或页面自身可核） | 73 | 见 [verification.md](verification.md) |
| `single-source/flagged` | 4 | F-034（Terra 单价）、F-046（秒/毫秒/微秒量级）、F-126（Nemotron 3 三档）、F-127（Cosmos 3 Edge 参数量） |
| `registered`（仅登记未交叉核验） | 62 | 多为作者观点，不作事实引用 |
