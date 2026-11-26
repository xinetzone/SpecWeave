#!/usr/bin/env python3
"""把图结构规格（graph-shot-spec/1）生成为可运行的 PyTorch 骨架代码。

设计取舍：**不伪造 .onnx 二进制**。位图里没有权重与算子属性，直接拼 protobuf
只能产出一个「长得像」但语义为假的模型；本脚本改为生成 PyTorch 源码，由用户在
有 torch 的环境里 `torch.onnx.export` 导出真图——权重随机初始化，结构可审计，
导出后可用 Netron 与源图逐列比对。

纯标准库：只做文本生成，不 import torch。退出码 0 = 生成成功；1 = 规格有 error。

用法:
    python spec_to_torch.py spec.json --out model_skeleton.py
    python spec_to_torch.py spec.json            # 打印到 stdout
"""

import argparse
import keyword
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spec_lint import lint, load_spec  # noqa: E402


def ident(block_id):
    """把 block id 转成合法 Python 属性名（关键字与非标识符字符会被修正）。"""
    name = re.sub(r"\W", "_", block_id)
    if name[:1].isdigit():
        name = "b_" + name
    if keyword.iskeyword(name):
        name += "_b"
    return name


def cls_name(block_id):
    return "".join(part.capitalize() for part in ident(block_id).split("_")) or "Block"

HEADER = '''"""自动生成的模型骨架 —— 由 graph-shot-to-onnx 从图结构规格生成。

来源规格: {spec_name}
保真等级: {level}（{level_desc}）
生成器:   graph-shot-to-onnx/scripts/spec_to_torch.py

使用方式:
    python {module_name} --export model.onnx     # 导出 ONNX 并用 Netron 与源图比对

警告：除标注 verified 的部分外，算子选择均为结构等价占位，**不代表原模型精度**。
"""

import torch
import torch.nn as nn

# 占位通道数：图片无法给出，按任务规模自调；导入后真正训练前必须替换。
CH = {channels}


def _block_ops(seq, ch, ch_in=None):
    """按算子类序列拼一个占位块。unknown 一律用 Conv 占位并留 TODO。

    ch_in 用于汇聚块：多入边时通道数是 ch * 入边数，需在首层投影回 ch。
    """
    layers = []
    cur_in = ch_in or ch
    for kind in seq:
        if kind in ("conv", "unknown", "other"):
            layers += [nn.Conv2d(cur_in, ch, 3, padding=1, bias=False),  # TODO(verify): op 未确认
                       ]
            cur_in = ch
        elif kind == "norm":
            layers.append(nn.BatchNorm2d(cur_in))
        elif kind == "act":
            layers.append(nn.ReLU(inplace=True))
        elif kind == "pool":
            layers.append(nn.MaxPool2d(2))
        elif kind == "reshape":
            layers.append(nn.Identity())  # TODO(verify): reshape/pad/resize 语义待确认
        elif kind == "agg":
            layers.append(nn.Identity())  # 汇聚在 forward 里显式实现
    return nn.Sequential(*layers)
'''


