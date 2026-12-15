---
okf_version: "0.2"
id: "hundred-x-prompt-bundle"
type: bundle
title: "100 倍提示词：用妄想目标换思考层级"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/hundred-x-prompt/index.toml"
description: "以一篇公众号文章为线索、以模型厂商官方文档为准绳的提示词方法论教程：目标量级如何抬升思考层级、四句模板各堵住哪种失败、探索/验证/实现三角分工、`/swarm` 与 Codex Ultra 的官方口径对照、六项验证清单与八条反模式；含 62 条编号事实与 20 项核验"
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
---

# 100 倍提示词：用妄想目标换思考层级

> **类型**：提示词方法论教程（公众号文章触发，逐项回厂商官方文档核验后重写）
> **触发来源**：微信公众号「数字生命卡兹克」《分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍。》，2026-12-08 07:56（北京）[F-001](references/facts.md)
> **原始主张归属**：`@poteto` 的推文「提示词应该有点妄想」，本文只引英文原句、不转述任何机构头衔[F-057](references/facts.md)[V-05](references/verification.md)
> **采集协议**：wechat-public-okf（公开文章 → OKF），事实清单见 [facts.md](references/facts.md)
> **方法论编排**：seven-concepts-cmd 场景 4（知识沉淀）R → I → E → V → C
> **核验结果**：20 项 ✅9 / ⚠️10 / ❌1（见 [verification.md](references/verification.md)）

## 一句话

这条提示词不要求模型「做得更好」，它要求模型「做到一件沿现有路径不可能做到的事」——目标被故意设到不可达，从而迫使模型放弃对现有架构的默认信任（该机制表述为本包归纳，非原文措辞，见 [M-1](references/knowledge-map.md)）。

## 先看结论：三个必须先立住的观念

| 观念 | 一句话 | 去读 |
|---|---|---|
| 妄想的是目标，不是约束 | 目标必须与五条不变量同句出现，否则模型会用降级换指标 | [02 模板拆解](concepts/02-prompt-anatomy.md) |
| 百倍量级来自「重复次数」 | 排行榜的 10000 倍来自消除 9999 次重复计算，不是让单次计算更快 | [01 目标量级](concepts/01-target-level.md) |
| 幻觉是燃料，代价在验证端 | 生成便宜、验证昂贵；换模型 + 读原始数据才构成闭环 | [04 验证协议](concepts/04-verification-protocol.md) |

## 本文概要

文章记录了一条推文在两周内扩散为一种做法的过程，并把自己定位为「大优化时代」的注脚[F-001](references/facts.md)[F-007](references/facts.md)。它的原创贡献不在那句「100 倍」，而在于把三件东西捆在一起[F-019](references/facts.md)[F-031](references/facts.md)[F-034](references/facts.md)：

1. **一个妄想目标**——把目标设到旧路径不可达；
2. **一套模型分工**——Gemini 探索、Claude 独立验证、Codex 实现；
3. **一条多 Agent 开关**——项目维度多时用 `/swarm` 并行。

方法内核的机械例子是排行榜：目标 10% 时只能想到优化 SQL，目标 100 倍时才被迫想到「每分钟算一次并缓存」，把一万次计算降到一次[F-012](references/facts.md)[F-013](references/facts.md)。作者由此抽出全文唯一被加粗的结论——**目标的量级，会改变你思考问题的层级**[F-014](references/facts.md)。

> ⚠️ **三处必读限定（先读）**
>
> 1. **所有效果数字都不可复核**。全文出现 100 倍、1500 倍、10000 倍、9 个 PR、2–3 倍等数字，但没有一处附带基线、测量方法或可访问产物[F-061](references/facts.md)。本包把数字一律降为「现象」，不作为方法有效性的证据。
> 2. **收益口径被混用**。排行榜的「10000 倍」是**计算次数**倍率，不是端到端延迟倍率；混用会系统性高估收益[V-07](references/verification.md)。本包在模板与示例中强制拆分口径。
> 3. **人物归属存在硬冲突**。关于 `@poteto` 的任职，两份来源互斥[F-059](references/facts.md)，本包不裁决、只使用账号标识[V-05](references/verification.md)；同时 `/swarm` 的官方设计动因（任务超出单会话）与文中说法（弥补模型粗心）不同[V-04](references/verification.md)。

## 文档结构

### concepts/ — 概念与流程教程

