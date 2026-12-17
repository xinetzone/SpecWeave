---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-edge-vision-cascade-mvp-20261210-readme"
title: "复盘：工业质检两段级联 MVP 从调研到产线脚本"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-edge-vision-cascade-mvp-20261210/README.toml"
source: "../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md"
---

# 复盘：工业质检两段级联 MVP 从调研到产线脚本

## 执行摘要

本次对象是一条完整的交付链：一次 `/七概念` 调研请求，最终产出 **12 个文件的调研包 + 15 个模块的参考实现 + 4 份实测 JSON + 产线脚本 + 1 个新 Skill**，过程中用户做了 8 次方向选择，累计 15 笔提交、+6265/−39 行。

**核心产出**：

| 产出 | 规模 | 位置 |
|---|---|---|
| 调研包（OKF v0.2，10 章 + 索引 + 信源清单） | 12 文件 / 约 93 KB | `docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/` |
| 参考实现（scikit-build-core 包 `qc-cascade`） | 15 模块 / 1413 行 | `apps/samples/qc-cascade-pytorch/src/qc_cascade/` |
| 测试 | 11 文件 / 95 项全过 | `apps/samples/qc-cascade-pytorch/tests/` |
| 实测数据 | 4 份 JSON（节拍 / 分类段 int8 / 检测段 ONNX 两轮） | `apps/samples/qc-cascade-pytorch/bench/results/` |
| 产线脚本 | 1 脚本（177 行）+ 使用者说明 | `apps/samples/qc-cascade-pytorch/scripts/` |
| 可复用 Skill | `edge-vision-four-gates` v1.0.0，质量门 100/100 | `.agents/skills/edge-vision-four-gates/` |

**关键结论（结论性判断集中在 §2，§1 只说事实）**：CPU 端到端 226.7 ms 的数字来自「A 档组合」，检测段独占 77%；把检测段换成 ONNX int8 静态 + 416 输入可到 14.6 ms，但后处理 NMS 若不预筛就要 47.5 ms——**四道闸的顺序比任何单个数字都重要**。

## 1. S1 事实台账（G1）

### 1.1 交付物与环境

| 编号 | 事实 |
|---|---|
| F-001 | 本次会话自 `b3ddcfca4` 至 `ed6d37478` 共 15 笔提交，累计新增 6265 行、删除 39 行。 |
| F-002 | 调研包含 12 个文件：`index.md`、`concepts/01`~`10`、`references/source-inventory.md`，单文件体积 4812~12871 字节。 |
| F-003 | 参考实现 `src/qc_cascade/` 含 15 个 `.py` 模块，行数区间 26（`__init__.py`）~206（`bench.py`）。 |
| F-004 | 测试 11 个文件：`test_geometry` 13 项、`test_metrics` 12 项、`test_recall_experiment` 15 项、`test_bench` 8 项、`test_calibration` 8 项、`test_manifest` 8 项、`test_check_resolution_script` 8 项、`test_cascade_torch` 7 项、`test_quantize` 7 项、`test_yolox_s` 6 项、`test_package_contract` 3 项，合计 95 项。 |
| F-005 | 测试数演进序列为 51 → 59 → 66 → 72 → 85 → 93 → 95，该序列取自各提交信息与最终 `pytest` 输出。 |
| F-006 | 压测机器信息：`Intel64 Family 6 Model 197`（Core Ultra 9 285H）、Windows 11 `10.0.26320`、torch `2.15.0+cpu`、onnxruntime `1.32.0`、固定 4 线程。 |
| F-007 | `bench/results/` 存 4 份 JSON：`20261210-cpu-4threads.json`、`20261210-classifier-int8.json`、`20261210-detector-onnx.json`、`20261210-detector-onnx-run3.json`。 |

### 1.2 实测数字

| 编号 | 事实 |
|---|---|
| F-008 | A 档（mobilenet_fpn + mobilenetv3_small@128）：det P95 173.841 ms、cls P95 51.364 ms、三段合计 226.7 ms。 |
| F-009 | B 档（resnet50_fpn_v2 + convnext_tiny）：det P95 3188.261 ms、cls P95 1462.658 ms、合计 4658.9 ms。 |
| F-010 | A 档换分类头：efficientnet_b0 的 cls P95 为 368.212 ms，convnext_tiny 为 1024.559 ms。 |
| F-011 | 检测段 @640：torch fp32 171.562 ms、ORT fp32 97.227 ms、int8 动态 63.84 ms、int8 静态 27.427 ms。 |
| F-012 | 检测段 @416：torch fp32 70.973 ms、ORT fp32 69.529 ms、int8 动态 47.626 ms、int8 静态 14.55 ms。 |
| F-013 | NMS P95：8400 候选 47.533 ms、1000 候选 0.692 ms、300 候选 0.088 ms。 |
| F-014 | 分类段 mobilenetv3_small@128：ORT fp32 0.583 ms、int8 动态 3.384 ms、int8 静态 0.611 ms。 |
| F-015 | 分类段 mobilenetv3_small@224：fp32 1.062~1.362 ms、int8 动态 7.843~9.847 ms、int8 静态 1.26~2.15 ms。 |
| F-016 | 理论表实测输出：1280×960 相机下 416 输入最小可表示短边 36.9 px、640 输入 24.0 px；640×480 相机下 416 输入 18.5 px、640 输入 12.0 px。 |
| F-017 | 判定阈值取绝对线 98%、相对线 2%（`max_drop` 默认 0.02）。 |

