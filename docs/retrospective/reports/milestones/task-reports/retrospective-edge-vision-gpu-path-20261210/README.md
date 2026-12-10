---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-edge-vision-gpu-path-20261210-readme"
title: "复盘：GPU 路径实测——单图无优势，批处理 15.6 倍"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-edge-vision-gpu-path-20261210/README.toml"
source: "../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/11-gpu-path.md"
---

# 复盘：GPU 路径实测——单图无优势，批处理 15.6 倍

## 执行摘要

上一轮（`retrospective-edge-vision-cascade-mvp-20261210`）把四个行动项留给未来，其中 A-5「GPU 路径未测」在本轮闭环。用户一句「我的电脑的显卡可以充分利用下」触发了完整的设备选型实测：4 笔提交、+1296/−6 行、`bench_gpu.py` 401 行、测试 100 项。

**结论与直觉相反**：显卡不让单张图更快。同模型同输入下，GPU fp32 batch=1（12.78 ms）与 CPU int8（14.55 ms）同级，而 fp16 单图反而慢 48%。显卡真正买到的是**吞吐**：batch=32 时 1074.8 图/秒，是 CPU int8 的 15.6 倍。

**本轮最大收获不是数字，是口径纪律**：8.6× 的对比里混着「换模型」的贡献；随机权重下 Top-1 一致率 0% 是无效指标；单轮数字有 11% 波动；`--index-url` 切后端是 no-op。这五条构成了本轮萃取的新 Skill。

## 1. S1 事实台账（G1）

### 1.1 交付与规模

| 编号 | 事实 |
|---|---|
| F-001 | 本轮 4 笔提交：`7903e8a07`(feat)、`6bb12c49c`(docs)、`4853ba5d2`(feat skills)、`cc87cf6e9`(docs retro)，累计 +1296/−6 行。 |
| F-002 | `src/qc_cascade/bench_gpu.py` 401 行；`tests/test_bench_gpu.py` 5 项；全量测试 100 项通过。 |
| F-003 | 新增 `bench/results/20261210-gpu.json`；`bench/README.md` 新增 §4 GPU 路径怎么跑。 |
| F-004 | 调研包新增 11 章（`concepts/11-gpu-path.md`）并登记进 `index.md`。 |
| F-005 | `.venv-gpu` 内 uv 自动生成 `.gitignore`（内容为 `*`），该目录未被 git 跟踪。 |

### 1.2 环境与版本

| 编号 | 事实 |
|---|---|
| F-006 | 驱动 581.57 声明 CUDA 13.0；GPU 为 RTX 5050 Laptop，torch 报 7.96 GB，capability 12.0，20 SM；空闲态 `nvidia-smi` 显示 P4 / 13 W，功耗上限 75 W。 |
| F-007 | 首轮按 cu128 安装得到 torch 2.11.0+cu128、torchvision 0.26.0+cu128。 |
| F-008 | 用户第 9 条指令指定 `--index-url .../cu134`；执行 `uv pip install --index-url .../cu134 torch torchvision` 输出 `Checked 2 packages in 27ms`，未安装任何包。 |
| F-009 | 追加 `--reinstall-package torch --reinstall-package torchvision` 后装成 torch 2.15.0+cu134、torchvision 0.29.2+cu134（准备 14m48s，卸载 21s，安装 2m06s）。 |
| F-010 | cu134 在 581.57 驱动上 `torch.cuda.is_available()` 为 True，`1024×1024` matmul 通过；未安装 forward-compatibility 包。 |

### 1.3 实测数字（`bench/results/20261210-gpu.json`）

