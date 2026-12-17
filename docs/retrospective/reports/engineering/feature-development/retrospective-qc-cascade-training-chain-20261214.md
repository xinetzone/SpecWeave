---
id: "retrospective-qc-cascade-training-chain-20261214"
title: "qc-cascade 训练与权重链路补齐 — 复盘报告"
date: 2026-12-14
type: "task-retrospective"
status: "completed"
source: "sc-20261214-qc-train（R→I→K→P→M 固定链路）"
tags: ["qc-cascade", "training", "weights", "detector-in-the-loop", "calibration", "pytorch"]
commit: "84390a627"
---

# qc-cascade 训练与权重链路补齐 — 复盘报告

## 执行摘要

本次任务把 `apps/samples/qc-cascade-pytorch` 从「只有级联决策与推理骨架」补齐为「能训练、能导出权重、能用真权重评估」的最小闭环。交付包含 6 个源码模块、2 个脚本、6 个测试文件与文档更新；全量测试 176 项（175 通过 / 1 跳过），并用真实训练权重跑通了级联推理与二维阈值联合标定。

**关键指标**：

- 检测段：8 epoch，验证召回 **0.8571**（18/21；第 7 轮 0.9048）
- 分类段：6 epoch，验证准确率 **0.7576**（背景类 0.7957）
- 级联：R_det 0.8571 / R_cls_det 0.7778 / R_cascade 0.6667；FPR 0.3462；候选 7.45/图
- 最优工作点：τ_det=0.075、τ_cls=0.15（成本矩阵 200:2）
- 提交与推送：`783ea77d0`、`617f30471`、`17404e619`、`84390a627`；HEAD 与 origin/main 一致

## 1. 事实还原

### 1.1 任务目标

用户指定目录 `apps/samples/qc-cascade-pytorch` 并选择「补齐训练与权重链路」：新增真实训练脚本与数据管线、导出权重，并用训练权重跑通级联推理与标定。内容为公开工程实践，产出落 `docs/` 与 `.agents/skills/`。

### 1.2 时间线

| 阶段 | 动作 | 结果 |
|---|---|---|
| 事实采集 | 读取 README、pyproject、src、tests、configs | 确认无权重、无训练入口、train 依赖零使用点 |
| 方案确认 | 澄清问询「补齐训练与权重链路」 | 目标锁定为最小训练闭环 |
| 实现 | 新增数据/权重/训练/评估模块与脚本 | 6 模块 + 2 脚本 + 6 测试 |
| 验证 | pytest 全量、链接检查、真权重训练 | 176 项测试、链接通过、权重可加载 |
| 交付 | 4 个原子提交并推送 | HEAD 84390a627 = origin/main |
| 复盘 | R→I→K→P→M | 28 条事实、5 条洞察、1 个 Skill、1 个模式、本报告 |

### 1.3 事实台账（F-001~F-028）

