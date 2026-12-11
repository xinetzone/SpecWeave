---
id: "anthropic-agent-13-steps-concepts-index"
type: Reference
title: "Anthropic 13 步 Agent 落地法 概念解析"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/anthropic-agent-13-steps/concepts/index.toml"
status: draft
stale_after: "2027-06-11"
source: "wechat-article"
---

# 概念解析

## 文档列表

| 文档 | 主题 |
|------|------|
| [00-what-is-the-playbook.md](00-what-is-the-playbook.md) | 五阶段 13 步全景、「原型快上生产慢」的三项周边依赖、四层转述链与读法 |
| [01-step-01-prioritize.md](01-step-01-prioritize.md) | 两道关卡、技术五问与商业五问、就绪五项、四条出路（开做／推迟／转走／待办） |
| [02-steps-02-05-discover-design.md](02-steps-02-05-discover-design.md) | ARD 七类内容、先重想流程再设计架构、平台三组件与复用原则、验收六类因素与锁定时点 |
| [03-steps-06-08-build-evals.md](03-steps-06-08-build-evals.md) | 原型四块积木、黄金数据集六条规则、评分器分层、hillclimb 四步与预算 |
| [04-steps-09-11-shadow-go-live.md](04-steps-09-11-shadow-go-live.md) | 生产六项部署动作、影子模式三类收益、上线「接近机械」的判定与两个卡点 |
| [05-steps-12-13-sustain.md](05-steps-12-13-sustain.md) | rollout 三选、复核按证据降、切换与回滚、双岗 Owner、与 SOP 双向同步 |
| [06-three-counterintuitive.md](06-three-counterintuitive.md) | 三个「反直觉」逐条核验：哪些成立、哪些是评论者框架、哪些判据被削掉 |
| [07-assets-and-fit.md](07-assets-and-fit.md) | 七项可复用资产、真实工期瓶颈、适用边界与本地落地要点 |

## 建议阅读顺序

1. **只有十分钟**：读 00 的「13 步表」+ 06 的「什么被保留、什么被丢掉」。
2. **要立项**：01 → 02，边读边填十问清单与验收页。
3. **要开工建**：02 → 03，先把评测集与 mock 通道搭起来，再写提示词。
4. **要上线**：04 → 05，把签批与运营准备当同一件事做。

```{toctree}
:hidden:
:maxdepth: 2

00-what-is-the-playbook
01-step-01-prioritize
02-steps-02-05-discover-design
03-steps-06-08-build-evals
04-steps-09-11-shadow-go-live
05-steps-12-13-sustain
06-three-counterintuitive
07-assets-and-fit
```