| 文档 | 回答的问题 |
|------|-----------|
| [00 这是什么](concepts/00-what-is-it.md) | 一条推文如何变成一种做法？四种用法？为什么说它是「三件套」而不是一条提示词？ |
| [01 为什么有效](concepts/01-target-level.md) | 「量级改变层级」的三步推理是什么？排行榜例子说明了什么？三个收益层次怎么分？ |
| [02 模板拆解](concepts/02-prompt-anatomy.md) | 四句话各堵住哪种失败模式？目标槽位能怎么替换？哪三种写法会写坏？ |
| [03 模型分工](concepts/03-model-portfolio.md) | 探索/验证/实现分别要什么性格？`/swarm` 的官方动因与作者说法差在哪？并行要付多少成本？ |
| [04 验证协议](concepts/04-verification-protocol.md) | 为什么「提不出方向」比幻觉更可怕？三条硬规则？六项验证清单怎么用？ |
| [05 边界与反模式](concepts/05-boundaries-and-antipatterns.md) | 什么系统不适合这套方法？八条反模式是什么？三个必须保留的怀疑？ |
| [06 迁移](concepts/06-beyond-code.md) | 哪些领域能迁移、哪些不能？「先许愿后估值」怎么落地？四类抬层提问怎么用？ |

### references/ — 信源登记与核验

| 文档 | 说明 |
|------|------|
| [source-manifest.md](references/source-manifest.md) | 9 个来源登记、四层转述链、交叉确认方式与采集边界 |
| [facts.md](references/facts.md) | F-001~F-062（页面事实 22 + 作者主张 20 + 独立核验补充 20） |
| [verification.md](references/verification.md) | 20 项 P0 核验与两处必读限定（数字不可复核 / 归属冲突） |
| [knowledge-map.md](references/knowledge-map.md) | 三层知识地图 + 5 条机制假设 + 5 条四元组洞察 + 8 条可迁移实践 |

### examples/ — 可复现示例

| 文档 | 说明 |
|------|------|
| [01 写一份可验证的 100 倍简报](examples/01-write-a-100x-brief.md) | 从「优化 20%」改写到量级目标，含五条不变量填法与六行合格检查表 |
| [02 一次独立验证的完整走法](examples/02-verification-session.md) | 先读原始数据 → 三问定向 → 四档判定 → 口径拆分 → 回传修正 |

## 五条核心洞察

来自 [knowledge-map.md](references/knowledge-map.md) 的 I 阶段产出：

1. **「100 倍」是搜索空间的扩界许可**——被改变的不是算力分配，而是模型对「沿现有路径能否到达」的判断。
2. **幻觉是燃料，代价被精确转移到验证端**——所以必须换模型验证，且验证方必须读原始数据。
3. **百倍量级来自「同一份工作被做了多少次」**——常数优化的上限是常数因子，消除重复的上限是重复次数。
4. **稀缺的不是模型能力，而是「允许自己提出非务实目标」的权限**——自我否决发生在任何 Prompt 之前，不可观测也不可审计。
5. **这类文章该取机制、该弃倍数**——倍数适合传播，机制才可复用，而传播压力恰好把可执行的那一半留在正文里。

## 主题关联

- [Anthropic 13 步 Agent 落地法](../anthropic-agent-13-steps/index.md)：同样由公众号触发、回一手核验；其「验收线先于优化存在」与本包「先出方案不改代码」是同一治理直觉的两种写法。
- [Orca Bots 教程](../orca-bots/index.md)：Agent 的**执行侧**（谁在跑、怎么授权）；本包是其**方向生成侧**（该往哪优化、怎么证伪方向）。
- [Loop Engineering 知识库](../concepts/loop-engineering-knowledge-base.md)：Harness 外层循环；本包的四句模板可视为其「验证器设计」环节的输入端。
- [AI 算力栈与推理工程教程](../ai-compute-and-inference/index.md)：本包的机制假设 M-3（重复计算）在该包的 KV Cache 章节有同构实例，可交叉验证。

## 已知边界

- **全部效果数字不可复核**：无基线、无测量方法、无仓库或提交链接[F-061](references/facts.md)；本包不含任何独立复现。
- **原始推文未直读**：X 平台需登录态，本包不绕过；`@poteto` 原句来自第三方整理[F-057](references/facts.md)。
- **人物归属冲突未裁决**：两份来源互斥[F-059](references/facts.md)，本包只使用账号标识。
- **Codex Ultra 数字为二手**：并行度与 Benchmark 数字来自第三方汇总，非官方页直读[F-053](references/facts.md)。
- **未实机验证**：examples 的系统与数字均为虚构演示，用于演示判定流程，不是实测。
- **时效**：文章发布于 2026-12-08，`stale_after` 设 2027-06-15；模型家族（Gemini 4 / Claude Fable / GPT-5.6）迭代快，涉及模型口径的章节须优先复查。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
references/index
examples/index
log
```
