---
id: "scripts-docs-overview"
title: "Scripts 概览与决策"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/overview/README.toml"
---
# Scripts 概览与决策

导航入口、分类决策与易混淆脚本辨析。三者回答不同问题：**根层全景**回答「根层 28 个条目怎么归类」，**倒排入口**回答「我要做某件事该用哪个脚本」，**易混淆对**回答「两个名字相近的脚本该选哪个」。

新增脚本时，先在 [根层全景](01-root-landscape-and-split-decision.md) 确认它属于轴 A（职责域）还是轴 B（支撑/包目录），再登记 `[_domains.json](../../../_domains.json)` 后落目录。

| 文档 | 主题 |
|---|---|
| [01-root-landscape-and-split-decision.md](01-root-landscape-and-split-decision.md) | 根层全景（两轴正交）+ 为什么按 11 域物理拆分 |
| [02-task-inverted-index.md](02-task-inverted-index.md) | 按任务找脚本（倒排入口） |
| [03-confusable-script-pairs.md](03-confusable-script-pairs.md) | 最容易混淆的脚本对 |
