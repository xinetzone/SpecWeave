---
version: "1.0"
theme: "retrospectives-insights"
created: "2026-12-14"
status: "draft"
source: "用户请求：精读 apps/samples/qc-cascade-pytorch 与 docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki"
---
# 工业质检级联：知识包与参考实现的对照精读 - 产品需求文档

## Overview
- **Summary**: 对工业质检「检测+分类」两段级联知识包（15 章 OKF v0.2，事实编号 F-001～F-096，信源 S01～S12）与其第 04 章落码实现 `apps/samples/qc-cascade-pytorch` 做逐章对照精读：建立「结论 → 代码落点 → 可复现证据」三段映射，实跑验证实现侧声明，标出无代码落点、有代码无测试、有测试无数值支撑的断言，最终产出学习笔记与洞察报告。
- **Purpose**: 知识包索引自述「本包未在自有数据上训练任何模型，所有精度评估口径为方法约定而非实测结果」；实现 README 则声称三件事可在测试中验证。二者之间缺少一次独立核对——不核对就容易把「文档写了」当成「已经被验证」。
- **Target Users**: 用户本人（后续持续研究）；任何准备复用该级联方案做质检 MVP 的工程师。

## Goals
- 覆盖 wiki 全部 15 章 + 索引 + 信源登记，逐章建立与代码模块/测试文件的映射，无落点的章显式标注
- 抽取可检验断言清单（不少于 30 条），每条带来源章节与代码落点
- 实跑实现侧复现命令（测试套件、冒烟 CLI、分辨率决策 CLI），记录输出与 README 声明是否一致
- 按「有代码有测试 / 有代码无测试 / 无代码落点 / 需外部数据」四级给断言分级
- 产出结构化学习笔记与洞察报告，落盘 `docs/` 并完成索引登记与链接检查

## Non-Goals (Out of Scope)
- 不重新训练模型、不下载权重、不做 GPU/int8/ONNX 性能复测（如需，另开 spec）
- 不修改 wiki 知识包内容，也不修改 `qc-cascade-pytorch` 实现代码
- 不设计新的级联方案，不扩展到其他质检架构选型
- 不做产线接入、上线评审或成本核算

## Background & Context
- **知识包**：`docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/`，`status: verified`，`date: 2026-12-09`，`last_verified: 2026-12-10`，`stale_after: 2027-06-09`；含 15 章 concepts 页、索引页与信源登记。核心论断包括级联召回税 `R_cascade = R_det(τ_d) × R_cls|det`、检测段只买召回、分类器须在检测器真实输出框上训练、阈值用成本矩阵二维联合标定、Ultralytics AGPL-3.0 许可红线。
- **参考实现**：`apps/samples/qc-cascade-pytorch/`，README 第 1 行自述为 wiki 第 04 章骨架落码；`geometry`/`calibration`/`metrics`/`manifest` 四层不导入 torch，含 `quantize`/`bench`/`bench_ort`/`bench_det`/`recall_experiment` 等试点模块与 `scripts/` 产线脚本；README 声明「pytest 153 项中 152 项通过、1 项跳过（Python 3.14 + torch 2.15.0+cpu 实跑）」，并称三级测试分别守住接缝质量、联合标定与漏检归因三件事。
- **两者关系**：知识包给决策口径与反模式，实现给可执行代码与（部分）实测数字；本 spec 只做对照与验证，不新增方案。

## Functional Requirements
- **FR-1**: 逐章对照地图——wiki 每章（含索引与信源登记）映射到具体代码模块、配置或测试文件，无对应者标注「无落点」。
- **FR-2**: 可检验断言清单——从 wiki 抽取不少于 30 条可被代码或测试检验的断言，每条记录来源章节、断言原文要点、代码落点。
- **FR-3**: 复现验证——实跑测试套件与冒烟 CLI，记录解释器版本、环境、通过/失败/跳过数与关键输出；可选执行分辨率决策 CLI 的 theory 模式。
- **FR-4**: 断言覆盖分级——对每条断言判定四级覆盖，并统计各级数量。
- **FR-5**: 学习笔记——形成一份可独立阅读的结构化笔记，含结论速查、模块职责表、关键公式与判据、术语表。
- **FR-6**: 洞察报告——给出知识包与实现之间的差异、盲区与后续行动建议，落盘 `docs/` 并在对应索引登记。

## Non-Functional Requirements
- **NFR-1**: 可复现——每条执行的命令都记录解释器路径、环境与输出摘要，他人可照做。
- **NFR-2**: 不臆造——明确区分「原文/代码明确给出」与「本报告推断」，推断部分单独标注。
- **NFR-3**: 原子化——单一报告正文控制在 8000 字内，超出按章节拆分并建索引。
- **NFR-4**: 引用规范——文档交叉引用使用相对路径，最终通过链接检查。

