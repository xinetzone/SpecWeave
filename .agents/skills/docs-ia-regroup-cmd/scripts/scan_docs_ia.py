#!/usr/bin/env python3
"""文档库信息架构体检与重组规划（只读）。

子命令：
  scan     结构与体量事实：总量、分层统计、可达性、索引覆盖、frontmatter 覆盖、重名文件
  diagnose 分组诊断：并行/重复分类、运行产物目录、严格孤儿产物目录、不可达分布
  plan     重组规划：孤儿产物目录 → 归档区的迁移映射与需改索引清单（不写盘）

设计原则：零第三方依赖、只读、输出可机械复核（JSON + 文本摘要）。
"""
import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path

DEFAULT_MARKERS = ("insight-extraction.md", "execution-retrospective.md", "export-suggestions.md")
DEFAULT_EXCLUDES = (".venv", "_build", "__pycache__", ".git", "node_modules")
TOCTREE_RE = re.compile(r"```\{toctree\}[^\n]*\n(.*?)```", re.S)
MD_LINK_RE = re.compile(r"\]\(([^)\s]+?)\)")


def walk_md(root, excludes):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in excludes]
        for fn in filenames:
            if fn.endswith(".md"):
                yield (Path(dirpath) / fn).resolve()


def load(files):
    texts = {}
    for f in files:
        try:
            texts[f] = f.read_text(encoding="utf-8", errors="replace")
        except OSError:
            texts[f] = ""
    return texts


def build_edges(root, files, texts):
    existing = set(files)
    edges = defaultdict(set)
    for f in files:
        text = texts[f]
        for block in TOCTREE_RE.findall(text):
            for line in block.splitlines():
                line = line.strip()
                if not line or line.startswith(":"):
                    continue
                target = line.split("<")[-1].rstrip(">").strip()
                if target.startswith(("http://", "https://")):
                    continue
                if target.startswith("/"):
                    cands = [root / (target.lstrip("/") + ".md")]
                else:
                    cands = [f.parent / (target + ".md"), f.parent / target / "index.md"]
                for c in cands:
                    if c.resolve() in existing:
                        edges[f].add(c.resolve())
                        break
        for m in MD_LINK_RE.findall(text):
            t = m.split("#")[0].strip()
            if not t or t.startswith(("http://", "https://", "mailto:", "file:", "#")):
                continue
            c = (f.parent / t).resolve()
            if c in existing and c != f:
                edges[f].add(c)
    return edges


def reachable(root, edges):
    start = (root / "index.md").resolve()
    if start not in edges and not start.exists():
        return set(), start
    seen, q = {start}, deque([start])
    while q:
        cur = q.popleft()
        for nxt in edges.get(cur, ()):
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return seen, start


def norm(name):
    s = name.lower().replace("_", "-")
    s = re.sub(r"[^a-z0-9-]", "", s)
    return s.rstrip("s") or s


def frontmatter_keys(text):
    if not text.startswith("---"):
        return set()
    parts = text.split("---", 2)
    if len(parts) < 3:
        return set()
    return {line.split(":", 1)[0].strip() for line in parts[1].splitlines() if ":" in line}


def artifact_dirs(files, markers, min_markers=3):
    """识别命令运行产物目录：同一目录内出现的标记文件数 >= min_markers。"""
    hits = defaultdict(set)
    for f in files:
        if f.name in markers:
            hits[f.parent].add(f.name)
    dirs = {d for d, s in hits.items() if len(s) >= min_markers}
    if not dirs:
        return set()
    tops = set()
    for d in dirs:
        p = d
        while p.parent in hits:
            p = p.parent
        tops.add(p)
    return tops


def owner_map(files, tops):
    def owner(path):
        for d in tops:
            try:
                path.relative_to(d)
                return d
            except ValueError:
                continue
        return None
    return owner


def cmd_scan(args):
    root = Path(args.path).resolve()
    files = list(walk_md(root, set(args.exclude)))
    texts = load(files)
    top = Counter()
    sub = Counter()
    sizes = Counter()
    fm = Counter()
    for f in files:
        rel = f.relative_to(root).parts
        t = rel[0] if len(rel) > 1 else "_root"
        top[t] += 1
        sizes[t] += len(texts[f].encode("utf-8"))
        if len(rel) > 2:
            sub[f"{rel[0]}/{rel[1]}"] += 1
        for k in frontmatter_keys(texts[f]):
            fm[k] += 1
    index_dirs = {(f.parent) for f in files if f.name == "index.md"}
    no_index = []
    for d in {f.parent for f in files}:
        if d not in index_dirs:
            n = sum(1 for f in files if f.parent == d)
            no_index.append({"dir": str(d.relative_to(root)).replace("\\", "/"), "md": n})
    out = {
        "root": str(root),
        "md_files": len(files),
        "mb": round(sum(len(t.encode('utf-8')) for t in texts.values()) / 1024 / 1024, 1),
        "top": {k: {"md": v, "kb": round(sizes[k] / 1024, 1)} for k, v in top.most_common()},
        "second_level_top15": dict(sub.most_common(15)),
        "dirs_without_index": sorted(no_index, key=lambda x: -x["md"])[:30],
        "frontmatter_coverage": {k: fm[k] for k in ("id", "title", "source", "status", "maturity")},
    }
    return out