| 编号 | 事实 |
|---|---|
| F-011 | 检测段 @640 batch=1：fp32 **12.784** / fp16 18.954 / fp16+channels_last 14.582 ms。 |
| F-012 | 检测段 @416 batch=32：fp32 54.88 / fp16 34.738 / fp16+channels_last **29.773** ms，折算 1074.8 图/秒。 |
| F-013 | 检测段 @640 batch=32：fp32 134.808 / fp16 79.103 / fp16+channels_last 71.45 ms，折算 447.9 图/秒。 |
| F-014 | 分类段 mobilenetv3_small@128：batch=1 fp32 9.291 ms；batch=32 fp32 9.24 ms（单图 0.289 ms）；fp16 各档 12.767~14.856 ms。 |
| F-015 | 端到端级联 26.334 ms（检测 16.114 + 分类 10.14），三轮 29.223 / 26.622 / 26.334，波动 11.0%。 |
| F-016 | 双流重叠：串行 28.44 ms → 双流 21.798 ms（23.4%）。 |
| F-017 | fp16 保真度：检测输出相对误差 1.9e-4 / 1.7e-4 / 1.6e-4；分类 logits 相对误差 2e-4；显著样本 0/16。 |
| F-018 | 峰值显存：batch1@640 86 MB、batch8@640 388 MB、batch32@416 623 MB、batch32@640 1202 MB。 |
| F-019 | CPU 同模型参照（09 章）：YOLOX-S fp32 @640 171.562 ms、@416 70.973 ms；ORT int8 静态 @416 14.55 ms；分类段 0.583 ms。 |

### 1.4 过程中出现并处理的现象

| 编号 | 事实 |
|---|---|
| F-020 | 首版 `bench_cascade_e2e` 向 `roi_align` 传 `(K,4)` 张量，抛 `The boxes tensor shape is not correct as Tensor[K, 5]`。 |
| F-021 | 改为 `(K,5)` 后从检测特征图（6 通道）裁 ROI，抛 `expected input[32, 6, 128, 128] to have 3 channels`；再改为从原图裁 ROI 后通过。 |
| F-022 | 首版 fp16 保真度输出「分类 Top-1 一致率 0.00%」，原因为在随机初始化权重下 logits 近乎均匀；改为仅在 fp32 间隔 >0.05 的样本上统计，并报出覆盖数（0/16）。 |
| F-023 | 一次编辑把 `if fid:` 与下一行合并，`python -m` 抛 IndentationError 后修复。 |
| F-024 | 首次改写测试时把 `\n` 字面量写入源码，pytest 收集阶段抛 SyntaxError 后修复。 |
| F-025 | `--quick` 轮测得双流 −2.3%，正式轮（iters 40、repeats 3）测得 +23.4%。 |
| F-026 | 04 章 frontmatter `source` 为 `concepts/03-cascade-linkage.md#...`，链接门报 `concepts/concepts/` 不存在；改为相对文件名后通过。 |
| F-027 | `check-skill-registration.py` 的 unregistered 由 91 变为 92，新增项是并发会话产出的 `gate-false-signal-triage`（非本轮文件）。 |
| F-028 | 工作树同时存在他人未跟踪目录（`orca-bots`、`free-threading-container-wiki`、`zhihu-course-frame-wiki`、`gate-false-signal-triage`），本轮提交未包含它们。 |

### 1.5 登记面事实

| 编号 | 事实 |
|---|---|
| F-029 | 新 Skill `bench-claim-discipline` 首次质量门 95 分，唯一 WARN 为 `why.explanations` 仅 1 处；补两处 Why 后 100 分。 |
| F-030 | 登记时 CHANGELOG 已被并发会话占用 v1.88（`zhihu-course-frame-wiki`），本轮改用 v1.89。 |
| F-031 | 登记后出现计数漂移：README 与 02-skills 的完整 Skill 表头为 70，实测表体 71（并发行 `zhihu-course-frame-wiki` 已入表但表头未同步）；两处表头统一改为 71 后 `count_drift=0`。 |
| F-032 | 用户级 `~/.qoder/skills/bench-claim-discipline` 以 Junction 指向主权区，回读 `SKILL.md` 首行一致。 |

**G1 判定：通过**（32 条事实，编号连续；因果与判断表述集中在 §2 之后）。

## 2. S2 洞察（G2）

### I-1 加速是形状的函数，不是开关

