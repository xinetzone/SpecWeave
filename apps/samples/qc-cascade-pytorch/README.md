# qc-cascade：工业质检「检测 + 分类」两段级联参考实现

把 [工业质检 MVP：检测+分类双段级联](../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md) 第 04 章的骨架落成可运行代码：**检测段只买召回，分类段承担精确率，两段阈值用业务成本矩阵联合标定**。

## 1. 这套代码要证明的三件事

| 结论（来自调研包） | 代码里的落点 | 可验证方式 |
|---|---|---|
| 接缝质量决定级联成败 | `manifest.build_roi_records` 用「检测器真实输出」构造分类器训练集（TP / FP / 抖动 / 背景四源） | `tests/test_manifest.py` |
| 阈值必须联合标定 | `calibration.calibrate_joint` 在 `(τ_det, τ_cls)` 二维网格上最小化 `C_fn·FN + C_fp·FP` | `tests/test_calibration.py` |
| 漏检必须可归因 | `metrics.attribute` 把每个缺陷实例归到 a/b/c/d/ok 五类 | `tests/test_metrics.py` |

## 2. 安装与运行

```bash
# 核心层（几何/标定/指标/清单）：只要 numpy
pip install -e .            # 或 pip install -e ".[dev]" 带上 pytest

# 需要真跑推理时
pip install -e ".[torch]"   # torch + torchvision
pip install -e ".[train]"   # 再加 timm（分类段骨干更多可选）

# 冒烟演示：桩模型，不下载任何权重
python -m qc_cascade.cli                 # 级联 + 标定
python -m qc_cascade.cli --mode calibrate  # 仅标定（无需 torch）
```

## 3. 目录

```text
qc-cascade-pytorch/
├── configs/cascade.yaml        # 工作点、成本矩阵、ROI 配比、验收阈值
├── src/qc_cascade/
│   ├── geometry.py             # 外扩 / IoU / letterbox 偏移（无 torch）
│   ├── calibration.py          # 二维阈值联合标定（无 torch）
│   ├── metrics.py              # 五项指标 + 归因矩阵（无 torch）
│   ├── manifest.py             # detector-in-the-loop ROI 清单（无 torch）
│   ├── split.py                # 训练/验证切分口径（无 torch，训练与评估共用）
│   ├── evaluate.py             # 一对一匹配 + 候选表 + 联合标定（判据无 torch）
│   ├── dataset.py              # YOLO 检测集 + ROI 分类裁剪集（torch）
│   ├── weights.py              # 权重包保存/加载/结构重建（torch）
│   ├── train_det.py            # 检测段训练（FasterRCNN 微调）
│   ├── train_cls.py            # 分类段训练（detector-in-the-loop ROI）
│   ├── cascade.py              # CascadeInference（torch）
│   ├── models.py               # 检测/分类模型工厂 + 归一化包装（torch）
│   ├── yolox_s.py              # YOLOX-S 规模的单阶段检测器（手写，时延试点用）
│   ├── bench.py                # 整链路分段压测
│   ├── quantize.py             # ONNX 导出 + int8 动态/静态量化 + 保真度
│   ├── bench_ort.py            # 分类段 ONNX/量化试点
│   ├── bench_det.py            # 检测段 ONNX 试点（含 NMS 成本）
│   ├── recall_experiment.py    # 可表示性分析 + 分档召回（无 torch）
│   ├── recall_cli.py           # 分辨率决策 CLI（theory/labels/recall 三模式）
│   └── cli.py                  # 冒烟演示
├── bench/                      # 压测方法学说明 + results/*.json
├── scripts/                    # 产线脚本（分辨率决策 / 合成数据 / 训练流水线）
└── tests/                      # 23 个测试文件
```

**分层原则**：凡是"决策逻辑"（几何、标定、指标、清单）都不导入 torch，所以没有 GPU 的机器也能跑完整个决策链的测试；只有真跑推理的两个模块依赖 torch。

## 4. 用法速览