| 编号 | 事实 | 来源 |
|---|---|---|
| F-001 | 原始 README 第 11 节列有「不含训练脚本与数据管线」与「不含权重下载」两条边界 | `git show 783ea77d0^:apps/samples/qc-cascade-pytorch/README.md` |
| F-002 | 初始目录顶层为 `bench/`、`configs/`、`scripts/`、`src/`、`tests/`、`pyproject.toml`、`README.md` | 2026-12-14 目录清单 |
| F-003 | 初始全目录检索 `*.pt/*.pth/*.onnx/*.ckpt/*.safetensors/*.torchscript`（排除 `.venv`）返回空 | Shell 输出 |
| F-004 | 初始 `pyproject.toml` 的 train 可选依赖为 `timm>=0.9` 与 `pyyaml>=6.0`；`src` 与 `scripts` 内 `yaml` 检索结果为 0 条 | Read + Select-String |
| F-005 | 初始 `.venv` 为 Python 3.14.0、torch 2.15.0+cpu、torchvision 0.29.2+cpu | 解释器 `-c` 输出 |
| F-006 | 用户在澄清问询中选择「补齐训练与权重链路」 | 会话问询结果 |
| F-007 | 新增 6 个源码模块：`dataset.py`、`split.py`、`weights.py`、`train_det.py`、`train_cls.py`、`evaluate.py` | commit `783ea77d0` |
| F-008 | 新增 2 个脚本：`make-synthetic-data.py`、`train-pipeline.py` | commit `783ea77d0` |
| F-009 | `models.py` 新增 `NormalizedClassifier`、`resolve_device`；`build_detector` 增加 `min_size/max_size`；`build_classifier` 增加 `backend` | commit `783ea77d0` diff |
| F-010 | `cascade.py` 的 `DEFAULT_MEAN/DEFAULT_STD` 改为导入 `models.py` 的 `IMAGENET_MEAN/IMAGENET_STD` | commit `783ea77d0` diff |
| F-011 | 项目 `.gitignore` 新增 `data/`、`artifacts/`、`.venv-gpu/` | commit `783ea77d0` |
| F-012 | 新增 6 个测试文件：`test_split`、`test_evaluate_core`、`test_dataset`、`test_weights`、`test_train_smoke`、`test_synthetic_data_script` | commit `617f30471` |
| F-013 | 测试收集总数 176，运行结果 175 passed / 1 skipped | pytest 与 collect-only 汇总 |
| F-014 | 合成数据为 32 训练 + 12 验证、320×240、3 个缺陷类，缺陷数 66 + 25 = 91 | `data/synthetic/dataset.json` |
| F-015 | 检测段 8 epoch 首次耗时 184.982 s，末轮验证召回 0.8571（18/21），第 7 轮 0.9048 | `artifacts/detector.pt` meta |
| F-016 | 分类段 6 epoch 首次耗时 315.336 s，末轮验证准确率 0.7576，背景类 0.7957 | `artifacts/classifier.pt` meta |
| F-017 | ROI 记录 579 条（train 447 / val 132），observed_mix 为 tp 0.142、fp 0.604、gt_jitter 0.157、background 0.097 | `artifacts/classifier.pt` meta |
| F-018 | 评估集 11 图 / 21 缺陷；工作点 τ_det=0.075、τ_cls=0.15、fn=7、fp=27、loss=1454.0、recall=0.6667 | `artifacts/eval.json` |
| F-019 | 评估指标 R_det 0.8571、R_cls_det 0.7778、R_cascade 0.6667、FPR 0.3462、cand_per_image 7.4545 | `artifacts/eval.json` |
| F-020 | 归因 a_det_miss 4、b_poor_box 1、c_cls_background 4、d_wrong_class 0、ok 12 | `artifacts/eval.json` |
| F-021 | 逐类召回 class0 0.2857（2/7）、class1 0.4000（2/5）、class2 0.5556（5/9） | `artifacts/eval.json` |
| F-022 | 诊断输出 accepted matched candidates 14 条，其中 `pred_id=-1` 的 5 条 | 会话诊断命令输出 |
| F-023 | 重跑耗时 det 117.725 s / cls 265.088 s / eval 3.122 s，评估指标与首次一致 | 第二次 `artifacts` meta 与 `eval.json` |
| F-024 | 链接检查覆盖 4 个 Markdown、39 个本地引用，输出「校验通过」 | `check-links.py` 两次输出 |
| F-025 | 提交 4 个：`783ea77d0`（12 files，+1468/−12）、`617f30471`（6 files，+337）、`17404e619`（2 files，+140/−7）、`84390a627`（1 file，+2/−1） | `git show --stat` |
| F-026 | 推送记录 `7a618cb7f..17404e619` 与 `17404e619..84390a627`；HEAD 与 origin/main 均为 `84390a627` | `git push` 与 `ls-remote` 输出 |
| F-027 | 提交钩子包含文件名规范、关键配置放置、`.temp` 生命周期、敏感信息、模式文档 V2、PEP 563、Ruff、并发模块安全；本次输出均为通过 | 提交日志 |
| F-028 | README 历史测试数为 153（152 通过 / 1 跳过），本次更新为 176（175 通过 / 1 跳过） | README 修改前后 |

### 1.4 事实门自检（G1）

- 条数：28（≥20）
- 编号：F-001~F-028 连续无跳号
- 可追溯：每条均标注 commit、文件或命令输出
- 用词：台账内无「因为/所以/导致/错误/失误」等因果或评价词

## 2. 洞察（G2）

### I-1 能力声明以三件套为准

- **陈述**：「提供已训练模型」的判据是权重文件、训练入口、评估产物，不是目录里存在模型工厂代码。
- **证据**：F-001、F-002、F-003、F-004
- **反常识**：有 `models.py`、torch 依赖与「模型工厂」命名，容易被读成具备训练能力；三者全无时，任何「已训练」表述都不可复核。
- **行动**：接手样例先做三件套审计，缺口逐项对应补链动作，并把审计结果写入交接记录。

### I-2 检测召回不覆盖级联工作量

- **陈述**：检测段 0.857 的召回与级联可用性不是同一指标；分类段的主要工作是否决检测器产生的背景候选。
- **证据**：F-015、F-017、F-019
- **反常识**：每图 7.45 个候选、FP 占 60.4%，说明「找缺陷」之外还有大量「排除非缺陷」；只看召回会隐藏分类段的工作量。
- **行动**：分类段训练前记录 `observed_mix` 并写入权重 meta；评审级联同时看 FP 比例与过杀成本。