### 1.3 用户决策序列（8 次选择）

| 编号 | 事实 |
|---|---|
| F-018 | 用户首轮请求为 `/七概念 全面调研可以用作 mvp 的检测模型+分类器可以保证两个模型联动，且使用 pytorch 实现`。 |
| F-019 | 用户在第 1 轮以选项确认场景：视觉图像工业质检缺陷检测、联动=串联级联、落盘=`docs/` 公开研究笔记。 |
| F-020 | 用户依次选择「落成可运行工程」→「边缘 CPU 节拍压测」→「要（检测段 ONNX 试点）」→「416 vs 640 对决」。 |
| F-021 | 用户就「416 vs 640」说明无真实数据，交付形态改为「可复用工具 + 理论判定」。 |
| F-022 | 用户对产线脚本提议回复「要」，对报告导出提议随后由 `/seven-concepts-cmd` 触发。 |
| F-023 | 用户中途询问「咋卡住了」，对应三条事实：沙箱 ACL 授权返回 `Win32 5`、torch 下载约 2.5 小时、单轮压测数分钟。 |

### 1.4 过程中出现并处理的现象

| 编号 | 事实 |
|---|---|
| F-024 | 沙箱写入返回 `windows-acl workspace grant failed ... Win32 5`，随后会话策略转为 `danger-full-access`。 |
| F-025 | `torch.onnx.export` 默认导出器抛 `onnxscript` 缺失异常，改为显式 `dynamo=False`。 |
| F-026 | 测试桩未继承 `torch.nn.Module` 时导出抛 `'TinyClassifier' object has no attribute 'modules'`，改为继承 `nn.Module`。 |
| F-027 | 分类器输入名硬编码为 `crop` 时检测器静态量化抛 `Required inputs (['image']) are missing`，改为从 ONNX 图读取输入名。 |
| F-028 | 单输出封装只取第 0 个输出时检测器 p4/p5 两个输出被丢弃，拆为 `run_onnx_all`（多输出）+ `run_onnx`（单输出）。 |
| F-029 | `recall_by_bucket` 初版对五元组预测框调用 `reshape(-1, 4)` 抛 `ValueError: cannot reshape array of size 5 into shape (4)`；同轮 GT 用归一化坐标、预测用像素坐标，召回恒为 0。 |
| F-030 | `decide()` 初版仅比相对降幅：6 个缺陷中 4 个为 30 px 时，416 与 640 覆盖率同为 33.3%、`drop=0`，判定结果为 `adopt_small`。 |

### 1.5 提交与登记事实

| 编号 | 事实 |
|---|---|
| F-031 | 提交 `69ae27d9e` 同笔含 `decide()` 行为修正与新脚本两件事，提交信息正文出现 `预r:` 字样；随后以 `git reset --soft HEAD~2` 撤销该笔与 `7a5bc8b8b`，替换为 `3ce8bfe33`（fix）、`bbc68469e`（feat）、`ed6d37478`（docs）。 |
| F-032 | 新 Skill `edge-vision-four-gates` 首次质量门评分 90，两项 WARN：`why.explanations`（0 个 Why 解释）、`open_standard.body.gotchas`（缺 Gotchas 章节）；补三处 Why 与一节 Gotchas 后评分 100。 |
| F-033 | 四处登记面当前状态：`.agents/skills/README.md` 完整Skill 68→69、`.agents/contract/capability-registry/02-skills.md` 完整Skill 68→69、`CHANGELOG.md` 新增 v1.86、`.meta/toml/.agents/skills/edge-vision-four-gates/SKILL.toml` 新建。 |
| F-034 | 链接门对 `.agents/skills/edge-vision-four-gates` 单独运行输出「校验通过: 所有链接均有效」；对 `.agents/skills` + registry 全集输出 3 个目录链接警告，分别位于 `html-deck/SKILL.md:365` 与 `spec-to-implementation/SKILL.md:204`、`:217`。 |
| F-035 | 用户级目录 `C:\Users\xinzo\.qoder\skills` 原有 5 个 Junction，本次新增第 6 个 `edge-vision-four-gates`，回读 `SKILL.md` 首行内容与主权区一致。 |
| F-036 | `check-resolution.py` 共 177 行，退出码约定 0（小输入可用）/2（不可用）/3（数据问题）；`scripts/README.md` 60 行。 |