## Constraints
- **Technical**: 使用本机 Python 3.14（`D:\Users\xinzo\anaconda3\envs\py314\python.exe`）；torch 为 CPU 版；GPU/量化章节仅做代码与文档核对，不做硬件复测。
- **Business**: 个人研究用途，不对外交付、不设时间盒承诺。
- **Dependencies**: wiki 知识包、`qc-cascade-pytorch` 源码与测试、pytest；不依赖联网下载权重。

## Assumptions
- 两个研究对象均以 2026-12-14 工作树状态为准，期间不被并行改动。
- README 中的测试数字可被本地复跑证实或证伪，两者都算有效结论。
- 允许只读执行代码（测试与 CLI），不向被研究对象写入任何文件。

## Acceptance Criteria

### AC-1: 对照地图覆盖全部章节
- **Type**: `rule`
- **Given**: wiki 目录包含 15 章 concepts 页、索引页与信源登记页
- **When**: 完成逐章对照
- **Then**: 每章都有映射条目，且每条映射指向存在的代码模块/配置/测试文件，或显式标注「无落点」
- **Pass Condition**: 对照表中章节条目数 = wiki 实际文件数，抽查 5 条路径均真实存在
- **Evidence**: 对照表文件 + 路径存在性检查输出

### AC-2: 断言清单达到规模且可追溯
- **Type**: `rule`
- **Given**: 已完成精读
- **When**: 整理可检验断言
- **Then**: 清单条目 ≥30，每条含来源章节、断言要点、代码落点三列
- **Pass Condition**: 条目数 ≥30，且无空落点行（无落点归入分级而非留空）
- **Evidence**: 断言清单文件与条目计数

### AC-3: 复现命令实跑并记录
- **Type**: `rule`
- **Given**: 已确认解释器与环境
- **When**: 执行测试套件与冒烟 CLI
- **Then**: 形成命令-输出台账，包含通过/失败/跳过数与退出码，并与 README 声明逐项对照
- **Pass Condition**: 至少包含测试套件、`python -m qc_cascade.cli` 两条命令的真实输出；与声明不一致处必须写明差异
- **Evidence**: 命令台账（含时间戳与解释器路径）

### AC-4: 断言覆盖分级完成
- **Type**: `rule`
- **Given**: 断言清单已建立且复现已执行
- **When**: 逐条判定覆盖等级
- **Then**: 每条断言归入四级之一，并给出各级计数与占比
- **Pass Condition**: 四级定义可复用，计数加总等于清单总数
- **Evidence**: 分级表与计数

### AC-5: 学习笔记可独立阅读
- **Type**: `rubric`
- **Dimension**: 可复现性与自洽性
- **Scale**: 1-5
- **Anchors**: 1 = 只有链接与摘抄，读者无法复现；3 = 有结论与命令，但缺少环境与判据说明；5 = 读者按笔记可在 30 分钟内复现关键结论，术语与公式均有解释
- **Pass Threshold**: >= 4
- **Evidence**: 笔记正文 + 一次按笔记复跑的记录

### AC-6: 洞察具备可执行性
- **Type**: `rubric`
- **Dimension**: 洞察深度与行动可执行性
- **Scale**: 1-5
- **Anchors**: 1 = 复述 wiki 结论；3 = 指出差异但无后续动作；5 = 差异被归因到具体机制，并给出可独立立项的后续项（含触发条件与验收口径）
- **Pass Threshold**: >= 4
- **Evidence**: 洞察报告「差异与后续项」章节

### AC-7: 报告落盘并登记
- **Type**: `rule`
- **Given**: 洞察报告成稿
- **When**: 落盘 `docs/` 对应目录
- **Then**: 报告文件存在，所在目录索引已登记该条目，链接检查通过
- **Pass Condition**: 链接检查命令退出码为 0，索引文件中能检索到报告标题
- **Evidence**: 报告路径 + 链接检查输出

### AC-8: 研究对象零改动
- **Type**: `rule`
- **Given**: 执行全程
- **When**: 收尾核对
- **Then**: wiki 目录与 `qc-cascade-pytorch` 源码无修改（除运行测试产生的缓存外不应有受跟踪变更）
- **Pass Condition**: `git status --porcelain` 对两个路径无输出（缓存目录已忽略）
- **Evidence**: git status 输出

## Open Questions
- [ ] 洞察报告最终落点：`docs/retrospective/reports/insight-extraction/standalone/<name>/analysis-report.md`（参照学习分析类先例），还是并入 wiki 包新增一章？需在 Approve 阶段确认。
- [ ] 是否需要复测 `bench/results/*.json` 中的时延数字？若需要，需明确机器与线程口径，否则结论不可比。
- [ ] int8/ONNX/FP16/GPU 栈四章（08/09/12/13）是否拆为独立后续 spec，避免本 spec 范围膨胀。
