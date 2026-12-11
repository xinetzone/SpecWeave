---
id: "anthropic-agent-13-steps-00-what-is-the-playbook"
type: Tutorial
title: "这套 13 步方法论是什么"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/anthropic-agent-13-steps/concepts/00-what-is-the-playbook.toml"
status: draft
stale_after: "2027-06-11"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: anthropic-official
    - id: zh-full-translation
    - id: explainx-analysis
---

# 这套 13 步方法论是什么

## 一句话定位

Anthropic 的前线部署工程师（Forward Deployed Engineering，FDE）团队在 2026-12-07 公开了一套**把一个企业 Agent 从想法推到生产**的操作手册：五个阶段、十三个步骤。它不教你怎么写 Agent，它规定了一个 Agent 在什么条件下**值得被建、可以被信、应该被留下**[F-037][F-040](../references/facts.md)。

这套方法最锋利的一句话在开篇：企业团队几天内就能做出能用的原型，但推进生产要久得多，**大部分时间花在 Agent 周边，而不是 Agent 代码本身**[F-043](../references/facts.md)。

## 五个阶段与 13 个步骤（官方编号）

| 阶段 | 步骤 | 目标 |
|---|---|---|
| 1. 优先排序用例 | 01 优先排序用例 | 判断工作是否 agent-shaped、是否值得建、组织是否就绪 |
| 2. 发现与设计 | 02 发现用例｜03 设计智能体架构｜04 设计智能体平台｜05 设计验收标准 | 厘清今天怎么做，设计架构、平台与验收标准 |
| 3. 构建、评测并在生产中验证 | 06 构建原型｜07 创建评测｜08 在评测上 hillclimb｜09 搭建生产环境｜10 生产影子模式 | 做出原型、建评测、爬坡、上生产、影子并行 |
| 4. 上线 | 11 完成上线签批 | 依据证据做 go/no-go 并签批 |
| 5. 持续运营 | 12 规划 rollout｜13 维护智能体 | 推广、按证据降复核、指定 Owner 长期度量 |

阶段与步骤的对应关系在官方阶段表中给出[F-042](../references/facts.md)。第五阶段与前四个阶段性质不同：**它一直持续到智能体退役**，而新用例在既有平台上重新从第 1 步进入循环[F-041](../references/facts.md)[F-099](../references/facts.md)。

## 为什么原型快、上生产慢

官方把这段落差拆成三项周边依赖[F-044](../references/facts.md)：

1. **读写权限**——Agent 要读写的系统得先给它开。
2. **专家时间**——SME 要花时间核对输出对不对。
3. **签字**——风控与合规要为出错后果负责，所以必须他们认可。

对应的三类「晚暴露」，几乎是每个企业项目的常见死法[F-045](../references/facts.md)：数据访问缺口、**验收标准摇摆（a moving acceptance bar）**、上线前一周才做首次安全评审。

官方由此给出一条反直觉的优先级判断：工期风险大多在「就绪清单」上，而非构建上；因此**访问申请、环境开通、安全架构评审应当在第一天就发起**，它们常依赖其他团队、往往比构建本身更久[F-054](../references/facts.md)[F-100](../references/facts.md)。

## 三个必须先立住的观念

| 观念 | 含义 | 出处 |
|---|---|---|
| **Agent 不是默认选项** | 先排除更简单解法：确定性流程写代码、预测用 ML、优化用求解器、单次摘要调一次 API | [01 优先排序用例](01-step-01-prioritize.md)（官方原文见 [F-047](../references/facts.md)、[F-049](../references/facts.md)） |
| **验收线先于优化存在** | 标准在开发前与将签批方书面约定，生产测试前锁定；标准一直动是上线延期的常见原因 | [02 发现与设计](02-steps-02-05-discover-design.md)（[F-067](../references/facts.md)、[F-068](../references/facts.md)） |
| **测过的就是真实要跑的** | 评测集冻结生产原貌，不预清洗不挑案例；影子模式只用真实业务产证据 | [03 构建与评测](03-steps-06-08-build-evals.md)、[04 影子与签核](04-steps-09-11-shadow-go-live.md) |