### I-3 阈值是成本矩阵的输出

- **陈述**：工作点由成本矩阵与联合标定决定；高 FPR 不必然代表实现缺陷。
- **证据**：F-018、F-019、F-020
- **反常识**：FPR 0.346 直觉上偏高，但在 `C_fn:C_fp=100:1` 下，27 个过杀换 7 个漏检是损失最小解。
- **行动**：评审先确认成本矩阵与损失口径，再讨论阈值；调整成本后重跑标定，不手改 τ。

### I-4 预处理绑定模型边界

- **陈述**：归一化属于模型契约，不属于数据管道或推理脚本。
- **证据**：F-009、F-010、F-012
- **反常识**：训练端归一化、推理端漏归一化时，两个脚本单看都正确；偏差只在输入分布层面出现。
- **行动**：用 `NormalizedClassifier` 包装并写入权重 meta 的 mean/std；往返测试用同一包装对拍。

### I-5 性能数字记区间

- **陈述**：固定 seed 让指标复现，但不让耗时复现；文档中的耗时需要区间与环境。
- **证据**：F-023、F-025
- **反常识**：同一代码两次运行 185→118 s、315→265 s，单点数字会被误读为回归或优化。
- **行动**：文档记录两次以上实测区间、线程数与设备；指标与耗时分开陈述。

## 3. 可复用资产

| 资产 | 路径 | 说明 |
|---|---|---|
| Skill | [training-chain-backfill](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/training-chain-backfill/SKILL.md) | 工作流门面 v1.0.0，L1；六段补链流程、11 项安全清单、10 条 Gotchas |
| 模式 | [链路自证](../../../patterns/methodology-patterns/tools-automation/chain-self-evidencing.md) | L1；能力声明自证、缺链补全与三层边界 |
| 参考实现 | `apps/samples/qc-cascade-pytorch/src/qc_cascade/` | `dataset/weights/train_det/train_cls/evaluate` 五个模块 |

## 4. 验证与交付

### 4.1 机械验证

| 检查 | 结果 |
|---|---|
| 全量测试 | 176 项，175 通过 / 1 跳过（torch 缺失组自动跳过） |
| 链接检查 | 4 个 Markdown、39 个本地引用，全部有效 |
| Skill 质量门 | `training-chain-backfill` 100/100 |
| 权重往返 | 检测/分类权重均可加载并重建输出 |
| 工作区 | `data/` 与 `artifacts/` 被 gitignore |

### 4.2 训练与评估结果

| 阶段 | 指标 | 数值 |
|---|---|---|
| 检测段 | 验证召回（IoU≥0.5，一对一） | 0.8571（18/21） |
| 分类段 | 验证准确率 | 0.7576（背景类 0.7957） |
| 级联 | R_det / R_cls_det / R_cascade | 0.8571 / 0.7778 / 0.6667 |
| 级联 | FPR / 候选每图 | 0.3462 / 7.4545 |
| 标定 | 最优工作点 | τ_det=0.075、τ_cls=0.15 |
| 归因 | a / b / c / d / ok | 4 / 1 / 4 / 0 / 12 |

### 4.3 提交与推送

- `783ea77d0 feat(qc-cascade): 补齐训练与权重导出链路`
- `617f30471 test(qc-cascade): 覆盖训练、权重包与候选级联标定`
- `17404e619 docs(qc-cascade): 补充训练链路用法与本机实测数据`
- `84390a627 docs(qc-cascade): 耗时段改为两次实测范围以反映负载波动`
- 推送：`7a618cb7f..17404e619`、`17404e619..84390a627`；HEAD 与 origin/main 均为 `84390a627`

## 5. 边界与未验证项

- **合成数据边界**：高对比色块只验证链路，指标不代表真实产线；真实缺陷的纹理、光照与类别不平衡会改变结果。
- **设备边界**：训练与评估均在 CPU（4 线程）完成，GPU 路径未验证。
- **训练规模**：只做最小闭环，不含数据增强、难例挖掘、学习率调度与分布式训练。
- **成熟度**：Skill 与模式均为 L1（单案例待验证），尚无第二项目复用记录。
- **分类段口径**：逐类召回要求 argmax 类别正确，`R_cascade` 是类别无关召回；报告与 `eval.json` 均标注该口径。
- **本轮复盘产物（K/P/M）尚未提交**，提交需另行授权。

## 6. 参考

- [训练与权重章节](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/README.md#12-%E8%AE%AD%E7%BB%83%E4%B8%8E%E6%9D%83%E9%87%8Dtrain)
- 权重评估 JSON
- [链路自证模式](../../../patterns/methodology-patterns/tools-automation/chain-self-evidencing.md)
- [training-chain-backfill Skill](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/training-chain-backfill/SKILL.md)
