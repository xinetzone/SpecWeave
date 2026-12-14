---
name: training-chain-backfill
version: 1.0.0
description: "当接手一个只有推理/决策链、声称「提供已训练模型」但缺少权重、训练入口或评估产物的视觉/深度学习样例时，必须使用此技能。按「三件套审计 → 分层定界（决策逻辑去 torch）→ 数据层 → 权重包契约 → 两段训练 → 真权重评估」补齐最小训练闭环，并用一对一匹配与成本矩阵联合标定产出可复核指标。触发词：补齐训练链路、没有训练脚本、提供已训练模型、权重导出、detector-in-the-loop 分类训练、级联真权重评估、训练权重评估、模型只有推理没有训练。"
argument-hint: "[样例目录] [缺陷类别数] [CPU/GPU]"
user-invocable: true
paths:
  - ".agents/skills/seven-concepts-cmd/SKILL.md"
  - "docs/retrospective/patterns/methodology-patterns/tools-automation/chain-self-evidencing.md"
title: "推理样例补训练链（Training Chain Backfill）"
source: "sc-20261214-qc-train 实践：qc-cascade-pytorch 训练与权重链路补齐（R→I→K→P→M，事实 28 条/洞察 5 条）"
compatibility: "Python 3.10+；torch/torchvision 用于两段训练；Pillow 用于图像读写；无 GPU 可跑完整链路（CPU 冒烟）"
x-toml-ref: "../../../.meta/toml/.agents/skills/training-chain-backfill/SKILL.toml"
writes-state: false
---

# 推理样例补训练链（Training Chain Backfill）

## 1. Skill ID

`training-chain-backfill`（对外名称：**推理样例补训练链**）

## 2. 功能描述

把一个「只能跑推理/决策链」的样例补齐为「能训练、能导出权重、能用真权重评估」的最小闭环：

| 段 | 动作 | 产物 | 验收 |
|----|------|------|------|
| A | 三件套审计 | 缺口清单 | 权重/训练入口/评估产物逐项有或无 |
| B | 分层定界 | 决策层不导入 torch | 无 torch 环境可导入并跑决策测试 |
| C | 数据层 | 检测集 + ROI 分类集 | 标签映射/裁剪口径与推理一致 |
| D | 权重契约 | 权重包（state_dict + meta） | 重建后输出与训练端一致 |
| E | 两段训练 | 检测器 + 分类器 | 验证召回/准确率可复跑 |
| F | 真权重评估 | 评估 JSON | 一对一匹配 + 联合标定 + 归因 |

> **为什么先审计三件套，而不是先写训练脚本？** 「有 models.py / 有 torch 依赖」与「有可用的已训练模型」是两件事。权重文件、训练入口、评估产物三件套是能力声明的最小证据；缺哪件补哪件，能避免为已有训练链的样例重复造一套会漂移的实现。

## 3. 何时使用本技能

触发信号：

- 用户说「这个目录提供已经训练好的模型」，但目录里没有权重文件
- 样例 README 写着「不含训练脚本/数据管线/权重下载」，需要把声明变为事实
- 只有 `CascadeInference`、`build_model` 之类推理/工厂代码，没有训练循环
- 要拿权重做 ONNX/int8/节拍试点，但当前只有随机初始化
- 复现论文/调研包的训练配方，需要最小可跑实现

不适用：

- 已有完整训练框架（MMDetection、YOLO 官方仓库）且只需改配置
- 只做推理封装、不涉及权重来源
- 需要分布式训练/大规模数据管线（本技能只交付最小闭环）
- 无标注数据且无法生成合成数据（先解决数据来源）

## 4. 三件套审计（决策树）

```
声称「已训练 / 模型可用」
├─ 有权重文件？（*.pt/*.pth/*.onnx/*.ckpt/*.safetensors，排除 .venv）
│   └─ 否 → 缺口 D：权重
├─ 有训练入口？（train*.py / fit / Trainer / 训练 CLI）
│   └─ 否 → 缺口 E：训练
├─ 有评估产物？（eval/report *.json，含数据口径与阈值）
│   └─ 否 → 缺口 F：评估
└─ 三者齐全
    ├─ 权重能加载且结构匹配 → 只需补测试/文档
    └─ 加载失败 → 按缺口 D+E 重建
```

审计命令（只读）：

```bash
# 权重
Get-ChildItem -Recurse -File -Include *.pt,*.pth,*.onnx,*.ckpt,*.safetensors |
  Where-Object { $_.FullName -notlike '*\.venv*' }
# 训练入口与依赖使用点
Select-String -Path src/**/*.py -Pattern 'optimizer|loss.backward|train_dataloader'
# 评估产物
Get-ChildItem -Recurse -File -Filter 'eval*.json'
```