def cmd_diagnose(args):
    root = Path(args.path).resolve()
    files = list(walk_md(root, set(args.exclude)))
    texts = load(files)
    edges = build_edges(root, files, texts)
    seen, _ = reachable(root, edges)
    unreachable = [f for f in files if f not in seen]
    unreachable_indexes = [f for f in unreachable if f.name == "index.md"]
    unreachable_support = [f for f in unreachable if f.name != "index.md"]
    by_top = Counter()
    index_by_top = Counter()
    for f in unreachable:
        parts = f.relative_to(root).parts
        key = "/".join(parts[:2]) if len(parts) > 2 else (parts[0] if len(parts) > 1 else "_root")
        by_top[key] += 1
        if f.name == "index.md":
            index_by_top[key] += 1

    # 并行分类：同级目录归一化后同名
    parallel = defaultdict(list)
    for d in {f.parent for f in files}:
        if d == root:
            continue
        parallel[(str(d.parent), norm(d.name))].append(str(d.relative_to(root)).replace("\\", "/"))
    parallel_hits = {k[0] + "::" + k[1]: v for k, v in parallel.items() if len(v) > 1}

    tops = artifact_dirs(files, set(args.markers), args.min_markers)
    owner = owner_map(files, tops)
    inbound = Counter()
    for f in files:
        own = owner(f)
        for m in MD_LINK_RE.findall(texts[f]):
            t = m.split("#")[0].strip()
            if not t or t.startswith(("http://", "https://", "mailto:", "file:")):
                continue
            d = owner((f.parent / t).resolve())
            if d and d != own:
                inbound[d] += 1
    orphans = sorted(d for d in tops if inbound[d] == 0)
    archive_root = (root / args.archive_root).resolve()
    archived_orphans = [d for d in orphans if d.is_relative_to(archive_root)]
    orphans = [d for d in orphans if not d.is_relative_to(archive_root)]
    orphan_files = [f for f in files if owner(f) in set(orphans)]

    out = {
        "reachable": len(seen),
        "unreachable": len(unreachable),
        "unreachable_ratio": round(len(unreachable) / max(len(files), 1) * 100, 1),
        "unreachable_index_pages": len(unreachable_indexes),
        "unreachable_supporting_md": len(unreachable_support),
        "unreachable_by_group": dict(by_top.most_common(10)),
        "unreachable_index_by_group": dict(index_by_top.most_common(10)),
        "parallel_categories": parallel_hits,
        "artifact_dirs": len(tops),
        "artifact_md_files": sum(1 for f in files if owner(f) in tops),
        "strict_orphan_artifact_dirs": len(orphans),
        "strict_orphan_artifact_md": len(orphan_files),
        "already_archived_orphan_dirs": len(archived_orphans),
        "orphan_examples": [str(d.relative_to(root)).replace("\\", "/") for d in orphans[:10]],
    }
    return out


def cmd_plan(args):
    root = Path(args.path).resolve()
    files = list(walk_md(root, set(args.exclude)))
    texts = load(files)
    tops = artifact_dirs(files, set(args.markers), args.min_markers)
    owner = owner_map(files, tops)
    inbound = Counter()
    for f in files:
        own = owner(f)
        for m in MD_LINK_RE.findall(texts[f]):
            t = m.split("#")[0].strip()
            if not t or t.startswith(("http://", "https://", "mailto:", "file:")):
                continue
            d = owner((f.parent / t).resolve())
            if d and d != own:
                inbound[d] += 1
    orphans = sorted(d for d in tops if inbound[d] == 0)
    archive_root = (root / args.archive_root).resolve()
    orphans = [d for d in orphans if not d.is_relative_to(archive_root)]
    strip = Path(args.strip_prefix) if args.strip_prefix else None
    mapping = []
    parent_edits = defaultdict(list)
    for d in orphans:
        rel_parent = d.parent.relative_to(root)
        if strip:
            try:
                rel_parent = rel_parent.relative_to(strip)
            except ValueError:
                pass
        dest = Path(args.archive_root) / rel_parent / d.name
        mapping.append({
            "from": str(d.relative_to(root)).replace("\\", "/"),
            "to": str(dest).replace("\\", "/"),
        })
        idx = d.parent / "index.md"
        if idx.exists() and (d.name + "/index") in texts.get(idx.resolve(), ""):
            parent_edits[str(idx.relative_to(root)).replace("\\", "/")].append(d.name + "/index")
    return {
        "archive_root": str(Path(args.archive_root)),
        "orphan_dirs": len(mapping),
        "mapping_sample": mapping[:10],
        "mapping": mapping if args.full else None,
        "parent_index_edits": dict(parent_edits),
    }


def main():
    p = argparse.ArgumentParser(description="文档库信息架构体检与重组规划（只读）")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, fn in (("scan", cmd_scan), ("diagnose", cmd_diagnose), ("plan", cmd_plan)):
        sp = sub.add_parser(name)
        sp.add_argument("--path", default="docs")
        sp.add_argument("--json", action="store_true")
        sp.add_argument("--exclude", nargs="*", default=list(DEFAULT_EXCLUDES))
        sp.add_argument("--markers", nargs="*", default=list(DEFAULT_MARKERS))
        sp.add_argument("--min-markers", type=int, default=3,
                        help="同一目录内标记文件数达到该值才判为运行产物目录（默认 3）")
        sp.add_argument("--archive-root", default="retrospective/archives/runs",
                        help="归档区，相对 --path（默认 retrospective/archives/runs）")
        sp.set_defaults(func=fn)
    sp = sub.choices["plan"]
    sp.add_argument("--strip-prefix", default="")
    sp.add_argument("--full", action="store_true")
    args = p.parse_args()
    out = args.func(args)
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2, default=str))
    else:
        for k, v in out.items():
            if k in ("mapping",):
                continue
            print(f"{k}: {json.dumps(v, ensure_ascii=False, default=str)}")


if __name__ == "__main__":
    sys.exit(main())
