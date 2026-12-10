"""门禁告警分诊：独立复算 + 三类归因 + 计数边界输出。

只读：不修改任何文件。
用法：
    python triage_gate_warnings.py --gate .agents/scripts/docs-metadata/check-frontmatter.py \
        --dir docs --sample 0

设计要点（见 SKILL.md S1）：
  - 绝不复用门禁输出的字段值做判断（那正是被怀疑对象）
  - 顶层字段提取锚定行首，不 strip 缩进
  - 数字必须带计数边界
"""

import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

FM_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)
H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.M)
TOP_TITLE = re.compile(r"^title:\s*(.+?)\s*$", re.M)
TOP_SOURCE = re.compile(r"^source\s*:", re.M)
TOP_SOURCES = re.compile(r"^sources\s*:", re.M)

WARN_TITLE = "title字段与H1标题不一致"
WARN_SOURCE = "派生产物缺少source溯源字段"


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="门禁告警分诊（只读）")
    ap.add_argument("--gate", required=True, help="门禁脚本路径")
    ap.add_argument("--dir", required=True, help="扫描目录")
    ap.add_argument("--root", default=".", help="项目根（解析相对路径用）")
    ap.add_argument("--python", default=sys.executable, help="解释器")
    ap.add_argument("--sample", type=int, default=0, help="抽样数，0=全量")
    return ap.parse_args()


def run_gate(args: argparse.Namespace) -> str:
    r = subprocess.run(
        [args.python, args.gate, "--dir", args.dir],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return r.stdout


def collect_warnings(gate_out: str, root: Path) -> dict[str, list[str]]:
    """按文件聚合告警类型。"""
    cur = None
    out: dict[str, list[str]] = {}
    for line in gate_out.splitlines():
        s = line.strip()
        if s.startswith("❌ "):
            cur = s[2:].strip()
            out.setdefault(cur, [])
        elif s.startswith("[") and cur:
            if WARN_TITLE in s or WARN_SOURCE in s:
                out[cur].append(s)
    return {k: v for k, v in out.items() if v}


def triage_title(rel: str, root: Path) -> tuple[str, str]:
    """独立复算 title/H1 告警。返回 (类别, 说明)。"""
    p = root / rel
    if not p.exists():
        return "无法解析", "文件不存在"
    txt = p.read_text(encoding="utf-8", errors="replace")
    m = FM_RE.match(txt)
    if not m:
        return "无法解析", "无 frontmatter"
    tm = TOP_TITLE.search(m.group(1))
    hm = H1_RE.search(txt)
    if not tm or not hm:
        return "无法解析", "缺顶层 title 或 H1"
    top = tm.group(1).strip().strip('"').strip("'")
    h1 = hm.group(1).strip()
    # 门禁判定逻辑：对顶层 title 复算
    would_warn = (top != h1) and (not top.endswith(h1))
    if would_warn:
        return "真缺陷", f"title={top!r} H1={h1!r}"
    return "校验器误读", f"顶层 title 与 H1 一致（{top!r}），门禁取了嵌套值"


def triage_source(rel: str, root: Path) -> tuple[str, str]:
    """独立复算 source 告警。"""
    p = root / rel
    if not p.exists():
        return "无法解析", "文件不存在"
    m = FM_RE.match(p.read_text(encoding="utf-8", errors="replace"))
    if not m:
        return "无法解析", "无 frontmatter"
    fm = m.group(1)
    if TOP_SOURCE.search(fm):
        return "真缺陷", "顶层有 source（门禁仍报，需查判定条件）"
    if TOP_SOURCES.search(fm):
        return "口径不匹配", "顶层有 sources（复数），门禁只认 source（单数）"
    return "真缺陷", "顶层既无 source 也无 sources"


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()

    gate_out = run_gate(args)
    warns = collect_warnings(gate_out, root)

    # 计数边界
    all_md = sorted(Path(args.dir).rglob("*.md"))
    vis_md = [p for p in all_md if not any(seg.startswith(".") for seg in p.parts)]

    print("=" * 60)
    print("门禁告警分诊（只读）")
    print("=" * 60)
    print(f"扫描目录      : {args.dir}")
    print(f"门禁脚本      : {args.gate}")
    print(f"md 总数(含隐藏): {len(all_md)}")
    print(f"md 总数(不含隐藏): {len(vis_md)}")
    if len(all_md) != len(vis_md):
        print(f"  ⚠️ 边界差异 {len(all_md)-len(vis_md)} 个文件位于隐藏目录")
    print(f"有告警的文件  : {len(warns)}")

    title_files = [f for f, ws in warns.items() if any(WARN_TITLE in w for w in ws)]
    source_files = [f for f, ws in warns.items() if any(WARN_SOURCE in w for w in ws)]

    if args.sample and args.sample > 0:
        title_files = title_files[: args.sample]
        source_files = source_files[: args.sample]
        print(f"\n⚠️ 抽样模式：每类只测前 {args.sample} 条")

    for label, files, fn in (
        ("title/H1 不一致", title_files, triage_title),
        ("缺 source 溯源", source_files, triage_source),
    ):
        if not files:
            continue
        cnt: Counter[str] = Counter()
        detail: dict[str, list[str]] = {}
        for rel in files:
            cat, note = fn(rel, root)
            cnt[cat] += 1
            detail.setdefault(cat, []).append(f"{rel}\n        {note}")
        tot = sum(cnt.values())
        falsey = cnt["校验器误读"] + cnt["口径不匹配"]
        print(f"\n{'='*60}\n{label}：共 {tot} 条（{'全量' if not args.sample else '抽样'}）")
        print(f"{'='*60}")
        for cat, n in cnt.most_common():
            print(f"  {n:5d}  ({n*100//tot:3d}%)  {cat}")
        rate = falsey * 100 / tot if tot else 0
        print(f"\n  误报率（误读+口径）：{rate:.1f}%")
        if rate > 10:
            print("  ⇒ 超过 10% 阈值：优先修校验器，改产物收益为负")
        elif rate >= 3:
            print("  ⇒ 3%~10%：先修校验器，再清剩余真缺陷")
        else:
            print("  ⇒ 低于 3%：修产物，校验器记为待观察")
        for cat in ("校验器误读", "口径不匹配"):
            if cat in detail:
                print(f"\n  --- {cat} 样本 ---")
                for d in detail[cat][:5]:
                    print(f"    {d}")

    print(f"\n{'='*60}")
    print("本脚本只读，未修改任何文件。")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
