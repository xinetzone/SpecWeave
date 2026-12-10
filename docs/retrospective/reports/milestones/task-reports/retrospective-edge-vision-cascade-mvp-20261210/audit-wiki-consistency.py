"""wiki 一致性巡检：toctree 覆盖、事实编号唯一连续、章间链接、章必备结构。

用法：
    python audit-wiki-consistency.py [--wiki <wiki 目录>]

默认巡检本报告对应的调研包：
    docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki

退出码：0 全部通过；1 存在不一致（逐项打印明细）。

背景：本脚本来自 2026-12-10 的交叉一致性审查（见同目录 verification-consistency.md）。
四类问题都是「声明与实际脱节」，人工读稿很难发现，但机器一跑就出来。
"""

import argparse
import re
import sys
from pathlib import Path

DEFAULT_WIKI = "docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki"


def audit(wiki: Path) -> list[str]:
    problems: list[str] = []
    index = wiki / "index.md"
    if not index.exists():
        return [f"缺少 index.md：{index}"]
    text = index.read_text(encoding="utf-8")

    chapters = sorted(p.name for p in (wiki / "concepts").glob("*.md"))

    # 1) toctree 覆盖：没进 toctree 的章节在 Sphinx 构建里是孤儿页
    toc = re.findall(r"^(concepts/[0-9a-z\-]+|references/[0-9a-z\-]+)$", text, re.M)
    toc_names = [Path(x).name + ".md" for x in toc]
    for c in chapters:
        if c not in toc_names:
            problems.append(f"[toctree] 章节未收录：concepts/{c}")
    known = set(chapters) | {"source-inventory.md"}
    for t in toc_names:
        if t not in known:
            problems.append(f"[toctree] 收录了不存在的目标：{t}")

    # 2) 事实编号唯一且连续（全局登记号）
    facts: dict[str, list[str]] = {}
    for f in (wiki / "concepts").glob("*.md"):
        for m in re.finditer(r"\| (F-\d{3}) \|", f.read_text(encoding="utf-8")):
            facts.setdefault(m.group(1), []).append(f.name)
    for fid, owners in sorted(facts.items()):
        if len(owners) > 1:
            problems.append(f"[事实编号] {fid} 重号：{', '.join(owners)}")
    if facts:
        nums = sorted(int(k[2:]) for k in facts)
        for n in range(1, max(nums) + 1):
            if n not in nums:
                problems.append(f"[事实编号] F-{n:03d} 缺号")

    # 3) 章间链接目标存在（只查同目录 concepts/xx.md 形式）
    for f in list((wiki / "concepts").glob("*.md")) + [index]:
        body = f.read_text(encoding="utf-8")
        for target in re.findall(r"\]\((\d{2}-[a-z0-9\-]+\.md)", body):
            if not (wiki / "concepts" / target).exists():
                problems.append(f"[链接] {f.name} → {target} 不存在")

    # 4) 每章必备结构
    for f in sorted((wiki / "concepts").glob("*.md")):
        body = f.read_text(encoding="utf-8")
        if not re.match(r"^---\n", body):
            problems.append(f"[结构] {f.name} 缺 YAML frontmatter")
        if "本章事实" not in body:
            problems.append(f"[结构] {f.name} 缺「本章事实」小节")

    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description="wiki 一致性巡检")
    ap.add_argument("--wiki", default=DEFAULT_WIKI, help="wiki 根目录（含 index.md 与 concepts/）")
    args = ap.parse_args()

    wiki = Path(args.wiki)
    if not wiki.is_absolute():
        # 本脚本位于 docs/retrospective/reports/milestones/task-reports/<pkg>/ 下
        repo_root = Path(__file__).resolve().parents[6]
        wiki = repo_root / wiki
    problems = audit(wiki)
    if not problems:
        print(f"一致性巡检通过：{wiki.name}")
        return 0
    print(f"发现 {len(problems)} 处不一致：")
    for p in problems:
        print(" -", p)
    return 1


if __name__ == "__main__":
    sys.exit(main())
