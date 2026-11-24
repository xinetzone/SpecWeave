# 直出 ONNX：绕过 torch 的发射通道

> 本文件是 `graph-shot-to-onnx` 的 L2 参考。核心命题：**"把图转成 onnx"的最小充分产物是"算子图 + 不参与语义的权重"，PyTorch 只是达成它的一条远路。**

## 1. 为什么需要这条通道

`spec_to_torch.py` 产出的是 `.py` 源码，要拿到 `.onnx` 仍需 `torch.onnx.export`——Windows 上 torch 安装体积 2GB 起，且导出形态随 `dynamo` 开关漂移（见 SKILL Gotcha 7）。

但目标物其实是 `ModelProto`：节点列表 + 连线 + 初始化器。只要规格里有 block/links，就能直接用 `onnx.helper` 拼出来。`spec_to_onnx.py` 依赖面只有 `onnx` + `numpy`（约 20MB），无论文、无 GPU、无 autograd。

> **为什么这不违反"不许伪造 protobuf"？** 那条禁令针对的是**宣称等价却无从证明**。本通道的产物自带 `doc_string` 写明 `level=L1 / ops are placeholders / weights are synthetic`，并且只承诺四个可对账的结构量（列数、分叉、汇合、节点数）。宣称范围与证据范围一致，就不是伪造。

## 2. 模板 → 算子映射（L1 占位语义）

| spec `seq` 记号 | 发射的 ONNX op | 属性 | 说明 |
|---|---|---|---|
| `conv` | `Conv` | kernel 3 / pads 1 / stride 1 / 无 bias | 通道 `C→C`；首块用源图 `in_ch`（默认 3） |
| `norm` | `InstanceNormalization` | epsilon 1e-5，scale=1、B=0 | 见 §6 Gotcha：**不能用 BatchNorm** |
| `act` | `Relu` | — | 图中两个相邻灰块按两连 Relu 展开 |
| `pool` | `MaxPool` | kernel 2 / stride 2 | 会改变空间尺寸，规格里须有对应块 |
| `reshape` | `Identity` | — | pad/resize/reshape 在 L1 不可考，退化为恒等而非猜测 |
| `agg` | `Identity` / `Add` 链 | — | 单入边→Identity；n 入边→n-1 个 `Add` |

**块 id 会成为节点名**（`stem/u3/Conv`），因此 id 只允许 `[A-Za-z0-9_]`；脚本已对 `/` 做替换。

## 3. 汇合展开与节点数口径

一个 4 入边的汇聚块发射 `3 个 Add + 1 个 Identity(agg)`。这导致两套口径并存：

```
模板展开（spec_lint 口径）        = Σ len(template.seq) × repeat          = 188
发射预算（spec_to_onnx 口径）     = 模板展开 + Σ max(0, 入边数-1)          = 191
```

差值恒等于**汇合点的 (入边数−1) 之和**，本案例 = 3。`--verify` 会同时打印两个数并断言 `实生成 == 发射预算`——这条断言是防"展开规则与预算函数各自漂移"的护栏，而不是防源图判读错误。

> **为什么把差额写出来而不是让两边相等？** 让 `spec_lint` 也去算 Add 链，等于把发射规则塞进校验器：一旦发射规则改动（比如汇合改用 Concat），校验器会跟着"自动正确"，也就同时失去了独立校验的能力。

## 4. 确定性权重

```python
phase, freq = sha256(seed_tag|block|unit|W)[:8] 拆成相位与频率
flat = sin(arange(n) * freq + phase) * 0.02
```

不用 `numpy.random`：`Generator` 的比特流稳定性只承诺同一版本内，升级 numpy 会让"两次运行哈希相同"这条验收假失败。正弦哈希与版本无关，实测同参数两次输出 **sha256 完全一致**（`d2405b8c63c8de48`）。

`--seed-tag` 只换权重不换拓扑：换 tag 后 V4 的算子分布与节点数必须逐项相同——这本身就是一次"权重与结构解耦"的验证。

## 5. 四级验收 V1–V4

| 级 | 检查 | 命令/判据 | 失败含义 |
|---|---|---|---|
| **V1** | `onnx.checker.check_model(full_check=True)` | 不抛异常 | 图非法（缺属性/类型不符/算子未注册） |
| **V2** | `onnx.shape_inference.infer_shapes` | 输出 `[1,C,H,W]` 与 `--channels/--hw` 一致 | 通道在某处走丢（多为汇合后未回到 C） |
| **V3** | `onnxruntime.InferenceSession` 真跑一次 | 形状对、`np.isfinite` 全真 | 数值爆掉（权重尺度或归一化参数错） |
| **V4** | 结构对账 | `实生成 == 预算` 且生成数与目测数偏差 ≤ tol | 展开漂移 / motif 重复次数估错 |