```python
from qc_cascade import calibrate_joint, compute_cascade_metrics, attribute

# 1) 联合标定：候选级标签，不是图像级
best, rows = calibrate_joint(det_scores, cls_probs, is_defect,
                             n_gt=n_defects, n_images=n_images,
                             cost_fn=200.0, cost_fp=2.0,
                             max_cand_per_image=32)
print(best)   # WorkPoint(tau_det=0.15, tau_cls=0.62, recall=0.97, ...)

# 2) 端到端指标：R_det / R_cls_det / R_cascade / FPR / 候选数
m = compute_cascade_metrics(det_scores, cls_probs, is_defect, n_gt=n_defects,
                            n_images=n_images, tau_det=best.tau_det, tau_cls=best.tau_cls)

# 3) 归因：这次漏检该修检测段还是分类段
attribute(det_boxes, det_scores, gt_boxes, gt_ids,
          cls_probs=cls_probs, pred_ids=pred_ids,
          tau_det=best.tau_det, tau_cls=best.tau_cls)
```

推理：

```python
from qc_cascade.cascade import CascadeInference
from qc_cascade.models import build_detector, build_classifier

det = build_detector("fasterrcnn_mobilenet_v3_large_fpn", num_classes=2)
clf = build_classifier("efficientnet_b0", num_classes=6)   # 最后一类是背景
model = CascadeInference(det, clf, num_classes=6, det_thr=0.15, cls_thr=0.62)
model([image_tensor])[0]   # -> boxes / det_scores / cls_probs / accepted
```

## 5. 测试

```bash
pytest                 # 176 项（175 通过 / 1 跳过）：核心层 + torch 级联/训练/权重路径（未装 torch 时后几组自动跳过）
pytest --cov=qc_cascade --cov-report=term-missing
```

> 首版实测记录（2026-12-09，保留作历史锚点）：Python 3.14.0 + numpy 2.5.5 + pytest 9.2.0 + torch 2.15.0+cpu 下 `51 passed in 6.32s`；
> `python -m qc_cascade.cli` 冒烟输出 2 个候选（第三个 0.08 分被 τ_det 过滤）并给出 414 个工作点的最优解。
> 加入 bench / int8 / 检测段 / 分辨率决策 / 产线脚本 / GPU 路径 / fp16 保真度 / GPU 后处理 / 长跑 / 产线门禁 / P2 头后共 **153 项**（**152 通过 / 1 跳过**，实测 2026-12-11；缺 torch/onnxruntime 时相应组自动跳过）。
> 补齐训练链路（检测段/分类段/权重包/候选标定/合成数据）后共 **176 项**（**175 通过 / 1 跳过**，实测 2026-12-14；缺 torch/onnxruntime/Pillow 时相应组自动跳过）。

## 6. 节拍压测（bench）

```bash
python -m qc_cascade.bench --quick                      # 冒烟，2 次迭代
python -m qc_cascade.bench --iters 12 --threads 4       # 完整版，结果写 bench/results/*.json
```

分四段计时（预处理 / 检测 / 裁剪+分类 / 端到端），报 P50/P95/P99；权重随机初始化，不下载任何权重。详见 [bench/README.md](bench/README.md)。

**本机实测结论（Intel Core Ultra 9 285H，4 线程）**：最轻 A 档组合端到端 P95 ≈ **226 ms**，其中检测段 174 ms（77%）；把分类器换成 `mobilenetv3_small@128` 并把候选降到 k=8 仍要 277 ms。**CPU-only 边缘盒子跑不动两段级联**，需转 GPU 或降级为单阶段——完整数据与决策矩阵见 [调研包 07 章](../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/07-edge-latency-benchmark.md)。

## 7. 分类段 int8 试点（bench_ort）

```bash
pip install onnxruntime onnx          # 试点额外依赖
python -m qc_cascade.bench_ort --quick
python -m qc_cascade.bench_ort        # 结果写 bench/results/*-classifier-int8.json
```

导出分类段为 ONNX → 准备图（BN 折叠）→ 动态/静态 int8 量化 → 与 torch fp32 对照延迟与保真度。

**实测结论（同一台机器、4 线程、k=8、crop=128）**：分类段 `mobilenetv3_small` 从 torch 12.6 ms 降到 ORT fp32 3.3 ms，但 **int8 没有加速**（动态量化反而慢，最差是 `@224,k=8` 的 78.8 ms vs 9.8 ms）；端到端仍 186 ms，因为检测段占 93%。详见 [调研包 08 章](../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/08-classifier-int8-pilot.md)。

## 8. 检测段 ONNX 试点（bench_det）

```bash
python -m qc_cascade.bench_det --quick
python -m qc_cascade.bench_det        # 结果写 bench/results/*-detector-onnx.json
```

