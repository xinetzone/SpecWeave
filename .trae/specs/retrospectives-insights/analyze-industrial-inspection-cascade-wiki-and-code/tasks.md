---
version: "1.0"
theme: "retrospectives-insights"
created: "2026-12-14"
status: "draft"
source: "spec.md"
---
# 工业质检级联：知识包与参考实现的对照精读 - 实施计划

## Task 1: 建立章节-模块对照地图
- **Status**: `pending`
- **Priority**: high
- **Depends On**: None
- **Description**:
  - 枚举 wiki 全部文件（15 章 concepts + index + references/source-inventory），确认实际条目数
  - 枚举 `qc-cascade-pytorch` 的 `src/qc_cascade/`、`configs/`、`tests/`、`scripts/`、`bench/` 实际文件
  - 为每章填写映射：代码模块 / 配置 / 测试文件 / 无落点
  - 对每条映射做路径存在性核对
- **Acceptance Criteria Addressed**: [AC-1, FR-1]
- **Test Requirements**:
  - `rule` TR-1.1: 对照表章节条目数等于 wiki 实际文件数（以目录枚举结果为准）
  - `rule` TR-1.2: 抽查 5 条映射路径，文件均真实存在（可粘贴存在性检查输出）
  - `rubric` TR-1.3: 映射粒度；scale 1-5；anchors 1 = 只写模块名；3 = 写模块+函数；5 = 写模块+函数+对应测试；threshold >= 4；evidence 对照表内容

## Task 2: 抽取可检验断言清单
- **Status**: `pending`
- **Priority**: high
- **Depends On**: Task 1
- **Description**:
  - 精读 01/03/04/05/06 五章，抽取可被代码或测试检验的断言
  - 补充 07-15 章中与实现有关的断言（时延、量化、分辨率、长跑判定等）
  - 每条记录：编号、来源章节、断言要点、代码落点、可验证方式
  - 对无法落到代码的断言（如"影子模式跑 2 周"）显式标注归属分级
- **Acceptance Criteria Addressed**: [AC-2, FR-2]
- **Test Requirements**:
  - `rule` TR-2.1: 清单条目 ≥30，字段齐全无空缺
  - `rule` TR-2.2: 每条断言能定位到具体章节小节，不得只写「第 X 章」
  - `rubric` TR-2.3: 断言可检验性判断；scale 1-5；anchors 1 = 把营销表述当断言；3 = 断言可检验但边界不清；5 = 每条断言都能判定"通过/不通过/不可验证"；threshold >= 4；evidence 清单样例

## Task 3: 代码落点核对
- **Status**: `pending`
- **Priority**: high
- **Depends On**: Task 1
- **Description**:
  - 逐个核对 core 四层：`geometry`、`calibration`（`calibrate_joint`）、`metrics`（`compute_cascade_metrics`/`attribute`）、`manifest`（`build_roi_records`）
  - 核对 `evaluate`、`split`、`dataset`、`train_det`、`train_cls`、`cascade`、`models`、`yolox_s` 的职责与 wiki 论断的一致性
  - 记录「文档说了但代码没做」「代码做了但文档没写」两类差异
- **Acceptance Criteria Addressed**: [AC-1, AC-4, FR-1]
- **Test Requirements**:
  - `rule` TR-3.1: 四层核心模块逐个给出「函数签名 + 用途 + 对应 wiki 章节」
  - `rule` TR-3.2: 差异清单至少覆盖一次正向与一次反向核对（文档→代码、代码→文档）
  - `rubric` TR-3.3: 差异描述精度；scale 1-5；anchors 1 = 只写"不一致"；3 = 指出位置但无影响判断；5 = 指出位置、影响范围与判定依据（文件行号或测试名）；threshold >= 4；evidence 差异清单

## Task 4: 复现验证
- **Status**: `pending`
- **Priority**: high
- **Depends On**: Task 2, Task 3
- **Description**:
  - 使用 py314 解释器在 `qc-cascade-pytorch` 内执行测试套件，记录通过/失败/跳过数与耗时
  - 执行 `python -m qc_cascade.cli` 冒烟与 `--mode calibrate`
  - 可选执行 `recall_cli` 的 theory 模式，记录输出
  - 与 README 声明数字（153 项 / 152 通过 / 1 跳过）逐项对照
- **Acceptance Criteria Addressed**: [AC-3, AC-8, FR-3]
- **Test Requirements**:
  - `rule` TR-4.1: 命令台账含解释器路径、命令原文、退出码、关键输出摘要
  - `rule` TR-4.2: 与 README 声明不一致处逐条写明差异与可能原因
  - `rule` TR-4.3: 复核两个研究对象的 git 状态，确认无受跟踪改动

## Task 5: 覆盖分级与差异分析
- **Status**: `pending`
- **Priority**: medium
- **Depends On**: Task 2, Task 3, Task 4
- **Description**:
  - 定义四级：有代码有测试 / 有代码无测试 / 无代码落点 / 需外部数据或环境
  - 逐条判定并统计各级数量与占比
  - 归因：哪些缺口来自知识包定位（方法约定），哪些来自实现范围（参考实现不覆盖产线）
- **Acceptance Criteria Addressed**: [AC-4, AC-6, FR-4]
- **Test Requirements**:
  - `rule` TR-5.1: 四级计数加总等于断言总数，占比计算可复核
  - `rubric` TR-5.2: 归因质量；scale 1-5；anchors 1 = 只报数字；3 = 分类正确但归因笼统；5 = 每类缺口都能指到具体机制（如"包内无自有数据"、"实现只做骨架"）；threshold >= 4；evidence 分级表与归因段落

## Task 6: 笔记与洞察报告落盘
- **Status**: `pending`
- **Priority**: medium
- **Depends On**: Task 5
- **Description**:
  - 撰写学习笔记：结论速查、模块职责表、关键公式（召回税、成本矩阵目标函数）、术语表、复现命令
  - 撰写洞察报告：差异、盲区、后续项（含触发条件与验收口径）
  - 落盘到 Approve 阶段确认的 `docs/` 目录，并在对应索引登记
  - 运行链接检查，确保无断链
- **Acceptance Criteria Addressed**: [AC-5, AC-6, AC-7, FR-5, FR-6]
- **Test Requirements**:
  - `rule` TR-6.1: 报告路径存在，且索引文件中可检索到标题
  - `rule` TR-6.2: 链接检查命令对报告目录执行，退出码为 0
  - `rubric` TR-6.3: 笔记可复现性；scale 1-5；anchors 1 = 摘抄为主；3 = 结论清楚但缺环境说明；5 = 按笔记可 30 分钟内复现关键结论；threshold >= 4；evidence 笔记正文

## Task Dependencies

- Task 1 → Task 2 / Task 3 可并行；Task 4 依赖 2 与 3；Task 5 依赖 4；Task 6 依赖 5
- 允许在 Task 2 与 Task 3 间往返修正断言与落点，但不得跨过 Task 4 直接进入分级
- 全程只读两个研究对象；发现实现缺陷登记为后续 spec 候选，不就地修改
