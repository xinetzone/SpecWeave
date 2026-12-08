---
name: graph-shot-to-onnx
description: "把模型计算图截图（Netron/网页/TensorBoard）或 SVG/PDF 逆向重建为可运行的 PyTorch 骨架、并可直接产出能被 onnxruntime 加载的真 .onnx（结构克隆，无需 torch）。当用户给出一张模型图并问『这个模型是什么结构』『解读这张图』『把这张图转成 onnx』『按图复现这个网络』『看图还原模型』时，必须使用本技能——先判源分辨率与保真等级再动手，禁止凭缩略图猜算子名。不适用于已有 .onnx/.pt 原件的解析（直接读原件）、不适用于需要复现原模型精度的场景（必须找官方权重与实现）。"
version: 1.1.2
argument-hint: "<图路径> [--level L1|L2|L3|L4]"
user-invocable: true
disable-model-invocation: false
paths:
  - ".agents/skills/graph-shot-to-onnx/**"
title: "图转 ONNX 结构重建 (Graph Shot to ONNX)"
x-toml-ref: "../../../.meta/toml/.agents/skills/graph-shot-to-onnx/SKILL.toml"
writes-state: true
---
# 图转 ONNX 结构重建 (Graph Shot to ONNX)

把「一张模型图」变成「一份可运行、可审计的结构基线」。产物可以是骨架源码，也可以是一个**自己声明为结构克隆**的 `.onnx`——但绝不能是一个宣称等价、却无从证明的二进制。

## 1. Skill ID
`graph-shot-to-onnx`

## 2. 功能描述

三条输入通道，按源资产等级自动选择，也可由用户指定：

| 通道 | 输入 | 可恢复的信息 | 产物上限 |
|------|------|------|------|
| **原件通道 L4** | `.onnx` / `.pt` / `.pb` | 全部（含权重、shape、属性） | 直接解析，不做重建 |
| **矢量通道 L3** | Netron `Export as SVG/PDF` | 算子名、连线、部分形状文本 | 算子级等价骨架，权重随机 |
| **位图通道 L1–L2** | 截图 / PNG / JPG | 拓扑骨架；标签仅在字高 ≥7px 时部分可读 | 结构基线 + 强标注的不确定性 |

产物有两个正交档位，**与源等级无关**：

| 产物档 | 形态 | 承诺 | 验收 |
|---|---|---|---|
| **骨架档** | `.py`（PyTorch 源码） | 可导入、可 forward、可自行导出 | `py_compile` 退出码 0 |
| **克隆档 L1′** | 真 `.onnx`（结构克隆） | 可 `onnx.checker` 通过、可 ORT 加载跑出张量、结构四量与源图对齐 | V1–V4 全绿（见 S3） |

核心动作：**判级 → 测绘拓扑 → 写结构规格 → 生成 PyTorch 骨架 / 直出 ONNX → 与源图对账**。

> **为什么必须分通道而不是"一个转换器"？** 位图像素里根本不含权重、算子属性与张量形状——这不是算法不够强，而是信息不在输入里。把任务表述成"图片转 ONNX"会诱使人生成一个**自称等价**的 protobuf；表述成"按保真阶梯恢复结构"才让每一步都有可验证的上限（本技能的克隆档允许发 `.onnx`，但只准它自称结构克隆）。见 [references/fidelity-ladder.md](references/fidelity-ladder.md)。

## 3. 何时使用本技能

三级触发信号，按强度递增：

| 级别 | 信号 | 动作 |
|------|------|------|
| **T0 弱信号** | 只贴了一张模型图，没说做什么 | 先问一句意图（解读 / 复现 / 比对），不要直接开工 |
| **T1 中信号** | 出现「模型结构」「计算图」「Netron」「这张图是什么网络」「层数」「残差」「FPN」等名词 | 走 S0 判级 + 拓扑测绘，产出解读 |
| **T2 强信号** | 明确的执行意图：解读这张图 / 把图转成 onnx / 按图复现模型 / 生成等价实现 / 导出骨架 / 检查我按图搭的对不对 | 走完整五步法 S0–S4，产出规格 + 代码 + 对账报告 |

> **为什么 T0 不强行动手？** 同一张图在"这张图讲了什么"和"我要跑起来"两个意图下，交付物完全不同（解读报告 vs 可运行骨架）。猜错意图的返工成本高于一次澄清。

## 4. 方案选择决策

