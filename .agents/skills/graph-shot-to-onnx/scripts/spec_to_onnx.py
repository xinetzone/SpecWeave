#!/usr/bin/env python3
"""graph-shot-spec/1 -> 真 .onnx（不经过 torch）。

为什么存在这个脚本：`spec_to_torch.py` 产出的是 PyTorch 源码，导出 ONNX 还要装
torch（Windows 上 2GB+）。但"把图转成 onnx"的最小充分产物其实只是 protobuf 里的
算子图 + 一份不参与语义的权重；torch 只是达成它的一条远路。本脚本直接把规格写成
ONNX 图，依赖只有 onnx + numpy。

保真边界（必须随产物一起交付）：这是 **结构克隆**，不是语义复现。
  - 拓扑（列数 / 分叉 / 汇合 / 节点数 / 张量形状）可对账；
  - 权重由块名哈希确定性生成，**不含任何原模型信息**；
  - 算子名在 L1 源上一律是占位（见 TEMPLATE_OPS），比对时只比结构不比算子。

用法：
  python spec_to_onnx.py spec.json --out model.onnx --channels 32 --verify
  python spec_to_onnx.py spec.json --out model.onnx --opset 18 --seed-tag a
"""
import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

TEMPLATE_OPS = {
    # 模板 seq 记号 -> ONNX op。L1 源下这些全是"占位"，不是识别结果。
    "conv": "Conv",
    "norm": "BatchNormalization",  # 推理模式（training_mode 默认 0）单输出；名字是 BatchNormalization 不是 BatchNorm
    "act": "Relu",
    "pool": "MaxPool",
    "reshape": "Identity",  # reshape/pad/resize 语义在 L1 不可考，退化为恒等
    "agg": "Identity",      # 汇聚在 forward 里显式展开为 Add 链
    "unknown": "Conv",
    "other": "Conv",
}

DEFAULT_HW = 64
COMPAT_OPSET = 17  # 与 IR 10 配套，ORT 1.x 全系可载
COMPAT_IR = 10


def det_tensor(shape, tag: str, scale: float = 0.02):
    """确定性权重：用 tag 的哈希做相位，按线性下标取正弦。

    不用 numpy.random 是为了跨 numpy 版本拿到同一份字节（Generator 的流稳定性
    只承诺同一版本内），否则"两次运行哈希相同"这条验收会假失败。
    """
    import numpy as np

    h = hashlib.sha256(tag.encode("utf-8")).digest()
    phase = int.from_bytes(h[:4], "big") / 2**32 * 2 * math.pi
    freq = 1e-3 + int.from_bytes(h[4:8], "big") / 2**32 * 1e-2
    n = 1
    for d in shape:
        n *= d
    flat = np.sin(np.arange(n, dtype=np.float64) * freq + phase) * scale
    return flat.reshape(shape).astype(np.float32)


def det_const(shape, value, dtype="float32"):
    import numpy as np

    return np.full(shape, value, dtype=dtype)


def cls_name(block_id: str) -> str:
    return "".join(p[:1].upper() + p[1:] for p in block_id.replace("-", "_").split("_") if p)


def node_count_of(spec: dict) -> dict:
    """按同一套展开规则预算节点数，供 --verify 与 spec_lint 对账。

    `template_only` 与 spec_lint.py 的口径一致（只算模板展开）；
    `total` 额外加上汇合 Add 链（n 条入边 → n-1 个 Add）。两者差值恒定等于
    汇合点的 (入边数-1) 之和——差额不是漂移，别去"修"它。
    """
    templates = {t["id"]: t["seq"] for t in spec["templates"]}
    radj = {}
    for link in spec.get("links", []):
        radj.setdefault(link["to"], []).append(link["from"])
    total, template_only, per_block = 0, 0, {}
    for block in spec["blocks"]:
        seq_len = len(templates[block["template"]]) * int(block.get("repeat", 1))
        merges = max(0, len(radj.get(block["id"], [])) - 1)  # n 入边要 n-1 个 Add
        per_block[block["id"]] = seq_len + merges
        template_only += seq_len
        total += seq_len + merges
    return {"total": total, "template_only": template_only, "per_block": per_block}


def resolve_versions(profile: str, opset_arg, ir_arg) -> tuple[int, int]:
    """两档 profile：compat 求"字节稳定 + 旧 runtime 可读"，latest 求"当前 onnx 支持的最高版"。

    为什么不让默认值跟着 onnx 升级走：opset 一旦随包漂移，同一份 spec 在不同机器上会
    生成不同字节，"两次运行哈希相同"这条验收就失去意义。要最新就显式要。
    """
    import onnx
    import onnx.defs

    max_opset, max_ir = onnx.defs.onnx_opset_version(), onnx.IR_VERSION
    opset, ir = (max_opset, max_ir) if profile == "latest" else (COMPAT_OPSET, COMPAT_IR)
    if opset_arg:
        opset = max_opset if str(opset_arg) == "latest" else int(opset_arg)
    if ir_arg:
        ir = max_ir if str(ir_arg) == "latest" else int(ir_arg)
    return opset, ir


