# 产线脚本

面向**不写代码的同事**：一条命令出结论，不用装环境、不用训练模型。

## 一条命令：判断「能不能把输入降到 416」

```bash
python scripts/check-resolution.py --labels D:\data\labels --images D:\data\images
```

就这三步：

1. 把 YOLO 标签目录（一堆 `*.txt`）和原图目录换成你的路径；
2. 粘贴执行（用本仓库 `apps/samples/qc-cascade-pytorch/.venv` 的 python 更方便：
   `apps\samples\qc-cascade-pytorch\.venv\Scripts\python.exe scripts\check-resolution.py ...`）；
3. 看终端最后几行，报告默认写到当前目录 `resolution-report.md`。

没有原图、只知道统一尺寸时，用 `--src-size 1280x960` 代替 `--images`。

## 看哪一行

```
## 结论：✅ 可以降到小输入 / ⚠️ 不能降到小输入 / ❌ 两个输入都覆盖不住
```

| 结论 | 含义 | 你该做什么 |
|---|---|---|
| ✅ `adopt_small` | 缺陷够大，416 也看得见 | 可以用 416 + int8（约 15~17 ms），再跑阶段 2 实测召回确认 |
| ⚠️ `keep_large` | 416 丢缺陷，640 还能看见 | 保持 640 + int8（约 25~55 ms），节拍不够就上 GPU |
| ❌ `insufficient_resolution` | 416 和 640 都看不见 | 别在尺寸里选：升到 800、换高分辨率相机、加 P2 头或切片推理 |

报告里还会给缺陷尺寸分布（tiny/small/medium/large）和"最小可表示短边"，可以直接拿去和工艺/品质同事对齐。

## 退出码（给 CI / 交接门禁用）

| 退出码 | 含义 |
|---|---|
| 0 | 小输入可用 |
| 2 | 小输入不可用（含"两个都不够"） |
| 3 | 数据有问题：标签目录不存在、标签为空、标签不是 5 个字段 |

## 常见报错

| 报错 | 原因 | 处理 |
|---|---|---|
| `[错误] 读取标注失败：...` | 路径错 / 目录里没有 `*.txt` | 检查 `--labels` 是否指到 labels 目录（不是 images） |
| `标签行应为 5 个字段` | 标注被 Excalidraw/JSON 等格式污染 | 只放 YOLO 训练用的 `cls cx cy w h`（归一化）标签 |
| `没有读到任何缺陷标注` | 标签文件都是空的（纯背景图） | 确认这批数据里确实有缺陷 |
| 覆盖率算出来 0% | 缺陷极小或 `--src-size` 填错 | 先用 `--theory` 看公式表，核对相机真实分辨率 |

## 只想看公式表（不碰数据）

```bash
python scripts/check-resolution.py --theory 1280x960 640x480
```

## check-line-readiness.py：能不能承诺节拍

```bash
# 读长跑产物 + 单帧预算
python scripts/check-line-readiness.py \
    --long-run bench/results/20261210-long-run-torch-416x32.json --beat-ms 80

# 按相机数与帧率折算预算（4 路 × 30 fps → 8.3 ms/帧）
python scripts/check-line-readiness.py --long-run ... --cameras 4 --fps 30

# 交付评审：把反模式配置一起判
python scripts/check-line-readiness.py --long-run ... --host-nms --candidates 8400
```

六项检查（阈值全部来自调研包 11~14 章实测）：`LONG_RUN`（长跑须 stable）、`SPREAD`（跨窗 P95 离散度
≤100%）、`THERMAL`（热降频阻断，功耗墙稳压不算）、`NMS`（候选数 ≤1000 且在设备端）、`CLOCK`（串行单图
须锁频）、`BUDGET`（承诺 P99 = P99 最大 × 1.2 ≤ 单帧预算）。

退出码：`0` 可承诺 / `2` 需调整后重测 / `3` 不能承诺或产物读取失败。
判据与示例见 [15 章 产线就绪判定](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/15-line-readiness.md)。

## train-pipeline.py：训练 + 真权重评估一条龙

```bash
# 完整档：合成 32 张训练图 + 12 张验证图，检测段 8 epoch、分类段 6 epoch
python scripts/train-pipeline.py --pretrained

# 冒烟档：8/4 张、2 epoch、每 epoch 2 iter
python scripts/train-pipeline.py --quick
```

分四步执行（每步命令都会原样打印，失败即停）：

1. `make-synthetic-data.py` 生成合成数据（PNG + YOLO 标签 + `dataset.json`）；
2. `python -m qc_cascade.train_det` 训练检测段，产出 `artifacts/detector.pt`；
3. `python -m qc_cascade.train_cls` 用检测段真实输出构造 ROI，训练分类段；
4. `python -m qc_cascade.evaluate` 跑真权重级联 + 二维联合标定，写 `artifacts/eval.json`。

`data/` 与 `artifacts/` 已 gitignore，不会入库。换真实数据时把 `--data` 指到含
`images/` 与 `labels/`（YOLO 格式）的目录即可，`--regenerate-data` 不要再传。

## make-synthetic-data.py：可复现的合成数据

```bash
python scripts/make-synthetic-data.py --out data/synthetic \
    --train 32 --val 12 --num-classes 3 --width 320 --height 240
```

只用于打通"训练 → 权重 → 级联 → 标定"链路；高对比色块不代表真实缺陷分布，
据它跑出的指标不能作为选型或验收依据。

## 相关文档

- 方法与判据详解：[10 章 输入分辨率决策](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/10-input-resolution-decision.md)
- 延迟实测数据：[09 章 检测段 ONNX 试点](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/09-detector-onnx-pilot.md)
- 节拍承诺判定：[15 章 产线就绪判定](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/15-line-readiness.md)