```
拿到一张模型图，先做 S0 判级
├─ 有 .onnx/.pt 原件？ → L4：直接 onnx.load 读图，本技能只用于「比对/可视化」，不重建
├─ 是 SVG / PDF（Netron Export 产物）？ → L3：矢量通道（文本可提取，最优重建路径）
├─ 位图，标签字高 ≥ 7px？ → L2：位图通道 + 标签可信重建
└─ 位图，标签字高 < 7px？ → L1：只做拓扑骨架，算子名一律 unknown，禁止声称等价
```

字高判据：`标签字高 ≈ 单节点框高度 / 3`；也可用「原图宽度 / 最长标签字符数」估算。**判级结论必须写进产物 frontmatter 与报告首段**。

> **为什么判级要前置而不是事后补救？** 保真度上限由源分辨率锁定，与后续投入的算力无关。199px 宽的缩略图注定是 L1，先花十秒判级能省下一小时"看起来很专业地胡说"的返工。

## 5. 五步法（S0–S4）

### S0 判级与资产盘点
1. 读图尺寸（`python -c` 解析 JPEG/PNG 头即可，不必装 Pillow）。
2. 切片放大后再看：按高度切 4–6 片、6 倍最近邻放大，逐片判读（整图缩放会同时放大噪点、缩掉字形）。
3. 判定等级 L1–L4，写入 `source.level`。

### S1 拓扑测绘（先骨架，后细节）
1. **第一遍只数结构**：几条竖列、在哪些高度分叉、在哪些高度汇合、跨列的细线从哪到哪。
2. **第二遍套 motif**：找出重复单元（如「蓝→绿→灰→灰→红」五连），记下重复次数，不记层名。
3. **第三遍才碰算子名**：仅在 L2/L3 下允许，且必须标 `confidence`。
4. 单源单汇、无环、列数三条要能互相印证——任一条不成立，说明图被裁剪或判读有误。

> **为什么先骨架后细节？** 一张完整 CNN 图里 90% 的节点是同构重复，只有"在哪分、在哪合"携带模型身份。先钻算子名会在两百个节点里迷路，且一旦骨架判错，细节全部作废——返工成本是平方级的。

### S2 写结构规格（block 级，不是 node 级）
产出 `graph-shot-spec/1` JSON：`templates`（motif）+ `blocks`（列 + 重复次数 + confidence）+ `links`（data / skip）。schema 与示例见 [references/graph-spec-schema.md](references/graph-spec-schema.md)，实例见 [assets/onnx-shot-l1-skeleton.json](assets/onnx-shot-l1-skeleton.json)。

```bash
cd d:\spaces\SpecWeave
python .agents/skills/graph-shot-to-onnx/scripts/spec_lint.py <spec.json>            # 校验：环/端点/单源单汇/节点数对账
python .agents/skills/graph-shot-to-onnx/scripts/spec_lint.py <spec.json> --mermaid  # 出图用于人工复核
```

### S3 生成可运行骨架（二选一或都做）
```bash
# A. 骨架档：PyTorch 源码
python .agents/skills/graph-shot-to-onnx/scripts/spec_to_torch.py <spec.json> --out model_skeleton.py
python -m py_compile model_skeleton.py        # 语法门，不必装 torch

# B. 克隆档 L1′：直接出真 .onnx（只依赖 onnx + numpy，不需要 torch）
python .agents/skills/graph-shot-to-onnx/scripts/spec_to_onnx.py <spec.json> \
    --out model.onnx --channels 32 --verify
#    要产物是"最新版"：加 --profile latest（当前 28/IR 14）；要跨旧工具链：保持默认 --profile compat（17/IR 10）
```
`--verify` 依次跑四级验收，全绿才 `VERIFY_OK` 且退出码 0：

| 级 | 判据 | 失败含义 |
|---|---|---|
| V1 | `onnx.checker.check_model(full_check=True)` 不抛异常 | 图非法或算子未注册 |
| V2 | shape inference 输出 `[1,C,H,W]` 与 `--channels/--hw` 一致 | 通道走丢（多见于汇合后未回到 C） |
| V3 | ORT 真跑一次，形状对且 `np.isfinite` 全真 | 数值爆掉 |
| V4 | 实生成 == 发射预算，且与目测数偏差 ≤ `est_tolerance` | 展开漂移或 motif 重复次数估错 |

### S4 对账与交付
1. **节点数对账**：`spec_lint` 的模板展开数 vs `spec_to_onnx` 的发射预算，差值应恒等于「汇合点 (入边数−1) 之和」（本案例 188 + 3 = 191）；不等即展开规则漂移。
2. **目视对账**：把 `model.onnx` 丢进 Netron，与源图并排比 `列数 / 分叉数 / 汇合数`，不比算子名。
3. **诚实标注**：交付物首段写明等级、不可考项、以及"这不是原模型的精度复现"。`.onnx` 的 `doc_string` 里也必须带 `level=`、`ops are placeholders`、`weights are synthetic`。

