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

## 3. 结果

见 [结果 JSON](results/20261210-cpu-4threads.json) 与调研包 [07 章：边缘节拍实测](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/07-edge-latency-benchmark.md)。

一句话结论：**A 档最轻组合在此 CPU 上端到端 P95 ≈ 226 ms，远超 50~80 ms 的产线预算；检测段是主要成本，不是分类段。**

## 4. 复现注意事项

- 首次运行会因模型初始化（随机权重）慢 1~3 s，属于正常现象，已被 warmup 吸收。
- 同一配置两次运行的差异可达 20%~60%（热机、后台进程、电源策略）；对比不同组合时应在同一次运行内完成，不要跨运行比较。
- 边缘目标机请务必实测：把 `--threads` 设为目标机的物理核数，并固定电源策略（性能模式 / 关睿频会显著改变结果）。
- 本压测不含相机采集、图像解码（JPEG）与网络传输，落地预算需另加这几段。
