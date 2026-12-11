---
id: "ai-compute-and-inference-source-manifest"
type: Reference
title: "AI 算力栈与推理工程教程 信源登记（Source Manifest）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/references/source-manifest.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
sources:
    - id: wechat-album
    - id: wechat-article
    - id: openai-docs
    - id: openai-pricing
    - id: google-cloud-tpu
    - id: nvidia-community
---

# AI 算力栈与推理工程教程 信源登记（Source Manifest）

> 采集协议：`wechat-public-okf`（公开文章 → OKF）。采集会话 `sc-20261211-ai-compute-wiki`。

## 一、采集入口与所有权信号

| 项 | 值 |
|---|---|
| 采集入口 | 公众号专辑页 `https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzkxMzIyMTcwNw==&action=getalbum&album_id=4593684998356140036` |
| 账号名 | 屁屁好看走得快（页面简介："Mind, Technology, Reading, Psychology."） |
| 账号标识 | `__biz=MzkxMzIyMTcwNw==` |
| 专辑标识 | `album_id=4593684998356140036`，专辑标签「科技&心智」 |
| 发现渠道 | 用户提供的专辑 URL（含 `scenenote` 指向单篇 `mid=2247485429`，即本包第 25 篇） |
| 页内所有权信号 | 每篇文末含「喜欢作者」「摸摸狗头，万事不愁！」「收录于 科技&心智」「上海 / 意大利」定位、「作者提示: 个人观点，仅供参考」；部分篇目标注 `Source: ByteByteGO` 或附「原文」跳转 |
| 访问时间 | 2026-12-11 10:42–11:30 GMT+8 |
| 访问级别 | 无需登录、无邀请码、无 CAPTCHA 通过；账号页发布地显示「上海」「意大利」两处，属公开个人公众号 |

## 二、公网闸门判定

- 专辑列表经公开 JSON 接口 `action=getalbum&f=json` 分页取得，共 **27 条**，`continue_flag` 两页后归 0，无第三页。
- 27 条中 **24 条**正文可读并已登记；**3 条**在渲染后返回明确失败信号，已按失败清单登记，未做任何内容推测。
- 未保存任何文章全文镜像到本包；`concepts/` 为改写与抽象，事实层只保留短句断言与定位。

## 三、公众号来源清单（24 条可读）

| source_id | 序号 | 标题 | 发布（GMT+8） | 可访问性 | 备注 |
|---|---|---|---|---|---|
| `wx-01-embodied-vs-physical` | 01 | 智能从哪来？"具身智能" vs "物理 AI" | 2026-07-07 | 可读 | 观点长文，1 张配图，无 `Source` 标注 |
| `wx-03-glossary` | 03 | 常用 AI 术语扫盲 | 2026-11-18 11:00 | 可读 | 5 个术语，标 `Source: ByteByteGO` |
| `wx-04-gpt-lineage` | 04 | GPT-2 到 GPT-6：发生了哪些变化？ | 2026-11-18 15:01 | 可读 | 五代参数与能力，标 `Source: ByteByteGO` |
| `wx-05-gpu-how` | 05 | GPU 的工作原理 | 2026-11-19 21:26 | 可读 | SM 内部构成 |
| `wx-06-tpu-arch` | 06 | Google TPU 的架构 | 2026-11-21 14:24 | 可读 | TPU 8t / 8i 双版本 |
| `wx-07-claude-code-burger` | 07 | Claude Code是☝️个汉堡 | 2026-11-23 18:30 | 可读 | 9 层上下文来源 |
| `wx-08-image-gen` | 08 | AI 如何生成图像 | 2026-11-23 18:50 | 可读 | 自回归 vs 扩散 |
| `wx-09-nvidia-open-models` | 09 | 英伟达不只卖GPU，也开发AI模型 | 2026-11-24 21:34 | 可读 | 三条模型线、开放策略；附「原文」 |
| `wx-10-agent-arch` | 10 | AI Agent 的架构 | 2026-11-25 15:59 | 可读 | 五模块 + 数据流 |
| `wx-11-cpu-gpu-tpu` | 11 | CPU、GPU、TPU 对比 | 2026-11-26 12:00 | 可读 | 三种架构定位 |
| `wx-12-inference-guide` | 12 | AI 推理工程指南 | 2026-11-27 14:16 | 可读 | 自建 vs API 判断；附「原文」 |
| `wx-13-why-gpu-tpu` | 13 | 为什么AI需要GPU、TPU | 2026-11-27 18:00 | 可读 | 量级对照（秒/毫秒/微秒） |
| `wx-14-llm-pipeline` | 14 | LLM 是如何工作的 | 2026-11-30 18:00 | 可读 | 五阶段 + 两条路径 |
| `wx-16-kv-cache` | 16 | 为什么LLM推理吃内存 | 2026-12-01 12:00 | 可读 | KV Cache 三层优化 |
| `wx-17-python-runtime` | 17 | Python 是如何运行的 | 2026-12-03 13:34 | 可读 | CPython 链路 |
| `wx-18-five-arch` | 18 | CPU、GPU、TPU、NPU、LPU | 2026-12-03 18:00 | 可读 | 五种架构取舍 |
| `wx-19-what-is-agent` | 19 | 什么是 AI Agent | 2026-12-03 18:00 | 可读 | 特征、类型、三种架构 |
| `wx-20-inference-vram` | 20 | LLM推理过程的GPU消耗 | 2026-12-04 11:59 | 可读 | 显存三块 + 请求六阶段 |
| `wx-21-vlm` | 21 | LLM 如何"看懂"图片 | 2026-12-04 17:53 | 可读 | patch / encoder / projection |
| `wx-22-coding-agent` | 22 | Coding Agent 的工作机制 | 2026-12-09 12:08 | 可读 | Harness 迭代、HITL、CodeBurn 数据 |
| `wx-23-token-through-gpu` | 23 | 一个Token是如何流经GPU的？ | 2026-12-09 18:00 | 可读 | prefill/decode、TTFT/TPOT |
| `wx-25-gpt6-selection` | 25 | 如何选择 GPT-6 模型 | 2026-12-09 18:00 | 可读 | 四档模型与价格；用户 URL 的 `scenenote` 指向本篇 |
| `wx-26-agent-memory` | 26 | Agent 的短期、长期记忆 | 2026-12-10 12:00 | 可读 | 上下文窗口 vs 外部存储 |
| `wx-27-why-gpu-exists` | 27 | 为什么制造 GPU？ | 2026-12-10 18:00 | 可读 | 图形需求驱动的诞生史 |