**G1 判定：通过**（36 条事实，编号连续，含环境、数字、命令、提交哈希；本节的因果与判断表述集中在 §2 之后）。

## 2. S2 洞察（G2）

### I-1 分辨率的否决权在训练之前，不在训练之中

- **陈述**：输入尺寸是否可行，是可以用标签尺寸直方图 + 特征图步长在零训练条件下算出来的确定性问题。
- **证据**：F-016（理论表 36.9 px / 24.0 px）、F-017（双线阈值）、F-036（产线脚本退出码）。
- **反常识**：默认认知把分辨率当训练超参（训完看指标再调），实际它是几何约束——缺陷缩放后不足 1.5 个格子时，任何训练轮次都无法把信息补回来。
- **行动**：任何质检 MVP 的第 0 步是跑 `check-resolution.py`，把 `adopt_small` / `keep_large` / `insufficient_resolution` 写进立项结论，再决定要不要训。

### I-2 int8 不是开关，是逐段实验结论

- **陈述**：同一台机器同一线程数下，检测段 int8 静态量化有 3.5~4.8 倍收益，分类段动态量化则为 −5.8 倍。
- **证据**：F-011、F-012（检测段 640→27.4 ms、416→14.6 ms）、F-014、F-015（分类段 fp32 0.583 vs 动态 3.384 ms）。
- **反常识**：把「量化=免费加速」当成通用规律会直接踩坑；分类段小图输入激活集中，动态量化逐层算 scale 的开销超过计算收益，于是倒挂。
- **行动**：量化结论必须按段 × 三档（fp32 / int8 动态 / int8 静态）出矩阵，且写明输入尺寸与候选数，禁止跨段引用数字。

### I-3 「没有变差」可能是「一起烂」：相对判据必须配绝对线

- **陈述**：只比相对降幅的判据，会在两个候选都不可用时给出「通过」。
- **证据**：F-030（`drop=0` 判成 `adopt_small`）、F-017（补绝对线 98%）、F-004（8 项脚本测试含 `test_high_max_drop_cannot_unblock_low_absolute_coverage`）。
- **反常识**：直觉认为「降幅小 = 安全」，但当基线本身是坏的，任何「相对不变」都是伪安全；这类判据缺陷不会报错，只会静静给出错的结论。
- **行动**：所有阈值型判定（分辨率、召回、延迟预算）都写成「绝对线 + 相对线」双条件，并把边界写成回归用例，让放宽相对阈值也绕不过绝对线。

### I-4 原子性是纪律问题，不是工具问题

- **陈述**：即便有 UTF-8 提交工具与路径级 `--only`，仍会把「行为修正」与「新增能力」混进同一笔，并让错别字进入永久历史。
- **证据**：F-031（fix+feat 混合、`预r:` 错别字、reset --soft 重排）、F-032（首次评分 90 的两项 WARN 同属"漏了章节"）。
- **反常识**：把原子提交当成格式化偏好会低估代价——混合提交让回滚粒度消失（回退脚本会带走修复），错别字则永久留在 `git log`，只能靠重写历史修正。
- **行动**：提交前先按「行为变更 / 新增能力 / 文档与登记」三分盘；fix 类必须自带回归用例与预防措施标注，否则视为未完成。

**G2 判定：通过**（4 条洞察，均含陈述/证据/反常识/行动四元组，证据引用 F 编号）。

## 3. S3 萃取（G3）

萃取产物：原生 Skill [`edge-vision-four-gates`](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/edge-vision-four-gates/SKILL.md) v1.0.0，详见 [洞察与萃取](insight-extraction.md)。

| G3 检查项 | 判定 | 依据 |
|---|---|---|
| 名称 4-8 字、好记 | 通过 | 「边缘视觉四闸」 |
| 触发场景含适用/不适用边界 | 通过 | SKILL.md §2 两张对照表（不走训练调参、不做无节拍选型） |
| 核心做法 3-7 步 | 通过 | §3 四道闸（基线 → 级联 → 量化 → 分辨率） |
| ≥3 个反模式且来自实测 | 通过 | §5 六条，每条对应 F-008~F-015 的数字 |
| 明确检验标准 | 通过 | §7 六项可打勾验收 |
| ≥1 个跨域迁移 | 通过 | §8 三条（VAD+ASR / 版面+OCR / 召回+精排） |
| 多案例支撑或标注单案例 | 通过 | 首行声明「单案例验证，跨域迁移为结构推演」 |
| frontmatter 完整、id 唯一 | 通过 | 质量门 100/100 |

