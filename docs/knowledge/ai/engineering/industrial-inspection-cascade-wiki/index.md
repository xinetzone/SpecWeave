---
okf_version: "0.2"
type: Index
id: "industrial-inspection-cascade-wiki"
title: "工业质检 MVP：检测+分类双段级联（PyTorch 实现调研）"
category: "ai"
description: "面向工业质检/缺陷检测 MVP 的检测模型+分类器选型与联动方案调研：从成本结构的第一性原理推导级联接缝契约，给出模型候选与许可证红绿灯、阈值联合标定与端到端指标、可直接落地的 PyTorch 工程骨架与验收/迭代回路。"
tags: [工业质检, 缺陷检测, 目标检测, 图像分类, 级联, 阈值标定, PyTorch, 模型选型, MVP]
status: "verified"
stale_after: "2027-06-09"
date: "2026-12-09"
last_verified: "2026-12-10"
security_level: "public"
knowledge_type: "conceptual+procedural"
maturity: "L2"
author: "SpecWeave Agent（七概念 F→V→I→E→C，depth=deep）"
source: "https://arxiv.org/abs/2106.08265 | https://www.ultralytics.com/license | https://github.com/huggingface/pytorch-image-models | https://huggingface.co/PekingU/rtdetr_r50vd"
sources: "S01,S02,S03,S04,S05,S06,S07,S08,S09,S10,S11,S12"
summary: "检测+分类在质检 MVP 里不是两个模型叠两层，而是一条两级风险控制链：检测段买召回，分类段买精度，接缝处必须用「检测器真实输出分布」训练并用业务成本矩阵联合标定。本包给出三档候选组合、许可红绿灯（AGPL-3.0 是隐形地雷）、可跑的两段式 PyTorch 骨架与 2 周 MVP 排期。"
generated_by: "SpecWeave Agent / seven-concepts-cmd"
generated_at: "2026-12-09T09:40:00+08:00"
verified_by: "process:seven-concepts-v"
verified_at: "2026-12-09T09:40:00+08:00"
---

# 工业质检 MVP：检测+分类双段级联

> **一句话**：这套 MVP 真正的技术含量不在"选哪个检测器、选哪个分类器"，而在**两段的接缝**——检测段以接近 0.995 的召回把候选交出来，分类段在这个"不完美的候选分布"上做精判；两段阈值必须用**业务成本矩阵**联合标定，而不是各自调 F1。选错接缝，级联反而比单个模型更差。

- **编排**：`/七概念` 创新突破场景，链路 `F→V→I→E→C`，depth=deep
- **场景设定**（用户确认）：视觉图像 / 工业质检缺陷检测；联动形态 = 串联级联（检测裁剪 → 分类精判）；交付落盘 = 根 `docs/`
- **采集时点**：2026-12-09（Asia/Shanghai）；模型/许可信息以当日官方页面为准
- **事实编号**：F-001～F-087（全包全局登记号，按新增顺序顺延，故单章内不连续属正常；当前 87 条、无重号无缺号）；信源 S01～S12，见 [信源登记](references/source-inventory.md)
- **证据等级**：S01/S02 做过页面级抓取核验；S03～S12 为检索级引用（见信源登记表"核验状态"列）。本包未在自有数据上训练任何模型，所有精度评估口径为**方法约定**而非实测结果。

## 0. 先看结论：MVP 该怎么搭

| 决策点 | 结论 | 依据 |
|---|---|---|
| 架构形态 | **两段串联级联**：检测段（高召回）→ 裁剪 → 分类段（高精度） | [01 第一性原理](concepts/01-first-principles.md) |
| 检测模型（快启档） | `YOLOX-S`（Apache-2.0）或 `RT-DETR-R18/R50`（Apache-2.0）；**默认不要**直接上 Ultralytics YOLO | [02 模型候选](concepts/02-model-candidates.md) |
| 分类模型 | `timm` 的 `convnext_tiny` / `efficientnet_b0` / `mobilenetv4_conv_small`（Apache-2.0） | [02 模型候选](concepts/02-model-candidates.md) |
| 冷启动无缺陷样本阶段 | 先用 `PatchCore`（anomalib，Apache-2.0）做无监督粗筛，攒够缺陷标注再切监督级联 | [05 数据与验收](concepts/05-data-and-acceptance.md) |
| 接缝契约 | 分类器必须在**检测器真实输出框**上训练与评估；检测段 FP 必须进分类器负样本池 | [03 级联联动](concepts/03-cascade-linkage.md) |
| 阈值 | 二维网格 + 期望损失最小化（`C_fn/C_fp` 成本矩阵），不用各自最优 F1 | [03 级联联动](concepts/03-cascade-linkage.md) |
| 工程形态 | 两个独立 `nn.Module` + 一个 `CascadeInference` 包装 + 独立导出 ONNX | [04 PyTorch 实现](concepts/04-pytorch-implementation.md) |
| 上线方式 | 影子模式跑 2 周 → 灰度 → 人工复核回路，禁止首日直接拦截产线 | [05 数据与验收](concepts/05-data-and-acceptance.md) |

