# graph-shot-spec/1 规格 schema

> block 级（不是 node 级）结构规格。为什么做成 block 级：截图能可靠告诉你"某段重复了几次"，但很难逐个确认两百个节点；block 级让「估计值 + 容差」成为规格的一等公民，而不是藏在代码注释里。

## 1. 顶层字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `schema` | string | 是 | 固定 `graph-shot-spec/1` |
| `name` | string | 否 | 规格名，会写进生成代码的 docstring |
| `source` | object | 是 | 源资产描述，见下表 |
| `est_node_count` | int | 建议 | 目测清点的节点框总数 |
| `est_tolerance` | float | 否 | 默认 0.25；展开节点数与目测值的相对容差 |
| `templates` | array | 是 | motif 模板表 |
| `blocks` | array | 是 | 列与重复次数 |
| `links` | array | 是 | 块级连线 |
| `observations` | array | 否 | 人读的判读备注（不参与校验） |

### source

| 字段 | 类型 | 说明 |
|---|---|---|
| `type` | string | `bitmap` / `vector` / `native` |
| `path` | string | 源文件路径或标识 |
| `width` / `height` | int | 像素尺寸（矢量图可省略） |
| `label_px` | int | 实测标签字高像素 |
| `level` | string | `L1` / `L2` / `L3` / `L4` |
| `notes` | string | 判级依据一句话 |

## 2. templates

```json
{"id": "unit_res5", "seq": ["conv", "norm", "act", "act", "agg"], "note": "蓝→绿→灰→灰→红"}
```

`seq` 的元素取 `KINDS_OK`：`conv` / `norm` / `act` / `agg` / `pool` / `reshape` / `other` / `unknown`。
无法确定的一律用 `unknown`，生成器会把它渲染成带 `TODO(verify)` 的占位 Conv。

> **为什么不直接写算子名？** 写 `Conv2d(3,64,7,stride=2)` 会让规格"看起来"精确，从而掩盖它其实是猜的。`unknown` 是诚实的占位，`confidence` 字段负责表达确定程度，两者配合才能让下游读者分清事实与假设。

## 3. blocks

```json
{"id": "body_a", "col": 0, "template": "unit_res5", "repeat": 8, "confidence": "unknown", "op": null}
```

| 字段 | 说明 |
|---|---|
| `id` | 唯一，且**不能是 Python 关键字**（`in`/`is`/`for` 等）；生成器会自动加 `_b` 后缀，但手写时建议直接避开 |
| `col` | 列号，从 0（主链）开始向右递增；用于统计分支数 |
| `repeat` | 该 motif 连续重复次数，≥1 |
| `confidence` | `verified` / `inferred` / `unknown`；**L1 源上标 `verified` 会被判为 error** |
| `op` | 可选，L3/L4 下填真实算子名 |

## 4. links

```json
{"from": "body_b", "to": "branch_1", "kind": "skip"}
```

| 字段 | 说明 |
|---|---|
| `kind` | `data`（主数据流） / `skip`（跨列/跨块的旁路） |
| `note` | 可选，记录判读依据 |

## 5. 校验规则（`spec_lint.py` 实现）

| 规则 | 级别 | 说明 |
|---|---|---|
| `schema` 必须为 `graph-shot-spec/1` | error | 防版本混用 |
| block id 唯一 | error | 拼接与调试的前提 |
| 模板引用必须存在 | error | 悬空模板会让展开计数静默为 0 |
| 模板 `seq` 元素合法 | error | 非法算子类会让生成器产出坏代码 |
| 链接端点必须存在、禁止自环 | error | 端点漂移是最常见的规格退化 |
| 无环（DFS 三色标记） | error | 有环说明判读把上游当下游 |
| 入源恰好 1 个 | error | 多源通常是图被裁剪 |
| 汇点数量 | warn | 多输出模型合法，但须在 observations 说明 |
| 展开节点数与目测偏差 ≤ 容差 | error | 防 motif 重复次数估错 |
| L1 源上出现 `verified` | error | 防"低分辨率却声称已验证" |
| 全部为推测级 | warn | 提示产物只能当结构基线 |

## 6. 最小示例

```json
{
  "schema": "graph-shot-spec/1",
  "name": "toy",
  "source": {"type": "bitmap", "path": "shot.png", "width": 400, "height": 1200, "label_px": 3, "level": "L1"},
  "est_node_count": 20,
  "est_tolerance": 0.3,
  "templates": [
    {"id": "u", "seq": ["conv", "norm", "act", "agg"]},
    {"id": "p", "seq": ["conv"]}
  ],
  "blocks": [
    {"id": "in", "col": 0, "template": "p", "repeat": 1, "confidence": "unknown"},
    {"id": "body", "col": 0, "template": "u", "repeat": 4, "confidence": "unknown"},
    {"id": "out", "col": 0, "template": "p", "repeat": 1, "confidence": "unknown"}
  ],
  "links": [
    {"from": "in", "to": "body", "kind": "data"},
    {"from": "body", "to": "out", "kind": "data"}
  ]
}
```

展开节点数 = 1 + 4×4 + 1 = 18，与 `est_node_count=20` 偏差 −10%，在容差内 ⇒ 校验通过。

完整实例见 [../assets/onnx-shot-l1-skeleton.json](../assets/onnx-shot-l1-skeleton.json)（4 列、11 块、188 节点）。
