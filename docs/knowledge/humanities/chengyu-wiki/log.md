---
type: Log
category: history
okf_version: "0.2"
title: "程昱研读变更日志"
description: "知识包生成过程记录：七概念 R→I→E→V→C 各阶段事件与质量门结果。"
tags: [chengyu, changelog, seven-concepts]
date: "2026-11-17"
status: stable
author: "SpecWeave"
source: "process:seven-concepts"
summary: "按 R→I→E→V→C（depth=deep）生成；G1/G2/G3/G4/V 五门通过，落盘 docs/knowledge/chengyu-wiki/。"
---

# 变更日志

## 2026-11-17

- **创建**：本知识包初版，按七概念方法论场景 4「知识沉淀」R→I→E→V→C（depth=deep）生成。
- **落点判定**：程昱为公开历史人物，按启动协议步骤 2.3 判为 Public；产出物入根 `docs/knowledge/chengyu-wiki/`。未写入 `projects/awesome-okf-xs` 子模块——该子模块当时存在 7 个已修改文件与 4 个未跟踪目录的他方 WIP，且 `projects/AGENTS.md` 规定主权区不直接修改子项目内部文件。
- **R 阶段**：以裴注《三国志·魏书十四》程昱传正文为一手骨架，登记 12 个信源家族（A 级 4／B 级 5／C 级 2／D 级 1），采集 50 条编号事实 F-001～F-050；建立 C1–C6 六组冲突口径台账。G1 通过（无因果推断词、逐条可追溯、四层显式标记）。
- **I 阶段**：形成 3 条四元组洞察（陈述／证据／反常识／行动），分别指向「敌算重写」「民望作为组织资源」「退出作为敞口收敛」，另将史料分层作为贯穿性方法洞察。G2 通过。
- **E 阶段**：萃取 2 个可迁移模式「敌算重写」「注别正文」，各含触发边界、步骤、≥3 反模式、检验标准与非本领域迁移示例。G3 通过。
- **A 阶段**：原子化为 17 个 Markdown 文件（根 index + 7 concepts + 1 example + 4 references + 4 子索引/log），概念页控制在 500–5000 字符，符合项目知识包原子化门。
- **V 阶段**：四视角对抗审查提出 9 条意见，采纳 6 条实质修正（含 C2 层级复核、C1 措辞收紧、S09 降级为摘要级、补「教程」属性与自测题、根 index frontmatter 与 OKF §8 差异说明、行尾机械自查）。V 门通过。
- **规范差异声明（V8 修正）**：根 `index.md` 沿用项目知识包惯例带完整 YAML frontmatter；OKF v0.2 §8 的最小约定为「index 不含 frontmatter，仅 bundle-root 可带 `okf_version`」。此差异**已知且有意保留**，与 [medium-wiki](../../dev/tech/medium-wiki/index.md) 等既有知识包同构，不单独改写惯例。下一位维护者请勿误判为疏漏。
- **C 阶段**：注册 `docs/knowledge/index.md` 表格与 toctree，运行 `docs/knowledge/scripts/generate_index.py` 刷新自动索引；执行链接检查与结构不变式自查；按单一职责原子提交，不夹带他方 WIP。
- **交付收口（C 阶段复核）**：`generate_index.py` 是全量重生成；本次运行同时把并发会话的未提交 WIP `docs/knowledge/jia-xu/` 条目刷进了 `categories/` 与 `tags/`。按「提交暂存区完整性规则」与单一职责原则，**自动索引刷新不随本束入库**：只点名提交本束 17 个文件与手写 `docs/knowledge/index.md` 的 2 行注册；生成索引留在工作区，待两个知识包都进入 HEAD 后单独执行「重建索引」提交。既不使公共索引指向 HEAD 中不存在的文件，也不代改他方在途工作。这与 `a942a7cb5`（情绪主权包）、`e4490cf17`（什么是生命包）的既有提交口径一致。
- **门禁基线声明（V9 修正）**：`.agents/scripts/docs-metadata/check-frontmatter.py --dir` 对本束报 17/17 有问题（缺 `id`／`x-toml-ref`、YAML 含 `category/date/tags`、title 与 H1 不一致，共 33 错／33 警）。同命令对既有同构包 `tech/medium-wiki/` 报 16/16 有问题（32 错／31 警），错误类别一致 ⇒ **属既有规范分叉，本束未新增**。本束遵循 `docs/knowledge/scripts/constants.py` 的 `REQUIRED_FIELDS` 口径，与治理文档族的 TOML 镜像口径分属两套规则。CI 实际调用的 `check-links.py --check-frontmatter-paths` 对本束 17 文件通过（74 条本地引用全有效）。
- **机械自查**：17 文件纯 LF／无 BOM／全部落在 500–5000 字符（最大 4985）；`check-line-form.py --path <目录> --no-git` PASS —— 未跟踪目录若不加 `--no-git`，脚本走 `git ls-files` 会报「0 个文件」的**假 PASS**；`check-links.py` PASS。

## 执行日志（CMD-LOG）

> 补录：本束生成过程中以自然语言推进，未按 Skill §7 逐行输出结构化日志，此处补齐关键节点供审计与断点续查。

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261117-chengyu | msg=方法论编排开始：程昱全面洞察与 OKF Wiki 教程 | ctx={"scenario":"knowledge","topic":"chengyu","depth":"deep"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261117-chengyu | msg=命中场景4知识沉淀 | ctx={"triggers":["全面洞察","学习","生成 okf wiki 教程"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2 | event=CHAIN_SELECTED | session=sc-20261117-chengyu | msg=链路 R→I→E→V→C，裁剪 A/F 为支撑步骤 | ctx={"chain":["R","I","E","V","C"],"skipped":["F"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=R1 | event=CONCEPT_COMPLETED | session=sc-20261117-chengyu | msg=50 条编号事实、12 个信源、6 组冲突口径 | ctx={"facts":50,"sources":12,"conflicts":6,"layers":4}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=I1 | event=CONCEPT_COMPLETED | session=sc-20261117-chengyu | msg=3 条四元组洞察 | ctx={"insights":3,"quadruple":["statement","evidence","counterintuitive","action"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=E1 | event=CONCEPT_COMPLETED | session=sc-20261117-chengyu | msg=2 个可迁移模式 | ctx={"patterns":["pattern-enemy-calculus-rewrite","pattern-separate-annotation-from-text"],"maturity":"L2"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V1 | event=CONCEPT_COMPLETED | session=sc-20261117-chengyu | msg=四视角审查 9 条意见、采纳 6 条实质修正 | ctx={"opinions":9,"adopted":6,"views":["devil","newcomer","boss","future"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=A1 | event=CONCEPT_COMPLETED | session=sc-20261117-chengyu | msg=原子化为 17 个 Markdown 文件 | ctx={"files":17,"max_chars":4985}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=C1 | event=CONCEPT_COMPLETED | session=sc-20261117-chengyu | msg=路径级点名提交，自动索引与他方 WIP 不入本提交 | ctx={"committed_paths":18,"excluded":["docs/knowledge/categories","docs/knowledge/tags","docs/knowledge/README.md","docs/knowledge/category-index.md","docs/knowledge/jia-xu","projects/awesome-okf-xs"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261117-chengyu | msg=全链路完成 | ctx={"gates":{"G1":"passed","G2":"passed","G3":"passed","G4":"passed","V":"passed"},"deliverable":"docs/knowledge/chengyu-wiki/"}
```