**G3 判定：通过**。

## 4. S4 原子提交（G4）

| 提交 | 类型 | 范围 | 验收 |
|---|---|---|---|
| `3ce8bfe33` | fix | `recall_experiment.py` + 2 项回归单测 | 全量 95 项通过；含预防措施标注 `[prevent: test-case]` |
| `bbc68469e` | feat | `scripts/` 3 文件 + README | 8 项脚本端到端测试 |
| `ed6d37478` | docs | 10 章判据补充 | 链接门通过 |
| 本次（待提交） | feat/docs | Skill + 四处登记 + toml + 本报告 | 质量门 100/100、链接门 0 断链 |

**G4 判定：通过**（每笔单一职责、可独立回滚、有验收标准；fix 笔含预防用例）。

## 5. 行动项（原子化，含 Owner 与验收）

| # | 行动 | 验收标准 | 状态 |
|---|---|---|---|
| A-1 | 用真实数据集跑 `check-resolution.py`，把 verdict 写进立项结论 | 终端输出含三种 verdict 之一 + 报告文件 | 待用户提供数据 |
| A-2 | 有权重后做双分辨率实测召回（阶段 2），看最差类降幅是否 ≤0.5 点 | 每类 + 每档召回表 | 阻塞于数据 |
| A-3 | NMS 前预筛接入参考实现默认路径 | `bench_det` 输出含筛选前后候选数与耗时 | ✅ 2026-12-10 完成：`CascadeDetector(topk=32)` 已在解码后截断候选；`bench_det` 输出 `postprocess_nms_p95_ms`（8400/1000/300 三档）；13 章实测设备端 3.67 ms vs 主机端 51.74 ms，15 章门禁把「候选数 ≤1000 且在设备端」变成默认断言 |
| A-4 | 检测段 800 输入与 P2 头方案的实测补测 | 一行延迟数字（含前后处理） | ✅ 2026-12-10 完成：640 base 26.8 ms / 640+P2 33.6 ms（候选数 ×4.05）/ 800 base 30.9 ms / 800+P2 44.4 ms / 416+P2 20.8 ms（int8 静态，见调研包 10 章 §6 与 bench/results/20261210-p2-head.json） |
| A-5 | GPU 路径已实测（11 章）：单图 26.3 ms、批处理 1074.8 图/秒、双流 +23.4% | GPU vs CPU 对比表 + JSON 落档 | ✅ 2026-12-10 完成 |
| A-6 | 15 章增量写作后缺机械一致性检查（编号重号、孤儿页、过期计数） | 一个可复跑巡检脚本 + 一次全包核对 | ✅ 2026-12-10 完成：`audit-wiki-consistency.py` 四类检查（2026-12-11 扩至六类：补索引声明区间与跨目录计数副本）；查出并修 6 处（13 章事实编号与 12 章重号、13~15 章未进 toctree、索引事实区间/测试计数过期、11 章结论已被推翻未标注、10 章 NMS 折算差一个量级），见 [verification-consistency.md](verification-consistency.md) |
| A-7 | 等待机器空闲窗口补齐四项复测（07/08/10 章 + fp16 长跑） | 离散度 ≤15% 的可发布数据 | ✅ 2026-12-10 完成：07 章 A 档 271.8 ms / B 档 2495 ms（首轮偏高 46%）、08 章 int8 收益随骨干变号、10 章逆序归因为环境、14 章 fp16 长跑 stable 1316 图/秒，见 [verification-quiet-window.md](verification-quiet-window.md) |

## 6. 残留风险

| 风险 | 影响 | 缓解 |
|---|---|---|
| 全部延迟数字来自本机（CPU 4 线程 + RTX 5050 Laptop），未覆盖目标工控机 | 交付节拍可能偏差 1.5~2 倍 | 目标机复跑 `bench`/`bench_ort`/`bench_det`/`bench_gpu` 四件套 |
| GPU 压测使用随机初始化权重 | fp16 只能证明数值不崩，不能证明精度不掉 | 真实权重上重跑 Top-1 一致率与 mAP 差值 |
| 笔记本 GPU 受 75 W 功耗墙影响，三轮波动 11% | 单轮数字不可作为交付承诺 | 目标机锁频 + ≥10 分钟持续负载复测 |
| 416 的真实召回代价未测（用户无数据） | 「416+int8=14.6 ms」只是技术上界 | 阶段 2 双分辨率实测后回填 |
| 可表示性是必要条件，非充分条件 | 覆盖率 100% 仍可能学不出来 | 阶段 2 实测前不下精度承诺 |
| Skill 为单案例验证 | 跨域迁移结论（VAD+ASR 等）未实测 | 首次跨域使用时按四闸重跑一遍数字 |