**六条核心洞察（四元组完整版见各章）**：

1. **级联召回税**：`R_cascade = R_det(τ_d) × R_cls|det`。检测段 0.98 × 分类段在检测器裁剪上 0.93 = 0.911，**低于**单模型 0.95；只有当"分类段带来的过杀下降"抵得上这段召回损失时，级联才成立。
2. **检测段的唯一 KPI 是召回与候选数，不是 mAP**：质检场景检测段应当把阈值压到过检（多交候选），把精确率的活全部交给分类段。
3. **分类器的真实训练分布由检测器定义**：在完美标注框上训练的分类器，线上拿到带偏移/带背景的检测框会掉点——这不是"再训久一点"能解决的，是数据分布错了。
4. **许可证是 MVP 的第一道红线**：Ultralytics YOLO 默认 AGPL-3.0，闭源商用/嵌入设备需要企业许可；这与精度调优无关，且返工成本极高（训练脚本、模型导出、部署链路全要换）。
5. **两个模型的联动必须可归因**：端到端漏检必须能拆成"检测段漏了"还是"分类段否掉了"，否则迭代方向全靠猜。
6. **级联是阶段性最优解，不是终局**：当缺陷类别 ≤ 6~8 且样本均衡时，单阶段多类检测往往已经够用；级联的正当性来自长尾类别、细粒度等级、多属性判定。