## 6. 输入参数

| 参数 | 类型 | 必填 | 默认 | 说明 |
|------|------|------|------|------|
| 图路径 | string | 是 | - | 截图 / SVG / PDF / 原件 |
| `--level` | string | 否 | auto | `L1`/`L2`/`L3`/`L4`，覆盖自动判级 |
| `--channels` | int | 否 | 64 / 32 | 生成骨架的占位通道数（torch 路径默认 64，onnx 路径默认 32） |
| `--profile` | string | 否 | compat | `compat`=opset 17/IR 10（字节稳定、旧 runtime 可读）；`latest`=当前 onnx 支持的最高 opset/IR（实测 28/14） |
| `--opset` | int 或 latest | 否 | 由 profile 定 | 覆盖 profile；固定值才能让节点数对账可复现 |
| `--ir` | int 或 latest | 否 | 由 profile 定 | 覆盖 profile；`latest` 取 `onnx.IR_VERSION`，超过本机上限即报错 |
| `--hw` | int | 否 | 64 | onnx 路径的占位空间尺寸；规格里没有分辨率信息，勿写入结论 |
| `--seed-tag` | string | 否 | v1 | 只换权重不换拓扑；换值后 V4 结构量必须逐项相同 |
| `--verify` | flag | 否 | off | 写完立即跑 V1–V4，失败退出码 1 |
| dry_run | boolean | 否 | false | 只产出规格与 Mermaid（`spec_to_onnx` 省略 `--out` 即为 dry-run） |

## 7. 依赖与前置

- **必读**：[references/fidelity-ladder.md](references/fidelity-ladder.md)（四级判据与三通道命令）
- **读写脚本**：`scripts/spec_lint.py` 与 `scripts/spec_to_torch.py` 纯标准库（无需 numpy/onnx/torch），只做文本生成与校验，不联网。
- **发射依赖**：`scripts/spec_to_onnx.py` 需要 `onnx` + `numpy`（约 20MB），**不需要 torch**；`--verify` 额外需要 `onnxruntime`。
- **操作限制**：不反推权重、不做 OCR 幻觉补全、不修改源图。

> **为什么脚本刻意不依赖 onnx/torch？** 校验与生成是纯文本变换，依赖越少越能在任意机器上复跑；把重依赖收敛到"发射"一步，也让"没装 torch 就什么都做不了"变成"没装 torch 只差最后一步"。而这一步恰好在装上 20MB 的 onnx 之后就不再需要 2GB 的 torch——见 [references/onnx-emit-notes.md](references/onnx-emit-notes.md)。

## 8. 幂等与预览门

- **幂等**：`spec_lint` 只读；`spec_to_torch --out` 覆盖同名文件前先比对内容哈希，内容一致即跳过并输出 `unchanged`。
- **字节确定性**：`spec_to_onnx` 的权重由块名哈希生成（不用 `numpy.random`），同参数两次运行 **sha256 完全一致**；`ir_version`/`opset` 钉死后图结构亦不漂移。
- **预览门**：生成代码与发射 ONNX 前，先输出「等级 + 列数 + block 数 + 展开节点数 + skip 边数」四项摘要等用户确认。
- **收尾验证**：`spec_lint` 退出码 0、`py_compile` 退出码 0、`spec_to_onnx --verify` 输出 `VERIFY_OK`、目视对账四项齐全才算交付。

> **为什么预览门卡在"生成代码"之前？** 规格一旦进入代码就会「看起来像真的」——后续读者会默认骨架可信。把确认点放在规格刚成型、还没有代码外形可借力的时候，是纠正误判最便宜的时机。

## 9. 安全检查清单（逐项确认）

- [ ] 已解析源图真实尺寸，并记录 `source.level` 判级依据
- [ ] 已确认源图是否被裁剪（单源单汇校验通过）
- [ ] 已确认 L1 下没有任何 block 标 `verified`
- [ ] 已确认 `spec_lint` 退出码 0，节点数偏差在容差内
- [ ] 已确认 `py_compile` 通过（生成代码可导入）
- [ ] 已确认 `.onnx` 通过 V1–V4（`VERIFY_OK`），且 `doc_string` 写明 `level=` / `placeholders` / `synthetic`
- [ ] 已确认交付物首段写明保真等级与"非精度复现"声明
- [ ] 已确认未反推权重、未用 OCR 结果冒充已确认算子名
- [ ] 已确认未修改源图或覆盖他人产物

