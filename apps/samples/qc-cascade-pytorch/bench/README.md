# bench：边缘节拍压测

回答一个问题：**这套两段级联在目标硬件上能不能满足产线节拍（P95）**。

## 1. 怎么跑

```bash
cd apps/samples/qc-cascade-pytorch
# 完整版：7 个组合 + 候选数扫描，结果写 bench/results/*.json
.venv\Scripts\python.exe -c "import sys; sys.path.insert(0,'src'); from qc_cascade.bench import main; raise SystemExit(main(['--iters','12','--threads','4']))"
# 冒烟：2 次迭代、不做扫描
... main(['--quick'])
```

参数：`--iters`（计时轮数）、`--warmup`（预热轮数，默认 3）、`--threads`（torch 线程数，默认 4，模拟边缘盒子的受限核数）、`--out`（JSON 路径）。

## 2. 方法学（为什么这样测）

| 决定 | 理由 |
|---|---|
| 权重全部随机初始化 | 只测算子与内存带宽成本，权重取值不影响前向耗时；同时避免下载几百 MB 预训练权重（本机曾因下载 torch 卡了 2 小时） |
| 分四段计时：预处理 / 检测 / 裁剪+分类 / 端到端 | 只有拆开才知道该优化哪一段；只看端到端会误判（本项目实测检测段占 70%） |
| 分类段按最坏情况补齐到 `k` 个候选 | 真实候选取自检测器输出；不足 `k` 时补齐，确保测的是"最坏情况下限"而非"通常情况" |
| 报告 P50/P95/P99 而非均值 | 产线堵料由尾延迟决定，均值会掩盖 GC/调度抖动 |
| `torch.set_num_threads(4)` | 边缘盒子通常只有 4 核可用；用 16 核笔记本数据会严重高估 |

### 2.1 GPU 专用：为什么必须交替测量

GPU（笔记本 75 W 功耗墙）的频率随时间漂移，**同配置跨轮可差 2 倍**（NMS 8400 候选：7.02 vs 3.48 ms；
torch 单图：24.37 vs 11.43 ms）。因此：先跑完基线再跑优化，得到的差值可能是漂移而不是优化收益——
本项目实测同一组对比曾得出「ORT 快 43%」「ORT 慢 3%」「ORT 快 24%」三种相反结论。

三个参数把这套纪律固化进脚本：

| 参数 | 归属 | 作用 |
|---|---|---|
| `--repeats N` | `bench_gpu` / `bench_det` | 重复 N 轮；`bench_det` 每轮内交替 torch/ORT，取中位并记录 `spread_pct` |
| `--rounds N` | `gpu_postprocess` | 多流按配置交替（1,2,4,1,2,4…）与 NMS 多轮中位 |
| `--repeats 3` + 报离散度 | 全部 GPU 脚本 | 判据：离散度与差值同量级时，差值不可信 |

### 2.2 长跑：为什么短压测不够

短压测给"可达延迟"，长跑给"承诺延迟"。`long_run` 的做法：预热 5 s → **稳定期 60 s**（频率爬升不计入）
→ 每 30 s 一个窗口连续跑满 → 窗末采 `nvidia-smi` 遥测（时钟/温度/功耗/降频标志）。

四档判定：`stable`（尾段漂移 ≤5%）/ `ramp`（尾段更快：前段是爬升期）/ `drift`（尾段慢 5%~15% 或热降频）/
`unusable`（尾段慢 >15%）。**功耗墙稳压型降频（`sw_power_cap`）不算劣化**——实测批处理路径 18/20 采样点
报它，P95 离散度只有 5.6%；热降频（`sw_thermal`/`hw_slowdown`）才是坏信号。

## 2.5 多轮交替测量（`--repeats`）

`bench` 与 `bench_ort` 都支持 `--repeats N`：

```bash
python -m qc_cascade.bench     --repeats 3 --iters 12
python -m qc_cascade.bench_ort --repeats 3 --iters 12
```

行为：每段报「跨轮中位 + 离散度」。默认 `--order grouped`（同组合连跑 N 轮），因为同一批里混着 200 ms 与 4000 ms 的组合时，交替会把重组合的热/内存状态带进轻组合的下一轮（实测 A 档三轮 247/492/556 ms vs 单独测 217/216/217 ms）。`--order interleaved`（轮次正倒序交替）只用于**量级相当**的一组对比，例如 bench_ort 里同一 (骨干, crop, k) 下的四个变体
（`p95_rounds` / `p95_spread_pct`）。JSON 结构只加字段、不改旧键，07/08/09 章引用的旧产物仍可解析。

经验门槛：**离散度 ≤15% 才允许把数字写进结论**；>15% 说明这台机器此刻不合格，应重测。
2026-12-10 的三轮实验给出理由——两次受争用的复跑，头部组合端到端 P95 分别是安静基线的
3.62×（单轮）与 4.42×（3 轮中位），而 3 轮中位**比单轮更差**：争用是系统性偏移，多轮修不了。

## 3. 结果