用 [yolox_s.py](src/qc_cascade/yolox_s.py)（手写 YOLOX-S **规模**实现，9.86M 参数，非官方权重）测「检测段换单阶段 + ORT + int8」的时延。

**实测结论**：@640 ORT fp32 64~148 ms、int8 静态 25~55 ms；@416 int8 静态 **15~17 ms**（唯一稳定 <50 ms）。检测段 int8 有效（2.4~4.1×），与分类段结论相反。另：NMS 在 8400 个原始预测上要 47~52 ms，**必须先阈值筛选再 NMS**（1000 候选 → 0.68 ms）。详见 [调研包 09 章](../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/09-detector-onnx-pilot.md)。

## 9. 输入分辨率决策（recall_experiment）

**产线一条命令**（不写代码也能用，报告+退出码）：

```bash
python scripts/check-resolution.py --labels data/labels --images data/images
# 退出码 0=小输入可用 / 2=不可用 / 3=数据有问题；详见 scripts/README.md
```

模块级用法：

```bash
python -m qc_cascade.recall_experiment --theory 1280x960 640x480 --imgsz 416 640 800
python -m qc_cascade.recall_experiment --labels data/labels --images data/images --imgsz 416 640
python -m qc_cascade.recall_experiment --recall gt.json pred.json
```

阶段 1 用标签尺寸直方图 + stride-8 网格算「可表示覆盖率」（**不需要训练权重**），判定有两条线：**绝对线**（小输入覆盖率须 ≥98%）+ **相对线**（大→小下降 ≤2%），两者都不满足才算 `adopt_small`；两条都不满足则报 `insufficient_resolution`（别在尺寸里选）。阶段 2 用 `recall_by_bucket` 做双分辨率实测召回（每类 + 每尺寸分档）。

**关键公式**：原图缺陷最小可表示短边 = `1.5 × 8 × max(W,H) / imgsz`。1280×960 相机下，416 要求 ≥ 36.9 px、640 要求 ≥ 24.0 px。详见 [调研包 10 章](../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/10-input-resolution-decision.md)。

## 9.5 800 输入与 P2 头实测（p2_head）

```bash
python -m qc_cascade.p2_head --sizes 416 640 800 --iters 20 --rounds 5
```

同一 harness 测「base（stride 8/16/32）」与「+P2（stride 4）」在 416/640/800 三档的代价：

| 输入 | 变体 | 候选数 | 最小可表示 | ORT int8 静态 |
|---|---|---|---|---|
| 640 | base | 8400 | 24.0 px | **26.8 ms** |
| 640 | +P2 | 34000 | 12.0 px | 33.6 ms |
| 800 | base | 13125 | 19.2 px | **30.9 ms** |
| 800 | +P2 | 53125 | 9.6 px | 44.4 ms |
| 416 | +P2 | 14365 | 18.5 px | **20.8 ms** |

结论：**想降最小可表示短边，优先升输入（800 便宜），P2 的候选数 ×4 代价更大**；但"416+P2"在同等
可表示性下比 800 更快，是被低估的一档。详见调研包 [10 章 §6](../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/10-input-resolution-decision.md)。

## 10. GPU 路径与加速栈边界（bench_gpu / fp16_fidelity / gpu_postprocess）

需要独立的 `.venv-gpu`（`torch 2.15.0+cu134` + `onnxruntime-gpu`），CPU 侧 `.venv` 不装 CUDA 轮子：

```bash
python -m qc_cascade.bench_gpu --batches 1 8 32 --iters 40 --warmup 10 --repeats 3
python -m qc_cascade.fp16_fidelity --images <真实图目录> --limit 32
python -m qc_cascade.bench_det --device cuda --batch 1 8 32 --repeats 3
python -m qc_cascade.gpu_postprocess --candidates 8400 1000 300 --streams 1 2 4 --rounds 5
```

**实测结论（RTX 5050 Laptop 8 GB / sm_120 / 75 W）**：

