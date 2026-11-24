#!/usr/bin/env python3
"""图结构规格（graph-shot-spec/1）校验器与拓扑统计器。

用途：把「看图得到的结构假设」变成可机械校验、可审计的中间产物，在写任何
PyTorch 代码之前先证伪规格本身。纯标准库，无第三方依赖。

退出码：0 = 无 error（可含 warn）；1 = 存在 error；2 = 输入/解析失败。
"""

import argparse
import json
import sys
from pathlib import Path

SCHEMA_ID = "graph-shot-spec/1"
LEVELS = ("L1", "L2", "L3", "L4")
KINDS_OK = {"conv", "norm", "act", "agg", "pool", "reshape", "other", "unknown"}
LINK_KINDS = {"data", "skip"}


def load_spec(path):
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FATAL 读取失败: {exc}", file=sys.stderr)
        raise SystemExit(2)
    try:
        spec = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"FATAL JSON 解析失败: {exc}", file=sys.stderr)
        raise SystemExit(2)
    if not isinstance(spec, dict):
        print("FATAL 规格顶层必须是对象", file=sys.stderr)
        raise SystemExit(2)
    return spec


def expand_counts(spec):
    """按模板展开，返回 (展开节点数, 每块展开数)。"""
    templates = {t["id"]: t for t in spec.get("templates", [])}
    per_block = {}
    total = 0
    for block in spec.get("blocks", []):
        tpl = templates.get(block.get("template"))
        seq_len = len(tpl["seq"]) if tpl else 0
        n = seq_len * int(block.get("repeat", 1))
        per_block[block["id"]] = n
        total += n
    return total, per_block


def find_cycle(blocks, adj):
    """DFS 三色标记找环；返回环上节点序列或 None。"""
    state = {b: 0 for b in blocks}  # 0 未访问 1 在栈 2 完成
    stack = []

    def visit(node):
        state[node] = 1
        stack.append(node)
        for nxt in adj.get(node, []):
            if state[nxt] == 1:
                return stack[stack.index(nxt):] + [nxt]
            if state[nxt] == 0:
                found = visit(nxt)
                if found:
                    return found
        stack.pop()
        state[node] = 2
        return None

    for b in blocks:
        if state[b] == 0:
            found = visit(b)
            if found:
                return found
    return None


def lint(spec):
    errors, warns = [], []
    ids = [b.get("id") for b in spec.get("blocks", [])]
    tpl_ids = {t.get("id") for t in spec.get("templates", [])}

    if spec.get("schema") != SCHEMA_ID:
        errors.append(f"schema 必须为 {SCHEMA_ID}，实际 {spec.get('schema')!r}")
    if not ids:
        errors.append("blocks 为空")
    if len(ids) != len(set(ids)):
        dup = sorted({i for i in ids if ids.count(i) > 1})
        errors.append(f"block id 重复: {dup}")

    src = spec.get("source") or {}
    level = src.get("level")
    if level not in LEVELS:
        errors.append(f"source.level 必须属于 {LEVELS}，实际 {level!r}")

    for tpl in spec.get("templates", []):
        bad = [k for k in tpl.get("seq", []) if k not in KINDS_OK]
        if bad:
            errors.append(f"模板 {tpl.get('id')} 含非法算子类 {bad}")
        if not tpl.get("seq"):
            errors.append(f"模板 {tpl.get('id')} 的 seq 为空")

    for block in spec.get("blocks", []):
        if block.get("template") not in tpl_ids:
            errors.append(f"block {block.get('id')} 引用不存在的模板 {block.get('template')!r}")
        if int(block.get("repeat", 0)) < 1:
            errors.append(f"block {block.get('id')} 的 repeat 必须 >= 1")
        if block.get("confidence") not in {"verified", "inferred", "unknown"}:
            errors.append(f"block {block.get('id')} 的 confidence 非法")
        if block.get("confidence") == "verified" and level in ("L1",):
            errors.append(f"block {block.get('id')} 在 L1 源上不得标 verified（标签不可读）")

    adj, radj = {}, {}
    for link in spec.get("links", []):
        a, b = link.get("from"), link.get("to")
        if a not in ids or b not in ids:
            errors.append(f"链接端点不存在: {a!r} -> {b!r}")
            continue
        if a == b:
            errors.append(f"自环: {a}")
        if link.get("kind") not in LINK_KINDS:
            errors.append(f"链接 {a}->{b} 的 kind 非法: {link.get('kind')!r}")
        adj.setdefault(a, []).append(b)
        radj.setdefault(b, []).append(a)

    cycle = find_cycle(ids, adj) if ids and not errors else None
    if cycle:
        errors.append("存在环: " + " -> ".join(cycle))

    sources = [b for b in ids if not radj.get(b)]
    sinks = [b for b in ids if not adj.get(b)]
    if len(sources) != 1:
        errors.append(f"入源必须恰好 1 个（图为单输入），实际 {len(sources)}: {sources}")
    if len(sinks) != 1:
        warns.append(f"汇点数量为 {len(sinks)}（多输出模型可接受，但须在 observations 说明）: {sinks}")

    branches = [b for b in ids if len(adj.get(b, [])) > 1]
    merges = [b for b in ids if len(radj.get(b, [])) > 1]
    cols = sorted({int(b.get("col", 0)) for b in spec.get("blocks", [])})

    total, per_block = expand_counts(spec)
    est = spec.get("est_node_count")
    tol = float(spec.get("est_tolerance", 0.25))
    if not isinstance(est, int) or est <= 0:
        warns.append("缺少 est_node_count，无法与目测清点对账")
    else:
        delta = (total - est) / est
        if abs(delta) > tol:
            errors.append(
                f"展开节点数 {total} 与目测 {est} 偏差 {delta:+.1%}，超出容差 ±{tol:.0%}"
            )
        elif abs(delta) > tol / 2:
            warns.append(f"展开节点数 {total} 与目测 {est} 偏差 {delta:+.1%}，接近容差边界")

    blocks = spec.get("blocks", [])
    conf = {"verified": 0, "inferred": 0, "unknown": 0}
    for block in blocks:
        conf[block.get("confidence", "unknown")] = conf.get(block.get("confidence", "unknown"), 0) + 1
    if conf["verified"] == 0:
        warns.append("全部 block 均为推测级，产物只能当作结构基线，不可宣称等价复现")

    return {
        "errors": errors,
        "warns": warns,
        "stats": {
            "blocks": len(blocks),
            "expanded_nodes": total,
            "est_node_count": est,
            "columns": len(cols),
            "branch_blocks": branches,
            "merge_blocks": merges,
            "skip_links": [l for l in spec.get("links", []) if l.get("kind") == "skip"],
            "confidence": conf,
            "per_block_nodes": per_block,
        },
    }


