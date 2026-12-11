---
okf_version: "0.2"
id: "anthropic-agent-13-steps-bundle"
type: bundle
title: "Anthropic 13 步 Agent 落地法"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/anthropic-agent-13-steps/index.toml"
description: "Anthropic FDE 团队 2026-12-07 公开的企业 Agent 落地手册教程：五阶段 13 步、两道关卡十条判据、验收六类因素、黄金数据集六条规则、hillclimb 四步、影子模式与上线签核；含 108 条编号事实与 36 项核验"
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

# Anthropic 13 步 Agent 落地法

> **类型**：企业方法论教程（公众号文章触发，回一手核验后重写）
> **一手信源**：Anthropic 官网《How Anthropic's engineers turn ideas into AI agents》，2026-12-07，Notes from the Field 系列[F-037](references/facts.md)
> **触发来源**：微信公众号「数梦空间」《Anthropic的13步Agent落地法：三个反直觉的工程智慧》，2026-12-09[F-001](references/facts.md)
> **采集协议**：wechat-public-okf（公开文章 → OKF），事实清单见 [facts.md](references/facts.md)
> **方法论编排**：seven-concepts-cmd 场景 4（知识沉淀）R → I → E → V → C
> **核验结果**：36 项 ✅ 22 / ⚠️ 10 / ❌ 4（见 [verification.md](references/verification.md)）

## 一句话

这套方法不教你怎么写 Agent，它规定 Agent 凭什么**值得被建、可以被信、应该被留下**。而它的可执行部分不是态度，是四张清单：**十问判据、六类验收标准、六条评测规则、四张签字与回滚条件**。

## 先看结论：三个必须先立住的观念

| 观念 | 一句话 | 去读 |
|---|---|---|
| Agent 不是默认选项 | 先排除确定性代码、ML、求解器、一次 API；写完规则才发现「本来不必做」是最常见的失败 | [01 第 1 步](concepts/01-step-01-prioritize.md) |
| 验收线先于优化存在 | 标准在开发前书面约定、生产测试前锁定；标准一直动是上线延期的常见原因 | [02 第 5 步](concepts/02-steps-02-05-discover-design.md) |
| 测过的就是真实要跑的 | 评测集冻结生产原貌，影子模式只用真实业务产证据 | [03 评测](concepts/03-steps-06-08-build-evals.md)、[04 影子](concepts/04-steps-09-11-shadow-go-live.md) |

## 本文概要

13 步分五阶段：**优先排序用例（01）→ 发现与设计（02~05）→ 构建、评测与生产验证（06~10）→ 上线签批（11）→ 持续运营（12~13）**[F-041][F-042](references/facts.md)。第五阶段一直持续到智能体退役，而新用例在既有平台上重新从第 1 步进入循环。

官方给出的核心落差判断：原型几天可成，上生产慢得多，**大部分时间花在 Agent 周边**——系统读写权限、SME 核对输出的时间、风控合规的签字[F-043][F-044](references/facts.md)。因此真正的关键路径不是开发，而是**三张排队票**；官方建议第一天就发起访问申请、环境开通与安全架构评审[F-054](references/facts.md)。

> ⚠️ **三处必读限定（先读）**
>
> 1. **触发本教程的公众号文章是第三手**（官方 → DataFunTalk 编译 → 公众号提炼），其四条主干判断全部通过核验，但**支撑它们的判据被削掉了一半**：商业侧五问整体缺失、就绪清单缺「数据访问」、「六条评测原则」只展开一条[F-108](references/facts.md)[V-09](references/verification.md)。本教程按一手口径补回并逐处标注。
> 2. **三个「反直觉」与三条「底线」是评论者的再组织框架**，官方原文无此表述[V-33](references/verification.md)[V-34](references/verification.md)。可作导读记忆钩子，不可当作 Anthropic 的方法论结构引用。
> 3. **一手原文未能直读**（环境拦截直连），其内容由三份独立转述交叉确认；凡三份未同时覆盖者本包不写，并登记为偏差项[F-105](references/facts.md)。

## 文档结构

### concepts/ — 概念与步骤教程