> **为什么用文件事实而不是 README 自述？** README 的「不含训练」可能已经过期，也可能只是作者没写；反过来，目录里有 `models.py` 也不代表能训练。两侧都可能骗人，只有权重文件、训练入口与评估 JSON 是可机械核对的证据。

## 5. 核心步骤

### S0 记录来源与边界

先记录样例路径、目标框架、可用设备、标注格式与敏感度；明确本轮只交付「最小训练闭环」，不承诺产线精度。

### S1 分层定界：决策逻辑不导入 torch

把几何、标定、指标、清单等决策模块与模型/训练模块分目录；决策层禁止 `import torch`，并用 AST 守护测试固化：

- 包 `__init__` 不导入模型/训练子模块
- 守护测试扫描源码，发现 `from __future__ import annotations` 等红线同样拦截
- 无 torch 环境可跑完决策测试

> **为什么要把决策层与训练层分开？** 决策逻辑（阈值、IoU、成本矩阵）在无 GPU 的机器上也要能测；一旦它们导入 torch，CI 与交接环境就被显卡绑架，排障成本从「跑测试」变成「装环境」。

### S2 数据层：检测集与 ROI 分类集

- 检测集：YOLO `cls cx cy w h` → torchvision detection 目标；`cls 0..K-1` 映射为 `1..K`，0 留给背景
- 分类集：`build_roi_records` 生成 tp / fp / gt_jitter / background 四源记录
- 裁剪只做 letterbox，不做像素归一化；归一化交给模型包装
- 切分用同一个 `split_indices(n, val_ratio, seed)`，训练与评估共用

### S3 权重契约：state_dict + meta

权重包至少三个字段：

```python
{"format_version": 1,
 "meta": {"kind": "detector|classifier", "arch": ..., "num_classes": ...,
          "classes": [...], "crop_size": ..., "preprocess": {...}},
 "state_dict": {...}}
```

加载时按 meta 重建结构，并显式记录分类骨干 `backend`（timm/torchvision 同名骨干的 state_dict 不兼容）。分类段保存 backbone 权重，不保存带归一化 buffer 的包装。

> **为什么不能只存 state_dict？** 骨干名、类别数、crop_size、归一化均值共同决定「怎么加载、输入多大、像素怎么缩放」。只存权重时，换台机器加载只能猜；猜错通常不在加载时报错，而在推理结果异常时才暴露。

### S4 检测段训练

- 小输入优先（如 320/480），先证明可训练再谈精度
- 固定 seed；每个 epoch 在验证集上按 IoU≥0.5 做一对一匹配统计召回
- 保存末轮权重，meta 记录训练参数与验证历史
- 没有真实数据时，用高对比合成数据只做链路验证，并在文档标注「指标不代表产线」

### S5 分类段训练：detector-in-the-loop

- 先训练检测段，再用检测器的真实输出构造 ROI（tp/fp/gt_jitter）
- 按 `background_ratio` 追加背景负样本；记录 `observed_mix` 写入权重 meta
- 类别不平衡用 CE 权重补偿；验证集按图像切分，避免同图裁剪泄漏
- GT-oracle 模式仅用于单测分类段，必须在文档标注指标偏乐观

> **为什么分类器必须吃检测器的真实输出？** 级联的真实输入是「检测器给的候选」，不是干净真值。跳过这一步，分类器在 TP 上表现很好，上线后却要面对大量 FP；把 FP 比例写进 meta，才能解释级联的过杀来源。

### S6 真权重评估

- 用权重包重建两段模型，跑级联，收集候选级 `det_score` 与 `P(defect)=1-P(background)`
- 候选与真值按分数做**一对一**匹配，保证召回不被重复候选刷高
- 在 `(τ_det, τ_cls)` 二维网格上按成本矩阵 `C_fn·FN + C_fp·FP` 联合标定
- 输出五项指标、a/b/c/d 归因与逐类召回；逐类召回需说明「要求 argmax 类别正确」
- 报告写入 JSON，含数据口径、权重路径、工作点与耗时

> **为什么阈值要联合标定而不是手调？** 检测阈值与分类阈值互相补偿：单独调一个，另一个的收益会被抵消。成本矩阵把「漏检」与「过杀」的财务口径显式化，标定结果才能被业务复核。

### S7 文档与门禁

