# Tasks：微软 Freehand Agent Harness → OKF 知识包

## R 阶段：事实采集与核验

- [x] T-01 敏感度预检：URL 无访问控制参数 → 公开内容 → 标准工作流
- [x] T-02 信源获取：WebFetch 一次取回全文（本次未被反爬拦截）
- [x] T-03 信源距离预判：第三方综述（作者读码笔记）+ 一手源可取（论文、仓库）→ 成效数字全部 P0
- [x] T-04 F 编号采集：F-001~F-098 登记到 `facts.md`
- [x] T-05 源码级核验：拉取 `bbf24cc` 的 `prompt.md`、`runtime/agent.py`、`runtime/providers.py`、`runtime/compaction.py`、`snapshots.py`、`runtime/shellenv.py`、`hooks.py`、`meter.py`、`runtime/progress.py`
- [x] T-06 P0 核验（论文一手源）：arXiv v1/v2 摘要、Table 1 审计数字、低档模型对照、版本与作者数
- [x] T-07 勘误四张清单过筛：①日期/版本表（v1 vs v2）②成效数字溯源（49%→45%）③口径对照（"分" vs "%"，5.1 points）④引文逐字（注释与代码原文逐字比对）
- [x] T-08 勘误登记：F-017 记双口径，verification.md 单列

## I 阶段：骨架与知识拆分

- [x] T-09 操作可复现性两问 → 第一问为否 → **不设 examples/**
- [x] T-10 归属判定决策树 → `jishu/ai/frameworks/freehand-agent-harness/`
- [x] T-11 三层知识拆分 → 5 篇 concepts 篇目

## E 阶段：bundle 生成（信源先行）

- [x] T-12 `references/article-source.md`（双份 F 登记，F-001~F-098，由 facts.md 机械生成）
- [x] T-13 `references/verification.md`（P0 核验报告 + 勘误）
- [x] T-14 `references/index.md`
- [x] T-15 `concepts/00` ~ `concepts/04`
- [x] T-16 `concepts/index.md`
- [x] T-17 根 `index.md`（最后写）
- [x] T-18 `log.md`

## V 阶段：对抗审查与索引收尾

- [x] T-19 四视角审查（事实溯源 / 结构规范 / 读者可用性 / 时效边界）→ 见 [review.md](review.md)，5 项修复
- [x] T-20 双份 F 编号集合比对（facts.md ↔ article-source.md）→ 98 = 98
- [x] T-21 父级索引接入：`frameworks/index.md`（导航表 + toctree + 103→104 / 13→14）
- [x] T-22 `jishu/ai/index.md` 计数 319→320（frameworks 行 103→104）
- [x] T-23 `bundles/index.md` total_bundles 763→764、jishu 计数同步
- [x] T-24 机械门禁：全部通过（首轮查出 3 条跨 bundle 链接层级错误，已修复）
- [x] T-25 主题关联互链：`coding-harness-general-purpose-agents`、`microsoft-agent-framework`

## C 阶段：原子提交

- [x] T-26 子模块 `projects/awesome-okf-xs` 内提交 bundle 文件 + 组 index + 总 index（`d167d6e4`，15 文件）
- [x] T-27 主仓库提交 spec（`7b321124a`，3 文件）
- [x] T-28 主仓库更新子模块指针（`a96396197`）
- [x] T-29 未 push（用户未要求）
