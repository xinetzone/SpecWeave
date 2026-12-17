---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-edge-vision-cascade-mvp-20261210-verification-repeats-a5"
title: "测量口径统一（A-5）：给早期压测补上多轮与离散度，并撞上一次机器争用"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-edge-vision-cascade-mvp-20261210/verification-repeats-a5.toml"
source: "../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/07-edge-latency-benchmark.md"
---

# 测量口径统一（A-5）：给早期压测补上多轮与离散度

> **一句话**：07/08/09 章的数字是**单轮**测出来的，而 13/14 章后来自己证明「单轮可差 2 倍」。
> 这轮把 `--repeats` 推广到 CPU 两件套并补了离散度字段——然后复测时正赶上机器被别的进程占用，
> **得到一个比"重新测一遍"更有用的结论：多轮修不了系统性偏移，离散度才是唯一的免检信号。**

## 1. 为什么必须先统一口径

| 章节 | 当时的测法 | 后来被自己的实测打脸 |
|---|---|---|
| 07 章（整链路） | warmup 3 + 计时 12 轮，**跑一次**报 P95 | 13 章 F-086：同一配置单轮可差 2 倍（torch b1：24.37 vs 11.43 ms） |
| 08 章（分类 int8） | 同脚本，单轮 | 同上 |
| 09 章（检测 ONNX） | 同脚本，单轮 | 同上 |
| 13/14 章 | 交替测量 + 多轮中位 + 离散度上报 | —— |

也就是说：**包内前三分之一的数字精度低于后三分之一**，但读者看不出来，因为早期表格没写离散度。
A-5 要解决的就是这个"口径分层"。

## 2. 改了什么（只做加法）

| 改动 | 位置 | 兼容性 |
|---|---|---|
| `summarize_rounds()` | `bench.py` | 新增：把「每轮一个 P95」压成跨轮中位 + 离散度 |
| `merge_repeats()` | `bench.py` | 新增：合并多轮结果，旧键位（`pre_ms/det_ms/cls_ms/total_ms.*`）含义不变 |
| `interleaved()` | `bench.py` | 新增：第 1 轮正序、第 2 轮倒序……把漂移摊到每个组合 |
| `bench --repeats N` | `bench.py` | 默认 1，行为与旧版一致 |
| `bench_ort --repeats N` | `bench_ort.py` | 同一轮内**变体顺序也翻转**，避免某个变体总在最后跑 |
| 新字段 | JSON | `repeats`、`rounds`、`p95_rounds`、`p95_spread_pct` |

旧产物仍可解析：07/08/09 章引用的 JSON 不需要改，只是缺少新字段（渲染时按"无离散度"处理）。

测试：新增 5 项（中位与离散度、拒绝空输入、旧键位保持、交替正倒序、markdown 仅多轮才显示离散列），
全量 **147 passed / 1 skipped**。

## 3. 复测撞上机器争用（这一节才是重点）

跑 `--repeats 3` 与 `--repeats 1` 各一次，同一台机器、同一份代码：

| 口径 | 检测段 P95 | 端到端 P95 | 相对 07 章基线（225.9 ms） |
|---|---|---|---|
| 07 章安静基线 | 173.8 ms | 225.9 ms | 1.00× |
| 当日单轮 | 611.9 ms | 817.9 ms | **3.62×** |
| 当日 3 轮交替中位 | 750.8 ms | 998.1 ms | **4.42×**（998 / 706 / 1132） |

现场证据（6 秒 CPU 增量采样）：`python` 96.6%、`find` 82.6%、`WorkBuddy-app` 115.1%、
`LenovoPcManager` 78.4%，合计约 **380% CPU**——机器上有别的任务在跑。

### 三条结论

1. **多轮中位修不了系统性偏移**。3 轮中位（998 ms）比单轮（818 ms）更差，因为争用在测量期间还在加重。
   多轮解决的是随机噪声与缓慢漂移，不是"机器被占了 4 倍算力"。
2. **离散度是唯一能自曝失效的信号**。争用下 7/7 组合跨轮离散 **18.2%~43.2%**，全部 >15%。
   15 章的 `SPREAD ≤ 100%` 门禁拦不住 42.7%（阈值本就宽），所以补一条实践门槛：
   **离散度 ≤15% 才允许把数字写进结论**。
3. **今天的数字不许覆盖历史基线**。受争用产物以 `20261210-contended-cpu-invalid.json` 入库
   （文件名带 `invalid`、JSON 内有 `note`），只作为"离散度能提前暴露测量无效"的证据。

## 4. 交付

- 代码：[bench.py](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/src/qc_cascade/bench.py)、[bench_ort.py](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/src/qc_cascade/bench_ort.py)
- 反面样本：[contended-cpu-invalid.json](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/bench/results/20261210-contended-cpu-invalid.json)、[classifier-int8-contended.json](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/bench/results/20261210-classifier-int8-contended.json)
- 章节：[07 章 §6 测量环境前提](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/07-edge-latency-benchmark.md)（新增 F-088/F-089）
- 脚本说明：[bench/README §2.5](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/bench/README.md)

## 5. 残留（未完成，如实登记）

| 项 | 状态 | 触发条件 |
|---|---|---|
| 07/08/09 章的**安静基线复测** | ⏳ 阻塞于机器空闲窗口 | 外部进程 CPU 合计 <10% 时重跑 `--repeats 3`，离散 ≤15% 才替换数字 |
| fp16 的长跑（14 章 §9 待办） | ⏳ 未做 | 同一次空闲窗口一起排期更省事 |
| 800+P2 那格未解释的逆序（10 章 §6.4） | ⏳ 需安静机器复核 | 同上 |

三项都指向同一件事：**需要一段机器空窗期**。这也解释了为什么"多测几次"不能替代"在正确环境测一次"。