- 单图无优势但批处理碾压：@416 batch32 fp16+CL 29.77 ms → **1074.8 图/秒**（CPU int8 只有 68.7）；
- **ORT-CUDA 与 torch eager 的胜负取决于 batch**：单图 8.72 vs 11.43 ms（快 24%），batch32 151.9 vs 123.1 ms（慢 23%）；
- **后处理是主成本**：设备端 NMS 8400 候选 3.67 ms，拷回主机 51.74 ms（14×）；候选压到 1000 → 0.54 ms；
- **多流不扩吞吐**：1/2/4 条流 102.9 / 96.8 / 104.4 图/秒，多相机要聚合成 batch；
- **测量纪律**：GPU 频率漂移会让「先跑基线再跑优化」得出相反结论（同配置跨轮差 2 倍），必须交替 A/B + 多轮中位 + 报离散度。
- **一条命令判节拍**：`python scripts/check-line-readiness.py --long-run <长跑 JSON> --beat-ms 80`，把长跑判定、离散度、热降频、NMS 位置、锁频、预算六项合成 `commit_ok / needs_adjust / cannot_commit`，退出码 0/2/3 可直接接 CI（见调研包 15 章）。
- **长跑推翻「轻载更稳」**：`long_run` 10 分钟实测，串行单图 P95 在 8.3~33.8 ms 摆动（离散度 182%，dGPU 在间隙掉到 307 MHz），满载批处理却稳在 50.1~52.9 ms（离散度 5.6%，功耗墙当了锁频器）——节拍承诺必须来自长跑，且承诺值取 P99。

完整数据见 [bench/README.md](bench/README.md) 的结果登记与调研包 [11 章](../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/11-gpu-path.md)、[12 章 fp16 保真度](../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/12-fp16-fidelity.md)、[13 章 GPU 加速栈边界](../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/13-gpu-stack-limits.md)。

## 11. 边界（明确不做什么）

- **含最小训练链路**（`train_det` / `train_cls` / `weights` / `evaluate`），但**不含产线级数据管线**：数据增强、难例挖掘、学习率调度、分布式训练仍需按调研包第 04 章的配方补齐。合成数据只用于打通"训练 → 权重 → 级联 → 标定"这条链，指标不代表真实产线表现。
- **默认不下载权重**：冒烟演示与默认训练都可离线完成；只有显式传 `--pretrained-backbone` / `--pretrained` 才使用 ImageNet 预训练骨干（需联网或本地缓存）。
- **不含**许可证判断：检测段选型以调研包第 02 章的红绿灯为准（`ultralytics` 默认 AGPL-3.0，本工程默认走 torchvision + timm 的 BSD/Apache 组合）。
- 成本矩阵、验收阈值为示例值，落地必须换成你方财务与产线口径。

## 12. 训练与权重（train）

第 1~10 章验证的是「级联决策链」；本节补齐 **训练 → 导出权重 → 真权重评估**，让级联
不再只能跑桩模型。默认用可复现的合成数据打通链路，换成真实数据只需替换 `images/` 与
`labels/`（YOLO 格式）。

### 12.1 一条命令跑完

```bash
# 完整档：合成 32 张训练图 + 12 张验证图，检测段 8 epoch、分类段 6 epoch
python scripts/train-pipeline.py --pretrained

# 冒烟档：8/4 张、2 epoch、每 epoch 2 iter（分钟级之内）
python scripts/train-pipeline.py --quick
```

产物：`artifacts/detector.pt`、`artifacts/classifier.pt`、`artifacts/eval.json`。`data/` 与
`artifacts/` 已在 `.gitignore` 中，不会入库。

### 12.2 分步执行

```bash
# 1) 合成数据（PNG + YOLO 标签 + dataset.json 清单）
python scripts/make-synthetic-data.py --out data/synthetic --train 32 --val 12 --num-classes 3

# 2) 检测段：YOLO 标注 → FasterRCNN 微调（默认 320/480 输入；--pretrained-backbone 可选）
python -m qc_cascade.train_det --images data/synthetic/images --labels data/synthetic/labels \
    --out artifacts/detector.pt --num-defect-classes 3 --epochs 8

# 3) 分类段：detector-in-the-loop ROI（tp/fp/gt_jitter/background 四源）
python -m qc_cascade.train_cls --images data/synthetic/images --labels data/synthetic/labels \
    --detector-weights artifacts/detector.pt --out artifacts/classifier.pt \
    --num-defect-classes 3 --epochs 6

# 4) 真权重评估：候选表 → (τ_det, τ_cls) 联合标定 → 五项指标 + 归因
python -m qc_cascade.evaluate --images data/synthetic/images --labels data/synthetic/labels \
    --detector-weights artifacts/detector.pt --classifier-weights artifacts/classifier.pt \
    --out artifacts/eval.json
```

