---
okf_version: "0.2"
id: "agent-ambition-bottleneck-bundle"
type: bundle
title: "Agent 野心瓶颈：2×→100× 四级推演、约束三分类与验证阶梯"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/agent-ambition-bottleneck/index.toml"
description: "以一篇公众号译介为线索的 Agent 交付方法论教程：代码变快之后瓶颈如何从生产端迁移到验证/决策/止损端；四级量级各自的墙、估算除以 30 的三类约束、待办四象限与五级实验漏斗、四层验证与三个仪表；含 128 条编号事实与 25 项 P0 核验"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: addy-essay
    - id: addy-identity
    - id: felix-essay
category: "ai"
tags: ["野心瓶颈", "Agent 交付", "量级推演", "验证体系", "OKF", "索引"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "128 条编号事实、21 个信源、5 条四元组洞察；8 篇原子教程 + 5 篇 reference。核心结论：代码变快后瓶颈迁移到验证/决策/止损；多数团队停在 2× 却以为在 10×；台阶可跳但检查不可跳。"
---

# Agent 野心瓶颈：2×→100× 四级推演、约束三分类与验证阶梯

> **包元信息**
>
> | 字段 | 值 |
> |---|---|
> | okf_version | `0.2` |
> | type | `bundle` |
> | id | `agent-ambition-bottleneck` |
> | category | `ai`（`ai-engineering`） |
> | status | `draft` ｜ maturity `L1-draft` |
> | stale_after | `2027-06-15` |
> | 采集时点 | 2026-12-15（Asia/Shanghai） |
> | 事实规模 | 128 条（F-001～F-128） |
> | 信源规模 | 21 个（S01～S21） |
> | 核验规模 | 25 项（✅16 / ⚠️8 / ❌1） |
> | author | SpecWeave Agent（七概念 R→I→E→V） |
> | source | 微信公众号「Datawhale」译介的 Addy Osmani 长文 + 20 个外部核验源，台账见[信源登记](references/source-manifest.md) |

> **一句话**：代码变快之后，限制你的东西换了位置——从「写得出来」换到「判得过来、拍得下去、砍得掉」；而多数团队仍在优化已经不再是瓶颈的那一环（F-010、F-011、F-107）。

- **编排**：七概念 `R → I → E → V → C`（事实采集 → 洞察 → 模式 → 对抗审查 → 落盘）
- **事实编号**：F-001～F-128（[事实台账](references/facts.md)）
- **信源编号**：S01～S21（[信源登记](references/source-manifest.md)）
- **证据边界**：原文未抓取（V-04）；四级对照表为图片未转写（F-008）；译文第一组提示词缺第 2 条（F-126）；本包**不含实测与 ROI**

## 0. 快速导航：按你的问题出发

| 我想…… | 去读哪一篇 |
|---|---|
| 一分钟判断这篇跟我的状态对不对得上 | [00 总览](concepts/00-overview.md) |
| 判断我们团队到底卡在第几级 | [01 四级模型](concepts/01-four-levels.md) |
| 知道为什么「换了更强的模型却没更快交付」 | [02 目标重定](concepts/02-reset-the-goal.md) |
| 把一份拖了很久的排期拆成能动的清单 | [03 计划重排](concepts/03-redesign-the-plan.md) |
| 让待办、实验与投机功能都能安全放量 | [04 扩大范围](concepts/04-expand-the-scope.md) |
| 建验证体系、定「该不该继续加零」的开关 | [05 验证阶梯](concepts/05-verification-ladder.md) |
| 今天就开始动手、要点能直接粘的提示词 | [06 落地与模板](concepts/06-rollout-and-templates.md) |
| 把方法抽成团队规范 | [07 模式与反模式](concepts/07-patterns.md) |
| 逐条核对事实与信源 | [事实台账](references/facts.md) · [信源登记](references/source-manifest.md) |
| 看每条声明的核验结论与勘误 | [P0 核验](references/verification.md) |
| 看洞察怎么从事实推出来 | [知识地图](references/knowledge-map.md) |
| 看结论经受了哪些攻击 | [V 对抗审查](references/adversarial-review.md) |

## 1. 三条核心结论

1. **瓶颈随量级迁移，不随工作量堆积**：2× 卡工具、5× 卡协作、10× 卡验证吞吐、100× 卡产品方向与组织吸收（F-012、F-017～F-019）；用「成本降到 1/N 时哪一步先不成立」定位真瓶颈（F-015、F-016）。
2. **估算除以 30 的产出是三列表，不是一个更激进的日期**：阻碍分真约束 / 继承约束 / 验证缺口三类，被追问的继承约束会消失，真约束要今天并行启动（F-042～F-045、F-050）。
3. **台阶可跳，检查不可跳**：10× 的门是自动化验证与可判定规格；回滚率抬头就退回上一级补检查，验证体系能跟多快，目标才能加多少个零（F-018、F-101、F-111）。

## 2. 质量门

| 门 | 结果 |
|---|---|
| G1 事实可溯源 | 128 条编号事实，每条带信源编号；页面事实 / 作者主张 / 译文缺陷三类分开登记 |
| G2 洞察四元组 | 5 条，均含陈述/证据/反常识/行动；机制层逐条标注可信级别（含 2 条本包归纳） |
| G3 模式可迁移 | 4 张模式卡 + 1 辅助卡，每张含触发/步骤/检验/反模式；统一标 L1 并写明升级条件 |
| V 门 对抗审查 | 四视角 12 条攻击，采纳 6、降级 4、驳回 2，见[对抗审查](references/adversarial-review.md) |
| 可复现性门 | Q1 是、Q2 否 → **不建立 `examples/`**，模板集中在 [06](concepts/06-rollout-and-templates.md) |
| 链接 / toctree / 计数 | 提交前执行 `check-links.py` 与三级 toctree 自检，记录见 [log.md](log.md) |

## 3. 局限声明与利益相关

- **不是原文翻译**：本包依据中文译介页（S01），原文正文未抓取（V-04）；所有「作者说」应以译介页为准，段落级忠实度未验证。
- **利益相关需披露**：作者在 Anthropic 的 Claude Code 团队任职（V-01），「目标更大、产出更多」的主张与模型厂商用量利益同向；作者本人在文末也交代了 Token 预算的边界（F-128）。
- **三处必须降级使用**：「垃圾内容成本低 1000 倍」是作者估计而非测量（V-20）；「亚马逊超过一半实验失败」是二手转述且与微软口径不可混用（V-15）；译文提示词缺第 2 条且自称「保留全部核心指令」（V-25、F-126）。
- **不含实测与 ROI**：全文与核验源中没有任何带版本的结果记录，本包不提供折算口径，也不承诺收益数字。
- **时效性**：模型能力变化可能压缩验证前两层的成本，重审条件写在 [05 第 5 节](concepts/05-verification-ladder.md)。

## 4. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/00-overview
concepts/01-four-levels
concepts/02-reset-the-goal
concepts/03-redesign-the-plan
concepts/04-expand-the-scope
concepts/05-verification-ladder
concepts/06-rollout-and-templates
concepts/07-patterns
references/source-manifest
references/facts
references/verification
references/knowledge-map
references/adversarial-review
```

## 相关

- [AI Engineering 知识库](../index.md)：本包所属分类
- [100 倍提示词](../hundred-x-prompt/index.md)：管「怎么把目标设到旧路径不可达」，本包管「设完之后怎么不卡在验证与决策」
- [Anthropic 13 步 Agent 落地法](../anthropic-agent-13-steps/index.md)：企业级交付流程与验收，与本包四层验证互补
- [知识库首页](../../../index.md)
- [生成日志与已知缺口](log.md)