## 10. 常见错误与处理

| 现象 | 判定 | 处理 |
|------|------|------|
| `spec_lint` 报「入源必须恰好 1 个」 | 图被裁剪或多输入模型 | 补截图或把多余源标为 `input` 块 |
| `spec_lint` 报节点数偏差超容差 | S1 清点错误或重复次数估错 | 回 S1 重数分叉点与 motif 重复次数 |
| `py_compile` 报 block id 非法 | block id 撞 Python 关键字（如 `in`） | 脚本已自动加 `_b` 后缀；手写 spec 时避开关键字 |
| 生成的 forward 维度不匹配 | 汇聚块未投影回 ch | 汇聚块首算子必须是 conv（脚本会自动前置） |
| `checker` 报 `No Op registered for Xxx` | 九成是**算子名写错**，不是算子被移除 | 先全量扫默认域确认名字与 `since_version`；归一化正确名是 `BatchNormalization`（`BatchNorm` 是 PyTorch 层名） |
| V3 ORT 载入报输入形状不符 | 首块通道没取 `source.channels` | 首块 Conv 的 `in_ch` 必须等于图输入通道（脚本已处理，手写 spec 时注意） |
| V4 报「实生成 != 发射预算」 | 展开规则与预算函数漂移 | 二者是同文件同源的，出现即说明有人只改了一侧 |

## 11. Gotchas（陷阱与反直觉行为）

1. **缩略图上的"虚线"是锯齿，不是语义。** 细斜线在低分辨率下呈断续状，放大后是连续细线；据此判定 optional input / control edge 会直接编出错误拓扑。
2. **整图缩放放大 = 无效放大。** 对整张长图做 6 倍缩放，只会把噪点一起放大、字形仍糊；必须**先切片再放大**。
3. **配色不等于算子类。** Netron 按算子类型着色且允许自定义主题，「蓝=Conv、绿=BN、红=Add」是推测而非事实；无标签时只能记为类簇，不能记算子名。
4. **"图被裁剪"最容易被忽略。** 底部收束通常意味着完整；若底部直接断在某个算子上，多半是滚动截屏截断——此时任何"输出层推断"都是假的。
5. **节点框高度 ≠ 层数信息量。** 长图里同一 motif 重复 40 次，逐个数容易漏；用"分叉点之间的重复次数 × motif 长度"倒推节点数更快也更稳。
6. **不要试图从图里"恢复权重"。** 权重不在图里，且 JPEG 有损压缩连颜色都不精确；声称能恢复权重的工具一定在编。
7. **`torch.onnx.export` 的 `dynamo=True` 会改变导出图形态**，与源图对账时应固定 `dynamo=False` 与 opset 版本，否则节点数差异会被误判成结构错误。克隆档同理：实测同一 spec 在 opset 17→28、IR 10→14 之间节点数与算子分布**逐项不变**（191/113、五个算子计数全同），但字节哈希变了（`d2405b8c63c8de48` → `95cbab6ad79caa2b`）——**"形态不变"要用节点数证明，不能用哈希证明**。
8. **"不关心精度"≠"不设验收项"。** 放弃数值比对之后，唯一还在起作用的护栏是结构四量 + V1–V3 的"能加载、能跑出张量"；把验收一并砍掉，产物就退回成"看起来像"的二进制。用户说不要精度时，要加的不是免责声明，而是**换一批判据**。
9. **`SchemaError` / `No Op registered` 先怀疑名字，再怀疑上游。** 曾经把 `get_schema('BatchNorm')` 抛错读成"新版删了归一化算子"，改用 `InstanceNormalization` 绕开——而 `BatchNormalization` 一直在默认域里（`since_version` 1/6/7/9/14/15，opset 17 与 28 都可用）。用 `get_all_schemas_with_history()` 全量扫一遍默认域，比逐个猜名字可靠。**"查不到"不等于"不存在"。**
10. **`pip index versions onnx` 报 `LATEST = INSTALLED` 时，"升级 onnx"只剩一种含义**：改产物里的 `opset_import` 与 `ir_version`（`--profile latest`）。把"包已是最新"当成"无需动作"，会漏掉真正被问的那件事；反过来，升完包必须重跑 V1–V4；新包确实会改动算子集，但遇到报错先按 Gotcha 9 核对名字，别直接把算子换掉。

## 12. 关键参考

