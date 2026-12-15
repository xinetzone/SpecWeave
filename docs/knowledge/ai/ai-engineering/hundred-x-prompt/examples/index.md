---
id: "hundred-x-prompt-examples-index"
type: Reference
title: "100 倍提示词 可复现示例"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/hundred-x-prompt/examples/index.toml"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
category: "ai"
tags: ["100倍提示词", "提示词工程", "模型路由", "独立验证", "OKF", "索引"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "示例文档索引（2 篇）"
---

# 可复现示例

> 两问门（[wechat-public-okf](../../../../../../.agents/skills/wechat-public-okf/SKILL.md) 的 E 阶段要求）：
> ① 是否有明确的输入、程序与可观测输出？② 独立执行者能否重复并核验结果？
> 两例均为「是」——它们定义的是**写作与判定流程**，不依赖任何私有数据；示例中的系统与数字均标注为虚构演示。

## 文档列表

| 文档 | 说明 |
|------|------|
| [01-write-a-100x-brief.md](01-write-a-100x-brief.md) | 把「优化 20%」改写成 100 倍简报：五条不变量填法、四句模板填空、六行合格检查表、三种常见回填错误 |
| [02-verification-session.md](02-verification-session.md) | 一次独立验证的完整走法：先读原始数据 → 三问定向 → 四档判定 → 口径拆分 → 回传修正，附五条自检 |

## 使用顺序

先做 01（**出简报**），再做 02（**做验证**）。两者之间必须有一次「不改代码」的空档——这是保住非对称赌注的唯一手段。

```{toctree}
:hidden:
:maxdepth: 2

01-write-a-100x-brief
02-verification-session
```
