---
okf_version: "0.2"
id: "game-anything-04-human-agent-shared-env"
type: Concept
title: "04 人机共用环境：同一套模拟，两个通道"
description: "把游戏同时变成玩家界面与 agent 训练环境的四件套契约（状态/动作/终止/种子）、双通道实现、训练与评测分离、四档基线与学习曲线的读法；含 3 个环境 CLI 的用途与误用。"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "github-readme"
sources:
    - id: github-readme
    - id: github-repo-meta
category: "tech"
tags: [RL环境, 人机共用, Gymnasium, held-out, baseline, OKF]
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "procedural"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "同一模拟双通道：浏览器与无头训练共用规则；契约四件套写入 ga.json；训练/留出分离，配 random→greedy→Q-learning→PPO 四档基线；用 arena/window/runcard 读结果，不把训练曲线当教学效果。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/game-anything-wiki/concepts/04-human-agent-shared-env.toml"
---

# 04 人机共用环境：同一套模拟，两个通道

> 事实依据：[F-031](../references/facts.md)～[F-038](../references/facts.md)。本节讲的是**项目已实现的契约**，不是通用 RL 教程。

## 1. 一句话机制

浏览器里玩家点的那套规则，和无头训练里 agent 调用的那套规则，是**同一份模拟**（[F-031](../references/facts.md)）。

```text
        ┌─────────────── 同一份游戏规则（ga.json 声明）───────────────┐
玩家 ──►│  浏览器渲染 + 输入  │  reset(seed, split) / step(action)  │◄── agent
        └────────────────────────────────────────────────────────────┘
                     ↓ 同一套终止判定与奖励
           qa/verification.json（第六检）+ 平台目录 / GameHub
```

**为什么必须同一份**：两套实现一定发散——给玩家做的版本会加动画、容错、跳过；给训练做的版本要求确定性与终止判定。一旦分成两套，「agent 学会了」和「玩家玩的是这个吗」就成了两个无法对账的问题（[I-4](../references/knowledge-map.md)）。

## 2. 契约四件套

| # | 要素 | 在哪声明 | 判定标准 | 缺失后果 |
|---|---|---|---|---|
| 1 | 状态（observations） | `ga.json` | 决定结果的信息全部可从观测推出 | 规则不可学，agent 永远等于随机 |
| 2 | 动作（actions） | `ga.json` + 合法动作掩码 | 任意时刻合法动作可枚举 | 训练会学到非法动作，评测不可信 |
| 3 | 终止（terminated / truncated） | 规则 + 声明了 splits 时用基于规则的终止校验器 | 每局必然终止，且终止原因可判定 | 回放不可重放，第六检必挂 |
| 4 | 种子（seed splits） | `ga.json` | 同种子两次结果一致 | 无法区分「策略好」与「运气好」 |

（四件套与 `reset`/`step` 语义见 [F-032](../references/facts.md)、[F-033](../references/facts.md)。）

## 3. 双通道怎么用

| 通道 | 形态 | 命令 | 用途 |
|---|---|---|---|
| 人 | 浏览器 | `ga serve <dir>` | 试玩、盲玩、录反馈 |
| 程序（管道） | JSON Lines 会话 | `ga env <dir>` | 训练脚本逐行读写，最省事 |
| 程序（网络） | 环回 HTTP | `ga env <dir> --http <port>` | 跨语言/跨进程接入 |

Python 侧最小一步（README 原文形态，[F-035](../references/facts.md)）：

```python
from ga_env import GymEnv
with GymEnv(command=["npx", "--no-install", "ga", "env", "first-game"]) as env:
    obs, info = env.reset(seed=100001, options={"split": "train"})
    action = env.action_space.sample(mask=info["action_mask"])
    obs, reward, terminated, truncated, info = env.step(action)
```

> **为什么强调掩码**：`action_space.sample(mask=...)` 里那个 mask 是「此刻合法动作」的布尔向量。不用它，采样出的动作会被规则拒绝，训练日志里会出现大量「无效步」，看起来像模型学不会，实际是采样错了。

## 4. 训练与评测必须分开

| 概念 | 定义 | 项目做法 |
|---|---|---|
| 训练集 | 用于改进策略的任务 | `split: train` |
| 留出集（held-out） | 只用于评测、且**与训练任务不同** | 2026-12-11 起「held-out tasks now differ from the training ones」，防止只记住开局（[F-034](../references/facts.md)） |
| 冻结基线 | 不随策略更新而变化的对照 | `mastery` 检看的是「相对冻结基线的提升」 |
| 难度带 | 策略胜率落在 20–80% 的区间 | `ga window` 输出（[F-038](../references/facts.md)） |

**判读规则**：

1. 训练集涨、留出集不涨 → 记忆，不是学会；
2. 两者都涨但随机基线也涨 → 任务变简单了（随机基线必须固定）；
3. 胜率长期 100% 或 0% → 落在难度带之外，这个任务当前不适合作为评测题。

## 5. 四档基线与学习曲线怎么读

| 档 | 策略 | 作用 |
|---|---|---|
| 1 | random | 下界；它涨了就说明环境变了 |
| 2 | greedy | 证明「有启发式可用」，比 random 高多少代表规则的可见性 |
| 3 | tabular Q-learning | 小状态空间的强基线 |
| 4 | PPO | 大状态空间的强基线，成本最高 |

README 给的学习曲线（[F-037](../references/facts.md)）：某训练示例游戏上，表格型 Q-learning 在 3 局练习后对 64 个未见关卡胜率 **0%**，1,536 局后 **89%**；随机策略保持 **3%**；每个点训练 5 次，阴影为 5 次最低到最高。

**三条正确读法**：

- 它证明的是「这门游戏的规则**可学**」，**不是**「玩家学了更好」——两者是不同命题（[A-2](../references/adversarial-review.md)）；
- 5 次重复、给极差，比单次数字可信；引用时要带「5 次、极差」；
- 该曲线来自仓库里的**训练示例游戏**，不是 16 款首发游戏之一，不能当作任意游戏的预期。

## 6. 三个结果 CLI 的分工

| 命令 | 回答什么 | 常见误用 |
|---|---|---|
| `ga arena <dir>` | 固定任务与留出任务上，某策略的结果 | 只看固定任务，得出「已掌握」 |
| `ga window <dir>` | 难度带：胜率 20–80% 的层级 | 拿 100% 胜率的层当「效果好」 |
| `ga runcard <dir>` | 运行卡：能力、任务、基准一页纸 | 当成交付证明而不附版本与种子 |

> **为什么要有 runcard**：训练结果离开「版本 + 种子 + 任务集」三个坐标就没有意义。runcard 的价值是把这三样钉在结果旁边。

## 7. 迁移到自己系统的检查清单

| # | 检查 | 通过标准 |
|---|---|---|
| 1 | 状态可完整导出 | 关掉 UI，仅凭观测能复现同一决策 |
| 2 | 动作可枚举 | 有 `legal_actions()` 或等价物 |
| 3 | 终止可判定 | 每局必有 `terminated=True` 或 `truncated=True` |
| 4 | 种子可控 | 同种子两次结果逐位一致 |
| 5 | 训练/留出分离 | 留出任务不出现在训练清单里 |
| 6 | 基线固定 | 随机基线的种子与任务集被冻结 |
| 7 | 结果三坐标 | 每条结果附版本、种子、任务集 |