def to_mermaid(spec):
    lines = ["flowchart TD"]
    for block in spec.get("blocks", []):
        label = f"{block['id']}<br/>x{block.get('repeat', 1)}"
        lines.append(f'    {block["id"]}["{label}"]')
    for link in spec.get("links", []):
        arrow = "-.->" if link.get("kind") == "skip" else "-->"
        lines.append(f'    {link["from"]} {arrow} {link["to"]}')
    return "\n".join(lines)


def to_dot(spec):
    lines = ["digraph G {", "  rankdir=TB;", "  node [shape=box];"]
    for block in spec.get("blocks", []):
        lines.append(f'  "{block["id"]}" [label="{block["id"]} x{block.get("repeat", 1)}"];')
    for link in spec.get("links", []):
        style = ' [style=dashed]' if link.get("kind") == "skip" else ""
        lines.append(f'  "{link["from"]}" -> "{link["to"]}"{style};')
    lines.append("}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="校验 graph-shot-spec/1 图结构规格并输出拓扑统计（只读，不写任何文件）"
    )
    parser.add_argument("spec", help="规格 JSON 路径")
    parser.add_argument("--json", action="store_true", help="以 JSON 输出完整结果")
    parser.add_argument("--mermaid", action="store_true", help="输出 Mermaid flowchart")
    parser.add_argument("--dot", action="store_true", help="输出 Graphviz DOT")
    parser.add_argument(
        "--strict", action="store_true", help="把 warn 也视为失败（退出码 1）"
    )
    args = parser.parse_args(argv)

    spec = load_spec(args.spec)
    report = lint(spec)

    if args.mermaid:
        print(to_mermaid(spec))
    elif args.dot:
        print(to_dot(spec))
    elif args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for item in report["errors"]:
            print(f"ERROR  {item}")
        for item in report["warns"]:
            print(f"WARN   {item}")
        stats = report["stats"]
        print(
            f"STAT   blocks={stats['blocks']} nodes={stats['expanded_nodes']} "
            f"est={stats['est_node_count']} cols={stats['columns']} "
            f"branch={len(stats['branch_blocks'])} merge={len(stats['merge_blocks'])} "
            f"skip={len(stats['skip_links'])} conf={stats['confidence']}"
        )
        print(f"RESULT errors={len(report['errors'])} warns={len(report['warns'])}")

    if report["errors"]:
        return 1
    if args.strict and report["warns"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