## 四、失败清单（3 条，`not-collected`）

| 序号 | 标题 | 失败信号（原样记录） | 重试边界 | 下一步允许动作 |
|---|---|---|---|---|
| 02 | AI Agent 之战——从聊天到生态入口 | 渲染后页面正文为「该内容已被发布者删除」 | 3 次重试 + 裸链（去 `sn`/`chksm`）均同结果 | 不采集、不推测标题外内容；若作者恢复则补登记 |
| 15 | Claude 是如何写诗的 | 「根据作者隐私设置，无法查看该内容」 | 3 次重试均同结果 | 同上；不使用搜索摘要补齐 |
| 24 | 8 种专为 AI 设计的芯片 | 「根据作者隐私设置，无法查看该内容」 | 3 次重试均同结果 | 同上；`wx-18` 已覆盖五种架构，本篇缺口不阻断主线 |

> 采集覆盖口径：**"全部"= 执行时点经上述公开入口发现并验证的 27 条**，其中 24 条入事实层。3 条缺口不做任何内容推断，涉及主题的教程段落不加引用。

## 五、独立核验来源（公众号之外）

| source_id | 用途 | URL |
|---|---|---|
| `openai-docs` | GPT-6 系列能力（异步工具调用、中途引导、计算机使用） | `https://openai.com/zh-Hans-CN/index/practical-guide-building-gpt-6/` |
| `openai-pricing` | GPT-6 系列 API 标准价目表 | `https://platform.openai.com/docs/pricing` |
| `llmapi-prices` | GPT-6 各 SKU 输入/输出单价与上下文长度的第三方汇总 | `https://llmapiprices.xyz/en/provider/openai` |
| `openai-sol-doc` | GPT-6.1 Sol 定价、上下文与长上下文加价规则 | `https://developers.openai.com/api/docs/models/gpt-6.1-sol` |
| `google-cloud-tpu` | 第八代 TPU 四款系统与「即将推出」状态 | `https://cloud.google.com/tpu` |
| `google-cloud-next-26` | Cloud Next '26 双芯片发布口径（8t/8i 规格） | `https://gcp.infoq.cn/Details/2168.html` |
| `nvidia-cosmos` | Cosmos 3 / GR00T N1.7 的开放模型事实 | `https://ai-opensource.com/zh/news/cosmos-3-released` |

## 六、停步规则

1. 遇登录墙、CAPTCHA、邀请码、限流循环即停，登记 `not-collected`，不绕过。
2. 不依据搜索摘要补写未采集篇目。
3. 公众号作者的因果表述一律记 `author_claim`，不升级为研究事实。
4. 价格、型号、代次类信息在 `stale_after`（2027-03-11）前必须复核。