def emit(spec, module_name="model_skeleton", channels=64):
    src = spec.get("source", {})
    level = src.get("level", "L1")
    level_desc = {
        "L1": "仅拓扑骨架，算子名与属性不可考",
        "L2": "位图 + 可读标签，算子级可辨，权重仍不可得",
        "L3": "矢量图/PDF，文本可提取，算子与形状可辨",
        "L4": "原件（.onnx/.pt），无需重建",
    }.get(level, "未知")

    templates = {t["id"]: t for t in spec.get("templates", [])}
    blocks = spec["blocks"]
    lines = [HEADER.format(
        spec_name=spec.get("name", "<unnamed>"),
        level=level,
        level_desc=level_desc,
        module_name=module_name,
        channels=channels,
    )]

    # 连线表：先建好，才能按入边数算出每个块的输入通道
    adj, radj = {}, {}
    for link in spec.get("links", []):
        adj.setdefault(link["from"], []).append(link["to"])
        radj.setdefault(link["to"], []).append(link["from"])

    # 每个 block 一个子模块
    for block in blocks:
        seq = list(templates[block["template"]]["seq"])
        n_in = len(radj.get(block["id"], []))
        if n_in > 1 and seq and seq[0] not in ("conv", "unknown", "other"):
            # 汇聚块首层必须是 conv 才能把 ch*n_in 投影回 ch；否则 Identity 会把宽通道漏给下游
            seq = ["conv"] + seq
        cls = cls_name(block["id"])
        lines.append(f'\nclass {cls}(nn.Module):')
        lines.append(f'    """{block["id"]}: x{block.get("repeat", 1)} 次重复，序列 {seq}"""')
        lines.append("    def __init__(self, ch, ch_in=None):")
        lines.append("        super().__init__()")
        lines.append(f"        self.body = _block_ops({seq!r}, ch, ch_in)")
        lines.append("        self.repeat = %d" % int(block.get("repeat", 1)))
        lines.append("")
        lines.append("    def forward(self, x):")
        lines.append("        for _ in range(self.repeat):")
        lines.append("            x = self.body(x)")
        lines.append("        return x")

    # 顶层网络
    lines.append("\n\nclass ReconstructedNet(nn.Module):")
    lines.append('    """按规格连线拼装的顶层网络；列间汇聚在 forward 显式处理。"""')
    lines.append("    def __init__(self, ch=CH):")
    lines.append("        super().__init__()")
    for block in blocks:
        cls = cls_name(block["id"])
        attr = ident(block["id"])
        n_in = len(radj.get(block["id"], []))
        if n_in > 1:
            lines.append(f"        # 汇聚块：{n_in} 条入边按 concat 汇合，首层投影回 ch")
            lines.append(f"        self.{attr} = {cls}(ch, ch_in=ch * {n_in})")
        else:
            lines.append(f"        self.{attr} = {cls}(ch)")

    lines.append("")
    lines.append("    def forward(self, x):")
    lines.append("        outs = {}")
    lines.append("        x = self.%s(x)" % ident(blocks[0]["id"]))
    lines.append("        outs[%r] = x" % blocks[0]["id"])
    for block in blocks[1:]:
        bid = block["id"]
        preds = radj.get(bid, [])
        if len(preds) == 1:
            lines.append(f"        outs[{bid!r}] = self.{ident(bid)}(outs[{preds[0]!r}])")
        elif len(preds) > 1:
            joined = ", ".join(f"outs[{p!r}]" for p in preds)
            lines.append(
                f"        # TODO(verify): 汇聚的具体算子（cat / add / mul）图片不可辨，默认 concat"
            )
            lines.append(f"        outs[{bid!r}] = self.{ident(bid)}(torch.cat([{joined}], dim=1))")
        else:
            lines.append(f"        outs[{bid!r}] = self.{ident(bid)}(x)  # 无入边，按顺序兜底")
    last = blocks[-1]["id"]
    lines.append(f"        return outs[{last!r}]")

    lines.append('''

def build(ch=CH):
    return ReconstructedNet(ch)


if __name__ == "__main__":
    import argparse as _ap

    p = _ap.ArgumentParser(description="导出骨架模型为 ONNX")
    p.add_argument("--export", metavar="PATH", help="导出 ONNX 的落盘路径")
    p.add_argument("--channels", type=int, default=CH)
    a = p.parse_args()
    net = build(a.channels).eval()
    dummy = torch.randn(1, a.channels, 64, 64)
    with torch.no_grad():
        y = net(dummy)
    print("forward ok:", tuple(y.shape))
    if a.export:
        torch.onnx.export(
            net, dummy, a.export,
            input_names=["input"], output_names=["output"],
            opset_version=17, dynamo=False,
        )
        print("exported:", a.export)
''')
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="把图结构规格生成为 PyTorch 骨架代码（只生成文本，不执行、不联网）"
    )
    parser.add_argument("spec", help="规格 JSON 路径")
    parser.add_argument("--out", help="输出 .py 路径；缺省打印到 stdout")
    parser.add_argument("--channels", type=int, default=64, help="占位通道数（默认 64）")
    parser.add_argument("--strict", action="store_true", help="规格存在 warn 时也拒绝生成")
    args = parser.parse_args(argv)

    spec = load_spec(args.spec)
    report = lint(spec)
    if report["errors"] or (args.strict and report["warns"]):
        for item in report["errors"] + (report["warns"] if args.strict else []):
            print(f"ERROR  {item}", file=sys.stderr)
        print("拒绝生成：先修规格（见 spec_lint.py 输出）", file=sys.stderr)
        return 1

    module_name = Path(args.out).stem if args.out else "model_skeleton"
    code = emit(spec, module_name=module_name, channels=args.channels)
    if args.out:
        target = Path(args.out)
        if target.exists() and target.read_text(encoding="utf-8") == code:
            print(f"unchanged: {args.out}")
            return 0
        target.write_text(code, encoding="utf-8", newline="\n")
        print(f"written: {args.out}")
    else:
        print(code)
    return 0


if __name__ == "__main__":
    sys.exit(main())