def build(spec, channels: int, opset: int, hw: int, seed_tag: str, ir: int = 10):
    import numpy as np
    import onnx
    from onnx import TensorProto, helper

    src = spec.get("source", {})
    in_ch = int(src.get("channels", 3))
    templates = {t["id"]: t["seq"] for t in spec["templates"]}
    blocks = spec["blocks"]

    adj, radj = {}, {}
    for link in spec.get("links", []):
        adj.setdefault(link["from"], []).append(link["to"])
        radj.setdefault(link["to"], []).append(link["from"])

    init, nodes = [], []

    def add_init(name, arr):
        init.append(helper.make_tensor(name, TensorProto.FLOAT, list(arr.shape), arr.ravel()))
        return name

    tensors_out = {}  # block_id -> 产出张量名
    for bi, block in enumerate(blocks):
        bid = block["id"]
        safe = bid.replace("/", "_")
        seq = list(templates[block["template"]]) * int(block.get("repeat", 1))
        ins = radj.get(bid, [])

        # ---- 汇聚：n 条入边按 Add 链累加（源图红框为双入边，Add 是结构占位而非识别）----
        if not ins:
            cur = "input"
            c_in = in_ch
        else:
            cur = tensors_out[ins[0]]
            c_in = channels
            for k, pred in enumerate(ins[1:], start=1):
                merged = f"{safe}_merge{k}"
                nodes.append(helper.make_node("Add", [cur, tensors_out[pred]], [merged], name=f"{bid}/merge{k}"))
                cur = merged

        # ---- 块体：按模板 seq 逐算子展开 ----
        for ui, kind in enumerate(seq):
            op = TEMPLATE_OPS.get(kind, "Conv")
            outs = f"{safe}_u{ui}"
            if op == "Conv":
                w = add_init(f"{safe}_u{ui}_W", det_tensor((channels, c_in, 3, 3), f"{seed_tag}|{bid}|{ui}|W"))
                nodes.append(helper.make_node(
                    "Conv", [cur, w], [outs], name=f"{bid}/u{ui}/Conv",
                    kernel_shape=[3, 3], pads=[1, 1, 1, 1], strides=[1, 1]))
                c_in = channels
            elif op == "BatchNormalization":
                # scale=1 / B=0 / mean=0 / var=1 => 恒等；training_mode 缺省 0 => 只输出 Y
                args = [cur]
                for nm, val in (("scale", 1.0), ("B", 0.0), ("mean", 0.0), ("var", 1.0)):
                    args.append(add_init(f"{safe}_u{ui}_{nm}", det_const((c_in,), val)))
                nodes.append(helper.make_node(
                    "BatchNormalization", args, [outs], name=f"{bid}/u{ui}/BatchNormalization",
                    epsilon=1e-5, momentum=0.9))
            elif op == "Relu":
                nodes.append(helper.make_node("Relu", [cur], [outs], name=f"{bid}/u{ui}/Relu"))
            elif op == "MaxPool":
                nodes.append(helper.make_node(
                    "MaxPool", [cur], [outs], name=f"{bid}/u{ui}/MaxPool", kernel_shape=[2, 2], strides=[2, 2]))
            else:  # Identity：reshape / agg 等不可考语义的占位
                nodes.append(helper.make_node("Identity", [cur], [outs], name=f"{bid}/u{ui}/{op}"))
            cur = outs
        tensors_out[bid] = cur

    # ---- 图边界：无入边的块接收图输入，无出边的块产出图输出 ----
    sources = [b["id"] for b in blocks if not radj.get(b["id"])]
    sinks = [b["id"] for b in blocks if not adj.get(b["id"])]

    graph_in = [helper.make_tensor_value_info("input", TensorProto.FLOAT, [1, in_ch, hw, hw])]
    graph_out = [helper.make_tensor_value_info(tensors_out[s], TensorProto.FLOAT, [1, channels, hw, hw]) for s in sinks]

    doc = (
        f"graph-shot-to-onnx structural clone | level={src.get('level', '?')} | "
        f"source={src.get('width', '?')}x{src.get('height', '?')} label_px={src.get('label_px', '?')} | "
        f"spec={spec.get('name', '?')} | ops are placeholders, weights are synthetic"
    )
    graph = helper.make_graph(nodes, spec.get("name", "graph-shot-clone"), graph_in, graph_out, initializer=init, doc_string=doc)
    model = helper.make_model(
        graph, producer_name="graph-shot-to-onnx", opset_imports=[helper.make_opsetid("", opset)], doc_string=doc)
    model.ir_version = min(model.ir_version, ir)  # compat 档给 10（ORT 1.x 全系可载），latest 档给 IR_VERSION
    if ir > onnx.IR_VERSION:
        raise SystemExit(f"ir={ir} 超过本机 onnx 支持的上限 {onnx.IR_VERSION}")
    return model, {"sources": sources, "sinks": sinks, "in_ch": in_ch}