### 12.3 权重包格式

`torch.save` 的 dict，三个字段：

| 字段 | 内容 |
|---|---|
| `format_version` | 当前为 1；加载时严格校验，不匹配直接报错 |
| `meta` | `kind`（detector/classifier）、`arch`、`num_classes`、`classes`、`crop_size`、`preprocess`、训练参数与指标 |
| `state_dict` | 骨干权重（分类段只存 backbone，归一化在 `NormalizedClassifier` 包装里） |

加载入口：`qc_cascade.weights.build_detector_from_checkpoint` /
`build_classifier_from_checkpoint`。分类段元数据显式记录 `backend`（timm/torchvision）——
同名骨干在两套实现间 state_dict 不兼容，加载时不允许"自动猜"。

### 12.4 关键设计

- **训练与推理共用预处理**：`RoiCropDataset` 只做 letterbox，不归一化；归一化绑定在
  `NormalizedClassifier` 上，避免"训练时归一化、推理时忘了"的分布漂移。
- **切分口径唯一**：`split.split_indices` 同时被训练与评估调用，验证集不会错位。
- **一对一匹配**：`evaluate.greedy_match` 保证同一真值只记一次命中，召回不会被重复候选刷高。
- **标签映射**：YOLO `cls 0..K-1` → 检测标签 `1..K`（0 是 torchvision 背景）；分类段
  `num_classes = K + 1`，背景固定最后一类。
- **检测段类别数**：`1 + K`（背景 + K 个缺陷类）；评估时会校验检测段与分类段类别数一致。

### 12.5 本机实测（CPU，合成数据，2026-12-14）

环境：Python 3.14.0 + torch 2.15.0+cpu + torchvision 0.29.2，4 线程；数据为
`scripts/make-synthetic-data.py` 生成的 32 训练 / 12 验证（44 张 320×240，91 个缺陷）。
检测段 8 epoch（两次实测 118~185 s），分类段 6 epoch（265~315 s），评估约 3 s
（同一 `.venv`，耗时随机器负载波动；固定 seed 下指标可复现）。

| 阶段 | 指标 | 数值 |
|---|---|---|
| 检测段 | 验证集召回（IoU≥0.5，一对一） | **0.857**（18/21；第 7 轮峰值 0.905） |
| 分类段 | 验证集准确率 | **0.758**（背景类 0.796） |
| 级联 | R_det | 0.857 |
| 级联 | R_cls_det | 0.778 |
| 级联 | R_cascade（类别无关） | **0.667** |
| 级联 | FPR / 候选每图 | 0.346 / 7.45 |
| 标定 | 最优工作点 | τ_det=0.075，τ_cls=0.15 |
| 归因 | a / b / c / d / ok | 4 / 1 / 4 / 0 / 12 |

怎么读这组数：

- **FPR 0.346 是成本矩阵的结果，不是阈值写错**：示例成本 `C_fn=200`、`C_fp=2`（100:1），
  联合标定用 27 个过杀换 7 个漏检；要低过杀就把 `cost.fp` 调大后重标。
- **检测段只买召回**：验证召回 0.857，但每图产出 7.45 个候选，其中约 60% 是 FP
  （分类段权重元数据 `data.observed_mix.fp=0.604`）——这正是分类段存在的理由。
- **分类段是当前瓶颈**：6 epoch 后背景类准确率仍在上升（0.376 → 0.796），约 20% 背景候选
  漏过，导致过杀偏高、逐类召回偏低（0.286 / 0.400 / 0.556）。`R_cascade` 与逐类召回的
  差额来自 5 个"argmax 落在背景、但 P(defect) 仍过阈值"的候选（见报告 `per_class_note`）。
- **归因可用**：4 个纯检测漏检（a_det_miss）指向检测段，4 个分类段判背景（c_cls_background）
  指向分类段欠训，没有错类（d_wrong_class=0）。

**这些数字只证明链路与判据可用，不能当产线指标**：合成图是高对比色块，真实缺陷的纹理、
光照、类别不平衡都会让结果显著变差。换真实数据后按同一命令重跑即可。

## 13. 规范

遵循根 [AGENTS.md](../../../AGENTS.md) 与 [apps/AGENTS.md](../../AGENTS.md)；Python 红线（禁止 PEP 563 样板）由 `tests/test_package_contract.py` 守着。