| 脚本 | 内容 | 结果文件 |
|---|---|---|
| `qc_cascade.bench` | 整链路分段延迟（预处理/检测/裁剪+分类/端到端），7 个组合 + 候选数扫描 | [results/20261210-cpu-4threads.json](results/20261210-cpu-4threads.json) |
| `qc_cascade.bench_ort` | 分类段 ONNX/量化试点：torch fp32 vs ORT fp32 vs int8 动态/静态，含保真度 | [results/20261210-classifier-int8.json](results/20261210-classifier-int8.json) |
| `qc_cascade.bench_det` | 检测段 ONNX 试点：YOLOX-S 规模模型的 torch/ORT/int8 + NMS 成本 | [results/20261210-detector-onnx.json](results/20261210-detector-onnx.json) · [run3](results/20261210-detector-onnx-run3.json) |
| `qc_cascade.bench_gpu` | GPU 路径：检测/分类/端到端/双流/fp16 保真度，batch 1~32 | [results/20261210-gpu.json](results/20261210-gpu.json) |
| `qc_cascade.fp16_fidelity` | fp16 真实权重保真度（ImageNet + COCO + 真实图片，三档判定） | [results/20261210-fp16-fidelity.json](results/20261210-fp16-fidelity.json) |
| `qc_cascade.bench_det --device cuda` | ORT CUDA EP vs torch eager，`--repeats` 交替测量 | [results/20261210-detector-ort-cuda.json](results/20261210-detector-ort-cuda.json) |
| `qc_cascade.gpu_postprocess` | 设备端/主机端 NMS、预筛、1/2/4 流吞吐与显存 | [results/20261210-gpu-postprocess.json](results/20261210-gpu-postprocess.json) |
| `qc_cascade.p2_head` | 800 输入与 P2 头实测：候选数、最小可表示短边、int8 延迟 | [results/20261210-p2-head.json](results/20261210-p2-head.json) |
| `qc_cascade.long_run` | 长跑稳定性：窗口化 P95 曲线 + nvidia-smi 遥测 + 四档判定 | [ort-640x1](results/20261210-long-run-ort-640x1-clean.json) · [ort-640x1 干扰轮](results/20261210-long-run-ort-640x1.json) · [torch-416x32](results/20261210-long-run-torch-416x32.json) |
| `bench --repeats 3 --order grouped`（复测） | 安静窗口复测：7 组合 + 候选数扫描，跨轮中位与离散度 | [results/20261210-cpu-4threads-grouped.json](results/20261210-cpu-4threads-grouped.json) |
| `bench_ort --repeats 3`（复测） | 分类段四变体复测：int8 收益随骨干变号（mobilenet 更慢、efficientnet 快 1.3~1.5×） | [results/20261210-classifier-int8-repeats.json](results/20261210-classifier-int8-repeats.json) |
| `p2_head --rounds 5`（复测） | 640/800 × base/P2 安静窗口 5 轮取最小；首轮那处 torch 逆序消失 | [results/20261210-p2-head-quiet.json](results/20261210-p2-head-quiet.json) |
| ⚠️ 反面样本 | **受外部 CPU 争用，不可作基线**：同一 harness 偏高 3.6~4.4 倍、7/7 组合离散 18~43% | [contended-cpu](results/20261210-contended-cpu-invalid.json) · [contended-int8](results/20261210-classifier-int8-contended.json) |

配套结论文档：调研包 [07 章：边缘节拍实测](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/07-edge-latency-benchmark.md)、[08 章：分类段 int8 试点](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/08-classifier-int8-pilot.md)、[09 章：检测段 ONNX 试点](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/09-detector-onnx-pilot.md)。

三句话结论：

1. **A 档最轻组合端到端 P95 ≈ 226 ms**，远超 50~80 ms 产线预算；检测段占 77%。
2. **分类段 int8 无效、ORT 有效**（同精度 2.5~3×）；分类段压到 3.3 ms 后端到端仍 186 ms。
3. **检测段 int8 有效**：YOLOX-S 规模 @640 int8 静态 25~55 ms、@416 **15~17 ms**；但 NMS 必须先阈值筛选（8400 候选 47~52 ms → 1000 候选 0.68 ms）。

附带实测：**GPU 路径**（`bench_gpu`，RTX 5050 Laptop 8 GB / cu134）单图 12.8~26.3 ms，与 CPU int8 同级；
批处理 32 张 @416 fp16+channels_last 达 **1074 图/秒**（CPU int8 的 15.6 倍）；fp16 在 batch=1 时反而慢 48%；
双流重叠收益 23.4%；显存 batch 32 @640 仅 1.2 GB。详见调研包 [11 章](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/11-gpu-path.md)。

## 4. GPU 路径怎么跑

```bash
# 一次性准备（约 3.5 GB 下载；cu134 轮子在驱动 581.57 上实测可用）
uv venv .venv-gpu --python 3.14
uv pip install --python .venv-gpu\Scripts\python.exe --index-url https://download.pytorch.org/whl/cu134 torch torchvision

# 测量（--repeats 3 取最小 P95 并记录波动）
$env:PYTHONPATH='src'; .venv-gpu\Scripts\python.exe -m qc_cascade.bench_gpu --batches 1 8 32 --iters 40 --warmup 10 --repeats 3
```

结果写 `bench/results/{YYYYMMDD}-gpu.json`；无 CUDA 时脚本返回退出码 2 并给出原因，不会静默产出空数据。

## 5. 复现注意事项

- 首次运行会因模型初始化（随机权重）慢 1~3 s，属于正常现象，已被 warmup 吸收。
- 同一配置两次运行的差异可达 20%~60%（热机、后台进程、电源策略）；对比不同组合时应在同一次运行内完成，不要跨运行比较。
- 边缘目标机请务必实测：把 `--threads` 设为目标机的物理核数，并固定电源策略（性能模式 / 关睿频会显著改变结果）。
- 本压测不含相机采集、图像解码（JPEG）与网络传输，落地预算需另加这几段。