## 1. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/01-first-principles
concepts/02-model-candidates
concepts/03-cascade-linkage
concepts/04-pytorch-implementation
concepts/05-data-and-acceptance
concepts/06-adversarial-review-and-actions
concepts/07-edge-latency-benchmark
concepts/08-classifier-int8-pilot
concepts/09-detector-onnx-pilot
concepts/10-input-resolution-decision
concepts/11-gpu-path
concepts/12-fp16-fidelity
concepts/13-gpu-stack-limits
concepts/14-long-run-stability
concepts/15-line-readiness
references/source-inventory
```

| 章节 | 你会在里面看到 |
|---|---|
| [01 第一性原理：为什么是"两段风险控制"](concepts/01-first-principles.md) | 成本矩阵、级联召回税公式、三条可测接缝约束、F 阶段推导 |
| [02 模型候选：检测/分类/无监督三条线](concepts/02-model-candidates.md) | 候选对比表、许可证红绿灯、三档组合（快启/均衡/高精度）、数据集陷阱 |
| [03 级联联动：接缝设计与联合标定](concepts/03-cascade-linkage.md) | 三档联动形态对比、裁剪与样本分布对齐、阈值二维搜索、端到端指标与归因 |
| [04 PyTorch 实现：可跑的骨架](concepts/04-pytorch-implementation.md) | 目录结构、数据契约、训练配方、`CascadeInference` 与标定/评估代码、ONNX 导出与节拍预算 |
| [05 数据与验收：冷启动到上线](concepts/05-data-and-acceptance.md) | 三档数据策略、标注协议、按批次划分防泄漏、MVP 验收指标、影子模式与漂移监控 |
| [06 对抗审查与行动项](concepts/06-adversarial-review-and-actions.md) | 四视角攻击、风险登记表、可复用模式「双段风险控制级联」、2 周 MVP 排期 |
| [07 边缘节拍实测](concepts/07-edge-latency-benchmark.md) | A/B 档 7 个组合的分段 P50/P95/P99、候选数扫描、三条反直觉发现、CPU 不可行后的决策矩阵 |
| [08 分类段 int8 试点](concepts/08-classifier-int8-pilot.md) | int8 动态/静态量化的实测反例、ONNX Runtime 才是 3 倍收益来源、端到端为何仍 186 ms、下一步检测段试点 |
| [09 检测段 ONNX 试点](concepts/09-detector-onnx-pilot.md) | YOLOX-S 规模模型的 ORT/int8 实测（416+int8 = 15~17 ms）、分辨率与量化双杠杆、NMS 必须先阈值筛选 |
| [10 输入分辨率决策](concepts/10-input-resolution-decision.md) | 416 vs 640：可表示性公式与理论表、两段式实验流程、决策表（含切片推理）、三个易踩坑；**§6 补 800 与 P2 头实测**（640+P2 候选数 ×4、800 更省钱、416+P2 被低估） |
| [11 GPU 路径](concepts/11-gpu-path.md) | 显卡实测：单图与 CPU int8 同级、批处理 15.6× 吞吐、fp16 在 batch=1 反而更慢、双流重叠 23%、显存与稳定性 |
| [12 fp16 真实权重保真度](concepts/12-fp16-fidelity.md) | ImageNet+COCO 真实权重下 fp32 vs fp16：Top-1 96.88%、翻转样本 fp32 间隔仅 0.0538、置信度漂移 3.1% 使 19→18、判定 conditional 与小样本陷阱（3 张跑出 safe） |
| [13 GPU 加速栈的边界](concepts/13-gpu-stack-limits.md) | ORT-CUDA 单图快 24%~35% 但批处理慢 15%~28%、设备端 NMS 3.67 ms vs 主机端 51.7 ms、多流吞吐持平（0.94~1.01×）、分块测量的漂移陷阱 |
| [14 长跑稳定性](concepts/14-long-run-stability.md) | 10 分钟长跑三次实测：串行单图 P95 8.3~33.8 ms（离散度 182%）vs 满载批处理 50.1~52.9 ms（离散度 5.6%）；轻载掉频到 307 MHz、功耗墙反成锁频器；nvidia-smi -lgc 无权限 |
| [15 产线就绪判定](concepts/15-line-readiness.md) | 把 11~14 章边界压成一条门禁：六项检查（长跑/离散度/热降频/NMS/锁频/预算）、三态结论、退出码 0/2/3；真实判定示例含 4 路 30 fps 差 72.4 ms |
| [信源登记](references/source-inventory.md) | S01～S12 链接、用途、可信度分级、采集时点 |

> **参考实现**：第 04 章的骨架已落成可运行工程 [qc-cascade-pytorch](../../../../../apps/samples/qc-cascade-pytorch/README.md)——几何/标定/指标/ROI 清单四层不依赖 torch，`pytest` 142 项通过、1 项跳过（Python 3.14 + torch 2.15.0+cpu 实跑；含长跑判定、产线门禁、P2 头几何与候选数）；`python -m qc_cascade.cli` 可直接看联合标定的工作点曲线。

## 2. 适用边界（先确认你在不在里面）

**适用**：图像级质检（表面缺陷、装配缺失、印刷/丝印、焊点、玻璃/织物/金属件等）；缺陷类别 ≥ 3 或存在"类型 × 等级"多属性；有产线节拍约束（单图 ≤ 30~100 ms）；标注预算有限但可增量。

**不适用**：需要亚像素级测量的场景（走传统视觉/量测）；纯纹理型异常且完全没有缺陷标注（先走 PatchCore 单段，不要搭级联）；缺陷类别 ≤ 3 且样本均衡（单阶段检测更省事，见 [01 章判据表](concepts/01-first-principles.md)）。

## 3. 质量门记录（七概念）

| 门 | 判定 | 证据 |
|---|---|---|
| G1 事实无因果词 | 通过 | [信源登记](references/source-inventory.md) 与各章 F 编号事实均为可核验陈述，因果推断集中在"洞察/推导"小节 |
| G2 洞察四元组完整 | 通过 | 六条洞察均含 现象 + 根因 + 影响 + 建议（见各章末"洞察"块） |
| G3 模式可迁移 | 通过 | [双段风险控制级联](concepts/06-adversarial-review-and-actions.md#3-模式萃取双段风险控制级联)含触发条件/核心步骤/反模式/迁移验证 |
| G4 行动项原子化 | 通过 | [2 周排期](concepts/06-adversarial-review-and-actions.md#4-行动项2-周-mvp-排期)每项单一职责、有独立验收标准 |
| V 对抗审查 | 通过 | 魔鬼代言人 / 新人 / 老板 / 未来 四视角，含 1 项结论修正（见 [06 章](concepts/06-adversarial-review-and-actions.md)） |