四条全绿才 `VERIFY_OK` 且退出码 0。**V3 只证明"能跑"，不证明"跑得对"**——这是本通道的宣示边界，写在产物 `doc_string` 里。

版本由 `--profile` 两档决定，可被 `--opset` / `--ir` 单独覆盖（都接受整数或 `latest`）：

| profile | opset | ir_version | 求什么 | 适合 |
|---|---|---|---|---|
| `compat`（默认） | 17 | 10 | 字节稳定 + 旧 runtime 可读 | 复跑回归、要给别人的老 ORT/老 Netron 打开 |
| `latest` | 当前包的最高值（实测 28） | `onnx.IR_VERSION`（实测 14） | 用上当前包支持的最高版 | 只想让产物是"最新版"、工具链都在新版本 |

**为什么默认不跟着 onnx 包升级走？** opset 若随包漂移，同一份 spec 在不同机器/不同时间会生成不同字节，"两次运行哈希相同"这条验收立刻失效。要最新就显式要 `--profile latest`。

**实测（opset 17/ir 10 vs 28/ir 14，同一 spec、32 通道）**：

| 指标 | compat | latest | 结论 |
|---|---|---|---|
| 节点数 / 初始化器 | 191 / 113 | 191 / 113 | **不变** |
| 算子分布 | Relu 74 / Conv 39 / Identity 38 / InstNorm 37 / Add 3 | 同左 | **不变** |
| 文件字节 | 1,432,915 | 1,432,915 | 恰好同长（版本号都是单字节 varint） |
| sha256 | `d2405b8c63c8de48` | `95cbab6ad79caa2b` | 只有版本字段不同 |
| ORT 1.32.0 加载 | ✅ | ✅ | `1×32×64×64`、finite |

即：**本图这套算子（Conv/InstanceNorm/Relu/Identity/Add）在 opset 17→28 之间没有分解变化**，节点数对账跨档仍成立。但这个结论只对这套算子负责——别把它推广成"换 opset 不会变形态"，Gotcha 里的反例仍然有效。

`onnxruntime` 一侧固定 `CPUExecutionProvider`；`latest` 档的 IR 14 需要较新的 runtime（本机 1.32.0 实测可载），给老 runtime 用时改回 `--profile compat`。

## 6. Gotchas

1. **`onnx>=1.23` 的默认域里没有 `BatchNorm` schema。** 实测 `onnx.defs.get_schema('BatchNorm')` 抛 `SchemaError`，`checker` 报 `No Op registered for BatchNorm with domain_version of 17`。归一化占位改用 `InstanceNormalization`（since 6，全 opset 可用）。这不是本脚本的 bug，是上游算子集的变更——遇到同类报错先 `get_schema` 探一下，别急着改 opset。
2. **`--out` 省略时脚本只打印摘要**，不落盘；这是有意的 dry-run 位，用来先确认 `预算节点/源/汇` 三项再决定是否生成。
3. **首块通道取自 `source.channels`（缺省 3）**，不是 `--channels`；否则 Conv 的 `W` 形状与图输入 `[1,3,H,W]` 不匹配，V1 会过得去、V3 直接崩。
4. **`--hw` 决定全部空间尺寸**；规格里没有分辨率信息，64 只是让 V2/V3 有个具体形状可对。真实尺寸不可考时不要把它写进交付结论。
5. **产物是结构克隆，不是"压缩后的模型"**：权重是合成值，精度无意义；把它接进推理链路得到的是随机输出，不是原模型行为。
6. **"包是最新版"与"模型是最新版"是两件事。** `pip index versions onnx` 报 `LATEST = INSTALLED` 时没有可升级项；想升的是产物里的 `opset_import` 与 `ir_version`。反过来，包升级也可能**降低**可用算子（见 Gotcha 1 的 BatchNorm），所以升包之后必须重跑一遍 V1–V4，不能只看 pip 的 "Successfully installed"。

## 7. 什么时候仍该走 torch 通道

- 需要在骨架上继续训练 / 反向传播；
- 需要按规格再叠加自定义算子或动态 shape；
- 需要 `state_dict` 命名与既有代码对齐。

纯"要一个能在 Netron 打开、能 ORT 加载、拓扑对得上的 .onnx"时，直接走本通道更快也更可复现。
