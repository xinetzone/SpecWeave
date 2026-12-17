---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-edge-vision-gpu-path-20261210-insight-extraction"
title: "洞察与萃取：五步口径纪律与 GPU 设备选型"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-edge-vision-gpu-path-20261210/insight-extraction.toml"
source: "../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/11-gpu-path.md"
---

# 洞察与萃取：五步口径纪律与 GPU 设备选型

> 事实编号 F-xxx 引用自[复盘报告](README.md) §1。

## 1. 洞察展开

### I-1 形状决定符号：一次 batch 扫描比十次理论分析有用

| 配置 | batch=1 | batch=32 | 符号 |
|---|---|---|---|
| fp32 | **12.78 ms** | 134.81 ms | 基准 |
| fp16 | 18.95 ms | 79.10 ms | 小批为负、大批为正 |
| fp16+channels_last | 14.58 ms | 71.45 ms | 同上，且在小批时甚至不如 fp32 |

**5-Why 追问**：

1. 为什么 fp16 在 batch=1 更慢？→ 单图卷积无法填满 tensor core，autocast 的进出 cast 与算法选择成为净开销。
2. 为什么 batch=32 就翻盘？→ 同样的调度与 cast 开销被 32 张图摊薄，矩阵规模足够大以命中张量核心路径。
3. 为什么 channels_last 在 batch=8@416 还更慢？→ 内存格式转换本身有代价，特定形状下转换成本超过收益。
4. 为什么不看 FLOPs 预测？→ FLOPs 描述的是理论算力需求，不描述"是否填满执行单元"。
5. 根本原因是什么？→ **加速手段的收益 = 闲置算力被填补的比例 − 该手段自身的固定开销**；当批足够大、闲置比例高时为正，反之可为负。

结论：任何"某手段更快"的说法，缺了形状就是缺了主语。

### I-2 混合归因：8.6× 里有几倍是模型贡献

| 对比 | 数字 | 归因 |
|---|---|---|
| GPU 单阶段 vs CPU 两阶段 | 226.7 → 26.3 ms（8.6×） | 硬件 + 换模型，**不可分** |
| GPU 单阶段 vs CPU 单阶段 fp32 @640 | 171.6 → 12.8 ms（13.4×） | 纯硬件（同模型同输入） |
| GPU 单阶段 vs CPU 单阶段 int8 @416 | 14.55 → 12.78 ms（1.09×） | 纯硬件，**几乎无优势** |

同一件事可以得出 8.6×、13.4×、1.09× 三个数，取决于和谁比。对外汇报若只给第一个数，等于把模型红利冒充硬件红利。

### I-3 效度：0% 与"无法测量"是两种事实

指标要能回答问题，需要前提成立：

| 指标 | 前提 | 本案例 |
|---|---|---|
| Top-1 一致率 | 分类头已训练、logits 有显著间隔 | 随机权重下 0/16 样本有间隔 → **无效** |
| 相对误差 | 输出幅值有代表性 | 有效（2e-4） |
| 吞吐 | 批处理稳态、含预处理 | 有效（但需声明是否含后处理） |

处理方式不是"调参让它好看"，而是把效度检查**做进脚本返回值**：返回 `None` + `confident_samples: "0/16"`，让下游渲染时自然显示"无法测量"。

### I-4 安装语义：声明满足 ≠ 版本正确

```
uv pip install --index-url .../cu134 torch torchvision   → Checked 2 packages in 27ms
uv pip install --index-url .../cu134 --reinstall-package torch --reinstall-package torchvision torch torchvision
                                                          → torch 2.11.0+cu128 → 2.15.0+cu134
```

依赖声明里没有"CUDA 变体"这一维，`torch` 这个要求已被 `2.11.0+cu128` 满足，于是解析器正确地把"换后端"理解成"无事可做"。

**规则**：切换硬件后端 / 本地版本号 / 编译选项时，一律显式重装 + 装后打印版本自证；把 `torch.version.cuda` 或等效字段写进压测 JSON 的 `machine` 段。

## 2. 萃取：实测口径纪律（bench-claim-discipline）

### 2.1 抽象层级

| 候选 | 问题 |
|---|---|
| 「GPU 压测怎么跑」 | 太具体，换设备就废 |
| 「性能优化方法论」 | 太空，等于没说 |
| **「性能结论的口径纪律」** | 合适：与硬件、框架、领域无关，只约束"数字怎么才能算证据" |

### 2.2 五步法

```
1 钉死对比轴 → 2 形状扫描 → 3 重复取最小+波动 → 4 指标效度自检 → 5 条件式结论
```

与 `edge-vision-four-gates` 的关系：四闸回答"该不该做/选什么"，本技能回答"做出来的数字能不能这么说"。前者是决策链，后者是证据链。

### 2.3 反模式来源

| 反模式 | 对应事实 |
|---|---|
| 换模型比硬件 | F-015 / F-019 |
| 只测一个形状 | F-011~F-013 |
| 报 0% 不声明效度 | F-022 |
| 单轮数字当承诺 | F-015（11% 波动） |
| 用包名当版本 | F-008 / F-009 |
| GPU 计时不同步 | 实现约束（`torch.cuda.synchronize()`） |

### 2.4 跨域迁移

| 领域 | 对比轴陷阱 | 形状轴 | 效度陷阱 |
|---|---|---|---|
| 数据库 | 换 schema 后比旧查询 | 结果集大小、并发、缓存冷热 | 冷缓存单次加速比 |
| HTTP 服务 | 换框架后比 QPS | 并发度、payload、keep-alive | 压测机自身成为瓶颈 |
| 编解码 | 换库后比耗时/码率 | 分辨率、GOP、硬件开关 | 只测 IDR 帧 |

### 2.5 检验标准

- [ ] 机器 / 版本 / 线程 / 计时口径 / 预热 / 是否含前后处理齐备
- [ ] 对比两侧同模型同权重，或已分列归因
- [ ] ≥2 个 batch × 2 种 dtype，并给翻转点
- [ ] 每个关键数字有重复轮数、最小值、波动
- [ ] 每个指标有效度前提；测不出写"无法测量 + 原因"
- [ ] 结论条件式 + 可粘贴复跑命令
- [ ] 版本类事实有自证输出

## 3. 落地资产

| 资产 | 路径 |
|---|---|
| Skill（v1.0.0，质量门 100/100） | [bench-claim-discipline/SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/bench-claim-discipline/SKILL.md) |
| 来源案例（11 章全表） | [11-gpu-path.md](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/11-gpu-path.md) |
| 可跑脚本（含 `--repeats` 与波动） | [bench_gpu.py](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/src/qc_cascade/bench_gpu.py) |
| 领域决策链（下游） | [edge-vision-four-gates/SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/edge-vision-four-gates/SKILL.md) |