## 读这套方法前要知道的一件事：你在读第几层转述

本包的触发来源是一篇公众号文章，而那篇文章**按其文末「资料来源」自述**是第三手（该自述中的 L2 稿件本包未找到可核验入口，已登记 `not-collected`）。完整链条是：

```mermaid
flowchart LR
    L1["L1 一手<br/>Anthropic 官网 2026-12-07"] --> L2["L2 编译<br/>DataFunTalk 2026-12-07"]
    L2 --> L3["L3 提炼<br/>公众号文章 2026-12-09<br/>三个反直觉"]
    L3 --> L4["L4 本教程<br/>回 L1 逐条核验后重写"]
    L1 -.交叉核验.-> L4
```

本包核验了 L3 的 36 处可证伪断言：**22 处通过、10 处需加限定、4 处与 L1 不符或 L1 无此表述**[F-101](../references/facts.md)。结论很一致——

> L3 是一篇**判断准确的评论**，不是一份**可直接照做的清单**。它的四条主干（Agent 不是默认选项／验收线前置／评测贴生产／影子上线）全部站得住；但支撑这四条主干的可执行判据，在转述中被削掉了一半。

最典型的三处缺失，读本包时请特别留意：

- **商业侧五问整体消失**——L3 把第一道关卡说成「技术关五问」，而官方是技术 + 商业**十问**[F-050](../references/facts.md)[F-051](../references/facts.md)。
- **就绪关缺「数据访问」**——而这恰是评测与影子能否开工的前置[F-053](../references/facts.md)。
- **「六条评测原则」只展开了一条**——冻结输入被讲透了，另五条（比例、理由、版本、留出集、脱敏）没有出现[F-077](../references/facts.md)。

这三处都在下文按 L1 补回，并在 [verification.md](../references/verification.md) 留痕。

## 常见误判

| 误判 | 实际 |
|---|---|
| 「这是一份 Agent 开发教程」 | 它不教实现；它规定立项、验收、上线、运营的门槛[F-036](../references/facts.md) |
| 「13 步就是 13 个交付物，按顺序做完即可」 | 阶段 3 的 06~10 在实践中是重叠循环的：在影子里补评测、继续 hillclimb[F-088](../references/facts.md) |
| 「先离线调到很好，再上生产」 | 官方建议先对齐生产形状（快照 + mock MCP），再谈离线分数[F-071](../references/facts.md)[F-072](../references/facts.md) |
| 「过了验收线就不必再改」 | 门槛是上线关口，不是上限；上线后仍要持续改进[F-069](../references/facts.md) |
| 「这套方法有统一工期」 | 官方没给数字，只指出哪根杆最长；英文分析亦独立确认无 time-to-production 数字[F-100](../references/facts.md) |

## 下一步

- [01 第 1 步：两道关卡与四条出路](01-step-01-prioritize.md)——十问清单怎么问，「不做」怎么被记录
- [02 第 2~5 步：发现与设计](02-steps-02-05-discover-design.md)——ARD、架构、平台、验收六项
- [03 第 6~8 步：构建与评测](03-steps-06-08-build-evals.md)——黄金数据集六条规则、hillclimb 四步
- [04 第 9~11 步：影子与签核](04-steps-09-11-shadow-go-live.md)——生产搭建、影子模式、上线两卡点
- [05 第 12~13 步：持续运营](05-steps-12-13-sustain.md)——rollout 与维护
- [06 三个「反直觉」的成色](06-three-counterintuitive.md)——哪些成立、哪些是评论者的再组织
- [07 七项资产与适用边界](07-assets-and-fit.md)——第二个 Agent 为什么便宜