- **陈述**：同一张卡同一个模型，fp16 在 batch=1 时比 fp32 慢 48%，在 batch=32 时比 fp32 快 1.9 倍——加速手段的符号由形状决定。
- **证据**：F-011（12.784 vs 18.954）、F-012/F-013（batch32 fp16_cl 29.773 / 71.45）。
- **反常识**：工程直觉把 fp16、int8、channels_last 当作"打开就更快的开关"；实际它们是"填满闲置算力"的手段，算力没被填满时净收益为负。
- **行动**：任何加速手段都必须做 batch × dtype × 内存格式扫描并给出翻转点，报告里禁止出现无形状的"某手段更快"。

### I-2 对比基准一旦换模型，提速就不可归因

- **陈述**：把 GPU 单阶段与 CPU 两阶段相比得到 8.6×，其中至少一半来自换掉 FasterRCNN；同模型同输入下 GPU 单图对 CPU int8 无优势。
- **证据**：F-015（26.334 ms）、F-019（CPU 同模型 int8 14.55 ms；CPU 两阶段 226.7 ms）。
- **反常识**：端到端数字的"提速倍数"看起来是硬件功劳，实际是硬件 + 模型 + 预处理三者的混合；混合数字无法用于选型，却最常被写进汇报。
- **行动**：性能主张必须同模型同输入双列报数，做不到就给归因拆分；跨模型数字只能标"历史基线"，不进对比表。

### I-3 无效指标比没有指标更危险

- **陈述**：在随机权重下报出「Top-1 一致率 0.00%」，会让读者得出"fp16 把精度打崩了"的相反结论。
- **证据**：F-022（0/16 样本有显著间隔）、F-017（相对误差仅 2e-4）。
- **反常识**：直觉认为"有数字就有证据"；但一个前提不成立的指标，其数值大小与结论无关，且比空白更有说服力——所以危害更大。
- **行动**：每个指标声明效度前提；前提不满足时输出「无法测量 + 原因 + 覆盖数」，并把这条写进压测脚本的返回结构而不是文档备注。

### I-4 包名与安装状态是两件事

- **陈述**：指定 cu134 索引执行安装，输出 `Checked 2 packages in 27ms` 而实际仍为 cu128 版本——同名包本地已满足即跳过重装。
- **证据**：F-008（no-op）、F-009（加 `--reinstall-package` 才生效）、F-010（装后自证可用）。
- **反常识**：直觉认为"我指定了索引就等于装了那个版本"；实际解析器做的是"满足声明"，而声明里没有 CUDA 变体这一维。
- **行动**：切换硬件后端或本地版本号时显式 `--reinstall-package`，并在装后打印 `torch.__version__` / `torch.version.cuda` 作为自证，而不是相信命令行回显的包名。

**G2 判定：通过**（4 条洞察，四元组齐全，证据引用 F 编号）。

## 3. S3 萃取（G3）

产物：原生 Skill [`bench-claim-discipline`](../../../../../../.agents/skills/bench-claim-discipline/SKILL.md) v1.0.0（「实测口径纪律」）。

| G3 检查项 | 判定 | 依据 |
|---|---|---|
| 名称 4-8 字、好记 | 通过 | 「实测口径纪律」 |
| 适用/不适用边界 | 通过 | SKILL.md §2（探索性跑分、精度对比明确排除） |
| 核心做法 3-7 步 | 通过 | §3 五步法（对比轴 → 形状扫描 → 重复取最小 → 效度自检 → 条件式结论） |
| ≥3 反模式且来自实测 | 通过 | §4 六条，逐条对应 F-011~F-019、F-008、F-015 |
| 明确检验标准 | 通过 | §6 七项可打勾 |
| ≥1 跨域迁移 | 通过 | §7 四条（数据库 / HTTP / 编解码 / 模型推理） |
| 多案例或标注单案例 | 通过 | 首行标注「单案例验证，跨域迁移为结构推演」 |
| frontmatter 完整、id 唯一 | 通过 | 质量门 100/100 |