- README 增加「训练与权重」章节：命令、权重格式、实测区间与边界
- 性能数字写区间（如 118~185 s）并注明线程/设备，不写单点
- 新增测试：无 torch 时自动跳过；训练冒烟用 1 epoch / 1 iter
- 链接门覆盖 README、SKILL、报告与模式页

## 6. 质量门

| 门 | 判据 | 失败处理 |
|----|------|---------|
| G1 结构 | 决策层可无 torch 导入；`__init__` 不拉 torch | 拆模块、补 AST 守护测试 |
| G2 权重 | 权重可加载、重建输出与训练端一致 | 补 meta/backend/preprocess |
| G3 评估 | 一对一匹配、`n_gt`/`n_images` 正确、口径说明齐全 | 修匹配逻辑，不用重复候选 |
| G4 交付 | 全量测试通过、链接 0 断链、权重/数据已 gitignore | 补测试与忽略规则 |

## 7. 安全检查清单

- [ ] 三件套审计已完成，缺口与动作一一对应
- [ ] 决策层未导入 torch，且有无 torch 环境的导入测试
- [ ] 标签映射与推理端一致（背景类位置、类别数）
- [ ] 权重 meta 含 arch/num_classes/backend/crop_size/preprocess
- [ ] 训练与推理共用同一个归一化包装
- [ ] 训练/验证按图像切分，无同图裁剪泄漏
- [ ] 评估用一对一匹配，召回 ≤ 1
- [ ] 成本矩阵与阈值来源已写入报告
- [ ] 合成数据/随机权重场景已在文档标注指标边界
- [ ] 权重、数据、评估产物均已 gitignore
- [ ] 训练冒烟测试不依赖 GPU，且可跳过

## 8. 错误处理

| 场景 | 处理 |
|------|------|
| 权重加载 state_dict 键不匹配 | 核对 meta.backend/arch；timm 与 torchvision 不混用 |
| 训练 loss 不降 | 先确认标签映射与框坐标；再用 1 张图过拟合验证链路 |
| 检测召回为 0 | 检查输入尺寸下限与缺陷最小可表示短边 |
| 分类背景准确率低 | 增加 FP/背景负样本比例，或延长训练 |
| 评估召回 > 1 | 匹配未做一对一，改用 greedy_match |
| FPR 很高 | 先看成本矩阵；`C_fp` 过小会理性选择高过杀 |
| 无 GPU | 全链路可 CPU 跑；训练用 320 输入与 1 iter 冒烟 |

## 9. Gotchas（补训练链路的常见陷阱）

1. **把训练脚本写进决策层**：几何/标定模块一旦导入 torch，无 GPU 环境整组测试失效。
2. **只保存 state_dict**：换环境加载时架构、类别数、输入尺寸全靠猜。
3. **训练归一化、推理不归一化**：两个脚本单看都正确，偏差只在分布层面出现。
4. **用理想 GT 训练分类器却当作端到端结果**：FP 分布被抹掉，级联指标偏乐观。
5. **召回被重复候选刷高**：同一真值上的多个候选全部计命中，召回可超过 1。
6. **手调阈值代替联合标定**：两个阈值互相补偿，单点调参无法复现。
7. **把单点耗时写进文档**：固定 seed 只能保证指标复现，耗时随负载漂移。
8. **提交权重与数据**：几十 MB 二进制入库会拖慢克隆，且可用一条命令再生。
9. **合成数据指标当产线结论**：高对比色块与真实缺陷分布不同，必须标注边界。
10. **验证集按记录切分而非按图像切分**：同一张图的裁剪会同时进训练与验证。

## 10. 关键参考

| 参考 | 路径 |
|------|------|
| 方法论模式：链路自证 | `docs/retrospective/patterns/methodology-patterns/tools-automation/chain-self-evidencing.md` |
| 七概念方法论编排 | `.agents/skills/seven-concepts-cmd/SKILL.md` |
| 本实践复盘报告 | `docs/retrospective/reports/engineering/feature-development/retrospective-qc-cascade-training-chain-20261214.md` |
| 参考实现 | `apps/samples/qc-cascade-pytorch/src/qc_cascade/{dataset,weights,train_det,train_cls,evaluate}.py` |

## 11. Changelog

- **v1.0.0** (2026-12-14): 初始版本。萃取自 `sc-20261214-qc-train` 固定链路 R→I→K→P→M（事实 28 条、洞察 5 条）；覆盖三件套审计、分层定界、数据/权重契约、两段训练与真权重评估，附 11 项安全清单与 10 条 Gotchas。成熟度 L1（单案例待验证）。