| 文档 | 回答的问题 |
|------|-----------|
| [00 这套方法论是什么](concepts/00-what-is-the-playbook.md) | 五阶段 13 步分别做什么？为什么原型快、上生产慢？你在读第几层转述？ |
| [01 第 1 步：两道关卡与四条出路](concepts/01-step-01-prioritize.md) | 「该不该建」「能不能开工」怎么问？十条判据是哪十条？未通过的去哪？ |
| [02 第 2~5 步：发现与设计](concepts/02-steps-02-05-discover-design.md) | ARD 写什么？为什么先重想流程再设计 Agent？平台怎么分组与复用？验收六类是什么？ |
| [03 第 6~8 步：构建与评测](concepts/03-steps-06-08-build-evals.md) | 黄金数据集为什么「不洗干净」？六条规则是什么？hillclimb 四步怎么走？ |
| [04 第 9~11 步：影子与签核](concepts/04-steps-09-11-shadow-go-live.md) | 生产环境六项动作？影子模式产出什么离线拿不到的证据？签批为什么能做成机械判定？ |
| [05 第 12~13 步：持续运营](concepts/05-steps-12-13-sustain.md) | 复核比例按什么降？双岗 Owner 管什么？模型升级怎么变成例行变更？ |
| [06 三个「反直觉」的成色](concepts/06-three-counterintuitive.md) | 哪三条成立、哪三条是评论者加的？转述中稳定丢掉的是什么？ |
| [07 七项资产与适用边界](concepts/07-assets-and-fit.md) | 第二个 Agent 为什么便宜？真实工期瓶颈在哪？什么场景不该用这套方法？ |

### references/ — 信源登记与核验

| 文档 | 说明 |
|------|------|
| [source-manifest.md](references/source-manifest.md) | 7 个来源登记、四层转述链、交叉确认方式与采集边界 |
| [facts.md](references/facts.md) | F-001~F-108（L3 断言 36 + L1 核验补充 64 + 转述链与图表 8） |
| [verification.md](references/verification.md) | 36 项核验与「判据缺失清单」：哪些结论成立、哪些判据被传丢 |
| [knowledge-map.md](references/knowledge-map.md) | 三层知识地图 + 6 条机制假设 + 6 条四元组洞察 + 9 条可迁移实践 |

### examples/ — 可复现示例

| 文档 | 说明 |
|------|------|
| [01 给候选用例过关](examples/01-screen-a-use-case.md) | 从用例描述到四条出路之一，附可回填的六项待办 |
| [02 写一页可签字的验收标准](examples/02-write-acceptance-page.md) | 六类因素的填法、三个时间点、三个签字角色与常见写坏方式 |

## 六条核心洞察

来自 [knowledge-map.md](references/knowledge-map.md) 的 I 阶段产出：

1. **瓶颈不在写 Agent，在三张排队票**——权限、专家时间、签字不随代码进度推进，所以不能用开发进度管项目。
2. **「Agent 不是默认选项」需要流程支撑**——没有四桶分流，「排除」就会退化成随手否掉。
3. **验收线前置是治理决策**——它把审批者的风险从「结果」转移到「约定」，因此必须在开工前签。
4. **「不洗干净」的真实含义是消灭离线与线上的落差**——不是放弃治理；留出集与版本锁恰恰说明官方要的是「乱输入、严版本」。
5. **影子模式是证据生产装置**——它不发布任何东西，只产出成本、延迟、集成故障与真实分布四类离线测不到的量。
6. **第二个 Agent 便宜是因为第一个买了平台**——七项资产中五项可复用，所以首个用例的验收应含「平台可复用性」。

## 主题关联

- [dsh-context 教程](../dsh-context/index.md)：同类公众号转述 → 一手核验的产物，可作为本包采集协议的参照。
- [Orca Bots 教程](../orca-bots/index.md)：Agent 工具链的**执行侧**（谁在跑、在哪跑、怎么授权）；本包是其**治理侧**（该不该建、能不能签、何时降复核）。两者可组合成「建—跑—管」三角。
- [Loop Engineering 知识库](../concepts/loop-engineering-knowledge-base.md)：Harness 外层执行机制；本包的 hillclimb 与影子模式是其在交付流程上的对应物。

## 已知边界

- **一手原文未直读**：官方页直接抓取被环境拦截，采用三份独立转述交叉确认；未同时覆盖的细节不写。
- **未实机验证**：全包为信源与判据层核验，不含实测准确率、成本或工期；examples 的场景为虚构演示。
- **无效果数字可用**：官方明示主张基于自身客户经验、未被独立测量，英文分析亦确认无基准与时间数字[F-105](references/facts.md)。
- **厂商中立性**：文档出自售卖 Claude Managed Agents 等产品的厂商，托管选型建议须按自身合规与成本重算。
- **时效**：方法论发布于 2026-12-07，`stale_after` 设 2027-06-11；若官方修订阶段或步骤，须重跑核验。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
references/index
examples/index
log
```
