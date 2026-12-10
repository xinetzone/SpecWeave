# 实证案例：check-frontmatter.py 告警分诊（2026-12-10）

> 来源：Orca Bots OKF wiki 交付后的追问——「要不要把 `.chaos/out` 里那批 bundle 的 frontmatter 也补齐到 0 警告？」
> 该提议经本技能五步分诊后**撤回**。本文件记录完整取证。
> 复现命令：`python scripts/triage_gate_warnings.py --gate .agents/scripts/docs-metadata/check-frontmatter.py --dir docs --root .`

## 1. S0 判目录性质：三问全命中，停手

| 问 | 实测 | 结论 |
|----|------|------|
| `git ls-files .chaos` 是否为空 | 0 行 | 零入库 ✅ |
| 转绿所需产物是否要写进入库区 | 需在 `.meta/toml/` 建 232 个镜像，而该目录已跟踪 2976 文件 | 是 ⇒ 停手 |
| 协议是否已标为预期 | 操练场协议 §4.1 原文含「属预期而非违规」 | 是 ⇒ 停手 |

协议原文（`chaos-sandbox.md` §4.1 校验行）：

> ③ `check-frontmatter.py` 恒报「缺少必填字段 id / x-toml-ref」与「date 应移至 TOML」——这是入库元数据的要求，私域产出不入库、无 `.meta/toml` 镜像，**属预期而非违规**。

**结论**：462 条「缺必填字段」不该修。修它需要把私域内容的路径与标题写进公开仓库。

## 2. S1 独立复算：门禁输出的字段值不可信

### 缺陷定位

`lib/frontmatter.py` 的 `extract_all_yaml_fields`：

```python
colon_pos = line.find(':')
key = line[:colon_pos].strip()      # ← 缩进被 strip
value_part = line[colon_pos + 1:].strip()
...
result[key] = value_part            # ← 嵌套 key 覆盖顶层
```

函数遍历 frontmatter 每一行，**不区分缩进层级**。`sources:` 块里的嵌套 `title:` 会覆盖顶层 `title:`。

### 实证

`docs/knowledge/ai/ai-education/openmaic/concepts/00-project-overview.md`：

| 项 | 值 |
|----|-----|
| 顶层 `title` | `OpenMAIC 项目概览` |
| H1 | `OpenMAIC 项目概览` |
| 两者 | **一致** |
| 门禁报 | YAML=`OpenMAIC在线体验平台` |

门禁报的值来自该文件 `sources:` 块内的嵌套 `title`。**产物合规，校验器误读。**

## 3. S2 三类归因：两类告警的真伪实测

### 3.1 title/H1 不一致（docs 全域 578 条）

| 类别 | 条数 | 占比 |
|------|------|------|
| 真缺陷（顶层 title 确实 ≠ H1） | 528 | 91% |
| 校验器误读（顶层一致，门禁取嵌套值） | 50 | 8% |
| 无法解析 | 0 | 0% |

**误报率 8.7%**，落在 3%~10% 区间 ⇒ 先修校验器，再清剩余真缺陷。

真缺陷的主因是 title 带副标题而 H1 只取主标题（如 title=`工业质检 MVP：检测+分类双段级联（PyTorch 实现调研）` / H1=`工业质检 MVP：检测+分类双段级联`）。这类是**体例选择**，不是错误。

### 3.2 缺 source 溯源（docs 全域 112 条）

| 类别 | 条数 | 占比 |
|------|------|------|
| 口径不匹配（顶层有 `sources` 复数，门禁只认 `source` 单数） | 73 | 65% |
| 真缺陷（两者都无） | 39 | 34% |

**误报率 65.2%**，远超 10% 阈值 ⇒ 优先修校验器。

门禁判定逻辑（`check-frontmatter.py` 第 113 行）：

```python
has_source = 'source' in fields or bool(re.search(r'^source\s*:', fm_text, re.MULTILINE))
```

第二项已用 `^` 锚定行首，但第一项 `'source' in fields` 依赖被污染的 `fields` 字典——即便如此，`sources` 与 `source` 是两个不同的 key，`'source' in fields` 对只有 `sources` 的文件返回 False。**这是命名口径不匹配，不是解析 bug。**

## 4. S3 判修哪一侧

| 告警类 | 误报率 | 判定 |
|--------|--------|------|
| title/H1 | 8.7% | 先修校验器（消除 50 条误读），再评估 528 条真缺陷是否属体例选择 |
| 缺 source | 65.2% | 修校验器认 `sources`（消除 73 条），剩 39 条真缺陷修产物 |

## 5. S4 未验证项与影响面

- **未修复任何代码**：本次只做取证与分诊。
- **改校验器的影响面未评估**：`extract_all_yaml_fields` 被多处复用，改它会改变 `docs/` 4831 个文件的门禁结论。
- **528 条真缺陷未逐条判定**：未区分「体例选择（title 带副标题）」与「真错误（title 与 H1 讲的是两件事）」。
- **计数边界**：`docs` 下 md 含隐藏目录 4831、不含 4782，差 49 个文件位于隐藏目录（如 `.workbuddy/memory/`）。

## 6. 本案例验证了什么

| 判据 | 结果 |
|------|------|
| 零入库目录上的入库门禁红不该修 | ✅ 协议明文 + 三问实测 |
| 门禁输出的字段值不可信 | ✅ 50 条 title 误读实证 |
| 「口径不匹配」是独立于 bug 的第三类 | ✅ 73 条 source 告警既非产物错也非解析 bug |
| 误报率决定该修哪一侧 | ✅ 8.7% vs 65.2% 给出不同结论 |
| 计数必须带边界 | ✅ 4831 vs 4782 差 49 |

## 7. 分诊纪律的可迁移性

本案例的三类归因不限于 frontmatter 门禁：

| 通用模式 | 本例 | 其他场景 |
|---------|------|---------|
| 解析器不区分层级 | 嵌套 title 覆盖顶层 | XML/JSON 解析、配置合并、AST 遍历 |
| 命名口径不匹配 | `source` vs `sources` | `id` vs `uuid`、`type` vs `kind` |
| 零入库目录上的入库门禁 | `.chaos/` vs `.meta/toml/` | 任何 ignored 目录 vs 受跟踪元数据区 |
