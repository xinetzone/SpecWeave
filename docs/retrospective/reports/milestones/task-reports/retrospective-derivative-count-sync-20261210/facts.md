---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-derivative-count-sync-20261210-facts"
title: "R 阶段事实台账：派生数字在多副本之间的同步"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-derivative-count-sync-20261210/facts.toml"
source: "../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md"
---

# R 阶段事实台账

> 口径：纯观察，不含「因为/所以/导致/失误/应该」类推断。每条标注来源（commit / 文件行号 / 命令输出）。
> 台账范围：2026-12-09 05:11 ~ 2026-12-10 09:05，工业质检两段级联 MVP 全过程的文档同步动作与当前声明面状态。

## 1. 交付规模

| 编号 | 事实 | 来源 |
|---|---|---|
| F-001 | 本过程产生 7 个入库产物文件夹、13 份 TOML 镜像、3 处导航登记 | `git log --oneline` 路径过滤 |
| F-002 | main 分支上触及这 7 个路径的提交共 52 笔，最早 `b3ddcfca4`（12-09 05:11），最晚 `66940c15d`（12-10 09:05） | 同上 |
| F-003 | 知识包 `industrial-inspection-cascade-wiki` 入库 17 文件：`index.md` + `concepts/01`~`15` + `references/source-inventory.md` | 目录枚举 |
| F-004 | 参考实现 `qc-cascade-pytorch` 入库 63 文件：`src/qc_cascade` 21 模块、`tests` 17 个测试文件、`bench/results` 18 份 JSON、`scripts` 3 文件、`configs` 1 文件、根 2 文件 | 目录枚举（排除 `.venv`/`__pycache__`） |

## 2. 事实编号面

| 编号 | 事实 | 来源 |
|---|---|---|
| F-005 | 知识包内被定义的事实编号共 96 条（F-001~F-096），全包无缺号 | 正则统计 `**F-xxx**` 与表首列 |
| F-006 | 单章编号跨度最大的是 10 章：定义 10 条，编号横跨 F-041~F-087（47 号跨度） | 同上 |
| F-007 | `index.md` 第 33 行写「事实编号：F-001～F-087……当前 87 条」 | `index.md` L33 |
| F-008 | 实际 96 条与声明 87 条相差 9 条；实际最大号 F-096 与声明上界 F-087 相差 9 号 | F-005 与 F-007 比对 |
| F-009 | 13 章 9 条事实在 `62aa1fadd` 由 F-053~F-061 重编为 F-078~F-086 | `62aa1fadd` |
| F-010 | 重编前 13 章与 12 章的编号区间完全重合（12 章现为 F-053~F-061） | 章节统计 |

## 3. 计数副本面

| 编号 | 事实 | 来源 |
|---|---|---|
| F-011 | `apps/AGENTS.md` 第 80 行写「pytest 147 项通过、1 项跳过」 | `apps/AGENTS.md` L80 |
| F-012 | 当前 `pytest --collect-only` 收集 153 条，实跑 152 passed / 1 skipped | `.venv` 内实跑 |
| F-013 | 声明值 147 与实测 152 相差 5 项 | F-011 与 F-012 比对 |
| F-014 | `apps/samples/qc-cascade-pytorch/README.md` 第 50 行写 `tests/ # 11 个测试文件` | `README.md` L50 |
| F-015 | `tests/` 下实际 17 个 `test_*.py` 文件 | 目录枚举 |
| F-016 | 声明值 11 与实测 17 相差 6 个文件 | F-014 与 F-015 比对 |
| F-017 | 测试数在本过程中被记录过的取值依次为 51（12-09 `ed0ae9594`）、59（`ed03a388f`）、66（`236141af7`）、72（`4512f515b`）、85（`ba3b66e0a`）、142（`d83a833bb`）、147（`e9c76f820`）、153（当前收集） | 各提交说明与实测 |
| F-018 | 「测试数」这一数字在仓库内至少 3 处手写副本：知识包 `index.md`、`apps/AGENTS.md` 路由表、参考实现 `README.md` 目录树 | 三处命中 |
| F-019 | `apps/AGENTS.md` 的 147 由 `e9c76f820`（06:33）写入，写入时点与当时的实测一致 | `e9c76f820` |

## 4. 派生数字与结论留痕

| 编号 | 事实 | 来源 |
|---|---|---|
| F-020 | 10 章 §6.3 原文把 8400 候选的 NMS 折算写作约 0.5 ms | `30694b944` 修前文本 |
| F-021 | 13 章实测 NMS 斜率 0.437 ms/千候选，8400 候折算 3.67 ms | 13 章 F-081 |
| F-022 | `30694b944` 按斜率重算 4 个点：8400→3.7 ms、13125→5.7 ms、34000→14.9 ms、53125→23.2 ms，并以 F-087 登记斜率 | `30694b944`、10 章 L143~L144 |
| F-023 | `4555f29bf` 在 11 章表格该行加「已被 13 章推翻」标注，原判断文字保留 | `4555f29bf` |
| F-024 | `3f5f3269f` 为 `index.md` 补 13~15 章 toctree，并同步过期事实区间与测试计数 | `3f5f3269f` |
| F-025 | `2149e38be` 在 07 章补「测量环境前提」段；`c7fb8023e` 校准 07/08/10 三章数字并在 14 章补 fp16 长跑 | 两笔提交 |

## 5. 巡检覆盖

| 编号 | 事实 | 来源 |
|---|---|---|
| F-026 | `audit-wiki-consistency.py` 设 4 类检查：toctree 覆盖、事实编号唯一且连续、章间链接存在、章必备结构 | 脚本首行 docstring |
| F-027 | 4 类检查不含「索引声明的编号上界与全包最大号一致」 | 脚本通读 |
| F-028 | 4 类检查不含知识包之外目录的计数副本（`apps/AGENTS.md`、参考实现 `README.md`） | 脚本范围 |
| F-029 | 该脚本在 `d83a833bb` 一次运行中报出 6 项不一致，全部已修：13 章编号重号、13~15 章未进 toctree、索引区间写 F-001~F-026、索引写 pytest 51 项、11 章旧结论未标注、10 章 NMS 写 0.5 ms | `verification-consistency.md` §2 |
| F-030 | F-029 的 6 项修复之后，F-008（区间）、F-013（测试数）、F-016（文件数）三处再次处于不一致状态 | F-005/F-012/F-015 现场实测 |