与既有 `edge-vision-four-gates` 的分工：后者是**领域决策链**（要不要级联、选什么设备），本技能是**结论口径纪律**（数字能不能这么报），二者无重叠但互为上下游。

**G3 判定：通过**。

## 4. S4 原子提交（G4）

| 提交 | 类型 | 范围 |
|---|---|---|
| `7903e8a07` | feat | `bench_gpu.py` + 测试 + JSON + bench/README |
| `6bb12c49c` | docs | 11 章 + wiki 索引 + 04 章 source 修正 |
| `4853ba5d2` | feat | `edge-vision-four-gates` v1.1.0 + README + CHANGELOG |
| `cc87cf6e9` | docs | 复盘 A-5 闭环 + 风险表更新 |
| 本轮（待提交） | feat/docs | 新 Skill + 四处登记 + 报告包 + toml 镜像 |

**G4 判定：通过**（每笔单一职责；事后发现的 04 章断链单独修复并说明；并发会话文件一律排除）。

## 5. 行动项

| # | 行动 | 验收标准 | 状态 |
|---|---|---|---|
| A-1 | 真实权重下验 fp16 保真度 | 分类 Top-1 96.88%、检测置信度漂移 3.07%、判定 conditional | ✅ 2026-12-10 完成（[验证记录](verification-fp16.md)） |
| A-2 | ORT-GPU（CUDA EP）对比 torch eager | 同模型同 batch 的 P95 与吞吐 | ✅ 2026-12-10 完成：单图快 24%~35%（8.72 vs 11.43 ms）、batch32 慢 23%（[验证记录](verification-ort-nms-streams.md)） |
| A-3 | 目标工控机锁频 + ≥10 分钟持续负载复测 | 波动 <3%、给出稳态 P95 | ⏳ 本机长跑已完成（3 次 10 分钟：单图离散度 182%、批处理 5.6%，[验证记录](verification-long-run.md)）；锁频 `-lgc` 因无管理员权限被拒，需目标机重测 |
| A-4 | 多相机多路并行实测 | 多路吞吐与端到端时延 | ✅ 2026-12-10 完成：1/2/4 流吞吐 102.9/96.8/104.4 图/秒（0.94~1.01×），多流无效，应聚合 batch |
| A-5 | 把 `--repeats` 与效度自检推广到 CPU 三件套脚本 | `bench`/`bench_ort`/`bench_det` 均有重复轮与波动字段 | ✅ 代码完成 2026-12-10：`bench`/`bench_ort` 加 `--repeats`（交替正倒序 + 跨轮中位 + `p95_spread_pct`，JSON 只加字段不改旧键，5 项新测试）；⏳ **复测阻塞**——当日机器被外部进程占用约 380% CPU，同一 harness 偏高 3.62×（单轮）/ 4.42×（3 轮中位）、7/7 组合离散 18~43%，数据不可用（见 [verification-repeats-a5.md](../retrospective-edge-vision-cascade-mvp-20261210/verification-repeats-a5.md)） |

## 6. 残留风险

| 风险 | 影响 | 缓解 |
|---|---|---|
| fp16 精度未在真实权重上验证 | 「数值不崩」被误读为「精度不掉」 | 报告与 Skill 均已标注；A-1 闭环前不作精度承诺 |
| 笔记本 75 W 功耗墙导致波动（实测同配置跨轮差 2 倍；单图长跑 P95 离散度 182%） | 单轮对比会制造或抹掉优化收益（曾先得出「ORT 慢 3%」再得出「快 24%」） | 交替 A/B + 多轮中位 + 报离散度（`--repeats`/`--rounds` 已内置）；目标机锁频长跑（A-3） |
| cu134 在声明 CUDA 13.0 的驱动上运行属 minor-version 兼容 | 换驱动或换机器时可能失效 | 部署脚本打印 `torch.version.cuda` 自证；异常时回落 cu128 |
| 共享工作树并发登记 | 计数表头漂移（本轮已发生一次 70 vs 71） | 登记后立即跑 `check-skill-registration.py`，漂移即修并记录 |