def verify(path: Path, spec: dict, channels: int, hw: int) -> tuple[bool, list[str]]:
    """四级验收：V1 checker / V2 shape inference / V3 真跑 / V4 结构对账。"""
    import numpy as np
    import onnx
    import onnxruntime as ort

    lines, ok = [], True

    model = onnx.load(str(path))
    onnx.checker.check_model(model, full_check=True)
    lines.append(f"[V1] checker: PASS (ir_version={model.ir_version}, nodes={len(model.graph.node)}, initializers={len(model.graph.initializer)})")

    inferred = onnx.shape_inference.infer_shapes(model)
    out_vi = inferred.graph.output[0]
    dims = [d.dim_value for d in out_vi.type.tensor_type.shape.dim]
    lines.append(f"[V2] shape_inference: PASS output={out_vi.name}{dims}")
    if dims != [1, channels, hw, hw]:
        lines.append(f"[V2] MISMATCH 期望 [1,{channels},{hw},{hw}]")
        ok = False

    sess = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    x = np.zeros((1, 3, hw, hw), dtype=np.float32)
    y = sess.run(None, {sess.get_inputs()[0].name: x})[0]
    finite = bool(np.isfinite(y).all())
    lines.append(f"[V3] onnxruntime: PASS out={y.shape} dtype={y.dtype} finite={finite}")
    if y.shape != (1, channels, hw, hw) or not finite:
        ok = False

    # V4：结构对账——只比可对账的量，不比算子名
    hist = {}
    for n in model.graph.node:
        hist[n.op_type] = hist.get(n.op_type, 0) + 1
    est = spec.get("est_node_count", 0)
    tol = spec.get("est_tolerance", 0.25)
    actual = len(model.graph.node)
    budget = node_count_of(spec)
    dev = abs(actual - est) / est if est else 0.0
    lines.append(
        f"[V4] 节点数: 生成 {actual} / 预算 {budget['total']}（模板 {budget['template_only']}+汇合 Add）"
        f" / 目测 {est} / 偏差 {dev * 100:.1f}%（容差 {tol * 100:.0f}%）")
    lines.append(f"[V4] 算子分布: {dict(sorted(hist.items(), key=lambda kv: -kv[1]))}")
    if actual != budget["total"]:
        lines.append("[V4] 生成数 != 预算数 -> 展开规则与预算函数已经漂移，先对齐再谈保真")
        ok = False
    if dev > tol:
        lines.append("[V4] 偏差超容差 -> 回 S1 重数分叉点与 motif 重复次数")
        ok = False
    return ok, lines


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="graph-shot-spec/1 -> .onnx（结构克隆，不含精度语义）")
    ap.add_argument("spec")
    ap.add_argument("--out", default=None, help="输出 .onnx 路径；省略则只打印摘要")
    ap.add_argument("--channels", type=int, default=32)
    ap.add_argument("--profile", choices=("compat", "latest"), default="compat",
                    help="compat=opset17/ir10（默认，字节稳定、旧 runtime 可读）；latest=当前 onnx 支持的最高 opset/IR")
    ap.add_argument("--opset", default=None, help="整数或 latest；覆盖 profile")
    ap.add_argument("--ir", default=None, help="整数或 latest；覆盖 profile")
    ap.add_argument("--hw", type=int, default=DEFAULT_HW)
    ap.add_argument("--seed-tag", default="v1", help="权重哈希前缀；换值即换权重，拓扑不变")
    ap.add_argument("--verify", action="store_true", help="写完立即跑 V1~V4 验收")
    args = ap.parse_args(argv)

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    if spec.get("schema") != "graph-shot-spec/1":
        print(f"FATAL: schema 不是 graph-shot-spec/1: {spec.get('schema')!r}", file=sys.stderr)
        return 2

    budget = node_count_of(spec)
    opset, ir = resolve_versions(args.profile, args.opset, args.ir)
    model, meta = build(spec, args.channels, opset, args.hw, args.seed_tag, ir)
    print(f"profile={args.profile} opset={opset} ir={ir}")
    print(f"blocks={len(spec['blocks'])} 预算节点={budget['total']}"
          f"（模板 {budget['template_only']} + 汇合 Add） 实生成={len(model.graph.node)} "
          f"sources={meta['sources']} sinks={meta['sinks']} in_ch={meta['in_ch']}")

    if not args.out:
        print("（未指定 --out，仅打印摘要）")
        return 0

    import onnx

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    onnx.save(model, str(out))
    digest = hashlib.sha256(out.read_bytes()).hexdigest()[:16]
    print(f"written: {out}  ({out.stat().st_size / 1024:.1f} KiB)  sha256={digest}")

    if args.verify:
        ok, lines = verify(out, spec, args.channels, args.hw)
        for line in lines:
            print(line)
        if not ok:
            print("VERIFY_FAILED")
            return 1
        print("VERIFY_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