| 目标 | 入口 |
|------|------|
| 四级保真阶梯、三通道命令、字高判据 | [references/fidelity-ladder.md](references/fidelity-ladder.md) |
| 规格 JSON schema 与最小示例 | [references/graph-spec-schema.md](references/graph-spec-schema.md) |
| 直出 ONNX：模板映射、确定性权重、V1–V4、算子上游变更 | [references/onnx-emit-notes.md](references/onnx-emit-notes.md) |
| 本技能的诞生案例（199×1920 截图 → L1 骨架 → 可加载 .onnx，含 27 条事实与 4 条洞察） | [references/case-onnx-graph-shot-20261124.md](references/case-onnx-graph-shot-20261124.md) |
| 规格校验器 | [scripts/spec_lint.py](scripts/spec_lint.py) |
| 骨架生成器（PyTorch） | [scripts/spec_to_torch.py](scripts/spec_to_torch.py) |
| ONNX 发射器（含 `--verify`） | [scripts/spec_to_onnx.py](scripts/spec_to_onnx.py) |
| 实例规格（本案例） | [assets/onnx-shot-l1-skeleton.json](assets/onnx-shot-l1-skeleton.json) |
| 可跑样例（8 通道，191 节点 / 187 初始化器，113 KiB，latest 档 IR 14/opset 28） | [assets/unknown-cnn-l1.ch8.onnx](assets/unknown-cnn-l1.ch8.onnx) |

## 13. 适用边界

- **适用**：读图理解结构、做教学/论文/竞品/专利的结构比对、生成可跑通的结构基线用于性能或编译器链路验证、需要一个能在 Netron 打开且被 onnxruntime 加载的 `.onnx` 来打通工具链。
- **不适用**：需要复现原模型精度（必须找官方权重与实现）、需要精确张量形状（截图无 shape 文本）、已有原件只需解析。

## 14. Changelog

- **v1.1.2** (2026-11-24): 订正 v1.1.0 引入的错误归因。曾据 `onnx.defs.get_schema('BatchNorm')` 抛 `SchemaError` 判定"onnx>=1.23 移除了归一化算子"，把 `norm` 占位降级为 `InstanceNormalization`。实际上 `BatchNormalization` 一直在默认域（`since_version` 1/6/7/9/14/15，opset 17 与 28 均可取），`BatchNorm` 只是 PyTorch 的层名。占位改回真实算子：节点数仍 191，初始化器 113→187（每层多 mean/var），两档 V1–V4 全绿。Gotcha 9 由"上游算子集会变"改写为"`SchemaError` 先怀疑名字"，错误处理表同步；`references/onnx-emit-notes.md` 映射表与版本对照、`case` 文档 F-024/F-025/F-026 数字重算并新增 F-027 记录本次订正。
- **v1.1.1** (2026-11-24): 发射器的 onnx 版本改为可切换两档——`--profile compat`（opset 17 / IR 10，默认，字节稳定）与 `--profile latest`（当前包最高，实测 28 / IR 14），`--opset`/`--ir` 可单独覆盖且接受 `latest`。起因：`pip index versions onnx` 报 `LATEST = INSTALLED`（1.23.2），"升级 onnx"实际指的是产物版本。实测同 spec 两档节点数/初始化器/算子分布/文件字节全同（191/113/五算子/1,432,915 B），仅 sha256 不同（`d2405b8c63c8de48` → `95cbab6ad79caa2b`），ORT 1.32.0 两档均可加载并跑出 `1×32×64×64`；夹具改为 latest 档（`e6efc65e81748cf1`）。新增 Gotcha 10「包最新≠模型最新」并实测补进 Gotcha 7 与 `references/onnx-emit-notes.md` §5 版本表。
- **v1.1.0** (2026-11-24): 新增**克隆档 L1′**——`scripts/spec_to_onnx.py` 绕过 torch 直接发射真 `.onnx`（依赖 onnx+numpy），内置 V1–V4 四级验收（checker / shape inference / ORT 真跑 / 结构对账）。补充确定性权重做法、两套节点数口径（模板 188 + 汇合 Add 3 = 191）、`onnx>=1.23` 移除 `BatchNorm` schema 的上游变更，以及"不关心精度≠不设验收"判据替换原则；附可跑样例 `assets/unknown-cnn-l1.ch8.onnx`。
- **v1.0.0** (2026-11-24): 初始版本。源自 `sc-20261124-onnx-shot-reconstruct` 会话：对 199×1920 的 ONNX 计算图截图完成 L1 级拓扑判读，沉淀四级保真阶梯、三通道决策树、S0–S4 五步法与两个纯标准库脚本（`spec_lint.py` / `spec_to_torch.py`），并附本案例事实清单与三条洞察。
