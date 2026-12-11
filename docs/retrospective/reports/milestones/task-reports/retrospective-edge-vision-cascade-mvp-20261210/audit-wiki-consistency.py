"""wiki 一致性巡检：toctree 覆盖、事实编号唯一连续、章间链接、章必备结构、
索引声明区间、跨目录计数副本。

用法：
    python audit-wiki-consistency.py [--wiki <wiki 目录>]
                                     [--app-agents <apps/AGENTS.md>]
                                     [--app-readme <参考实现 README.md>]
                                     [--pytest]

默认巡检本报告对应的调研包：
    docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki

退出码：0 全部通过；1 存在不一致（逐项打印明细）。

背景：本脚本来自 2026-12-10 的交叉一致性审查（见同目录 verification-consistency.md），
初版 4 类检查。2026-12-11 补 2 类：第 5 类「索引声明区间 vs 实际最大号/条数」与
第 6 类「跨目录计数副本」。这两类恰是初版 4 类之外仍会漂移的面——修完 6 项之后，
索引写 87 条（实 96）、路由表写 147 项（实 153）、README 写 11 个测试文件（实 17）
三处同时处于不一致状态。

设计取舍：第 6 类默认只做「副本互校 + 静态 glob 计数」，不跑 pytest（秒级门禁不应变分钟级）；
需要与实际收集数比对时显式加 --pytest。
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_WIKI = "docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki"
DEFAULT_APP_AGENTS = "apps/AGENTS.md"
DEFAULT_APP_README = "apps/samples/qc-cascade-pytorch/README.md"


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

    # 5) 索引声明的事实区间/条数 vs 实际最大号/条数
    #    编号唯一连续性保证「不重不漏」，但不保证「索引那句话还准」——
    #    事实增长后上界与条数会一起过期，而这句话语法始终正确。
    if facts:
        actual_max = max(int(k[2:]) for k in facts)
        actual_n = len(facts)
        m = re.search(r"F-(\d{3})\s*[～~]\s*F-(\d{3})", text)
        if not m:
            problems.append("[索引区间] 未找到形如 F-001～F-0NN 的事实区间声明")
        else:
            lo, hi = int(m.group(1)), int(m.group(2))
            if lo != 1:
                problems.append(f"[索引区间] 区间下界为 F-{lo:03d}，全包应自 F-001 起")
            if hi != actual_max:
                problems.append(
                    f"[索引区间] 声明上界 F-{hi:03d}，实际最大号 F-{actual_max:03d}")
        m = re.search(r"当前\s*(\d+)\s*条", text)
        if not m:
            problems.append("[索引区间] 未找到「当前 N 条」条数声明")
        elif int(m.group(1)) != actual_n:
            problems.append(
                f"[索引区间] 声明 {m.group(1)} 条，实际 {actual_n} 条")

    return problems


def audit_copies(repo_root: Path, app_agents: Path, app_readme: Path,
                 run_pytest: bool) -> list[str]:
    """6) 跨目录计数副本：副本之间互校 + 与静态事实（glob / pytest 收集数）比对。

    这里刻意不碰 wiki：目标是「知识包之外的声明面」，正是初版 4 类检查的盲区。
    """
    problems: list[str] = []
    if not app_readme.exists() and not app_agents.exists():
        return problems  # 可复用：其它 wiki 没有对应参考实现时静默跳过

    readme_total = None
    if app_readme.exists():
        body = app_readme.read_text(encoding="utf-8")
        m = re.search(r"共 \*\*(\d+) 项\*\*", body)
        if m:
            readme_total = int(m.group(1))
        else:
            problems.append(f"[计数副本] {app_readme.name} 未找到「共 **N 项**」测试数声明")

        m = re.search(r"tests/\s+#\s*(\d+) 个测试文件", body)
        tests_dir = app_readme.parent / "tests"
        if m and tests_dir.exists():
            declared = int(m.group(1))
            actual = len(list(tests_dir.glob("test_*.py")))
            if declared != actual:
                problems.append(
                    f"[计数副本] {app_readme.name} 声明 {declared} 个测试文件，实际 {actual} 个")

    if app_agents.exists():
        body = app_agents.read_text(encoding="utf-8")
        m = re.search(r"qc-cascade-pytorch.*?pytest\s*(\d+)\s*项", body, re.S)
        if not m:
            problems.append(f"[计数副本] {app_agents.name} 路由表未找到 qc-cascade 的 pytest 计数")
        else:
            agents_total = int(m.group(1))
            if readme_total is not None and agents_total != readme_total:
                problems.append(
                    f"[计数副本] 副本不一致：{app_agents.name} 写 {agents_total} 项，"
                    f"{app_readme.name} 写 {readme_total} 项")
            if run_pytest and app_readme.parent.exists():
                collected = _collect_tests(repo_root, app_readme.parent)
                if collected is not None and agents_total != collected:
                    problems.append(
                        f"[计数副本] 声明 {agents_total} 项，pytest 实际收集 {collected} 项")

    return problems


def _collect_tests(repo_root: Path, app_dir: Path) -> int | None:
    """跑 pytest --collect-only 取实际用例数；环境缺依赖时返回 None（不判失败）。"""
    venv = app_dir / ".venv" / "Scripts" / "python.exe"
    exe = str(venv) if venv.exists() else sys.executable
    try:
        out = subprocess.run([exe, "-m", "pytest", "--collect-only", "-q"],
                             cwd=app_dir, capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired):
        return None
    total = 0
    for line in out.stdout.splitlines():
        m = re.search(r":\s*(\d+)\s*$", line)
        if m:
            total += int(m.group(1))
    return total or None


def main() -> int:
    ap = argparse.ArgumentParser(description="wiki 一致性巡检（6 类检查）")
    ap.add_argument("--wiki", default=DEFAULT_WIKI, help="wiki 根目录（含 index.md 与 concepts/）")
    ap.add_argument("--app-agents", default=DEFAULT_APP_AGENTS,
                    help="参考实现所在区域的 AGENTS 路由表（用于跨目录计数副本互校）")
    ap.add_argument("--app-readme", default=DEFAULT_APP_README,
                    help="参考实现 README（用于测试数与测试文件数副本互校）")
    ap.add_argument("--pytest", action="store_true",
                    help="额外跑 pytest --collect-only 与实际收集数比对（较慢，默认关闭）")
    args = ap.parse_args()

    repo_root = Path(__file__).resolve().parents[6]

    def resolve(p: str) -> Path:
        path = Path(p)
        return path if path.is_absolute() else repo_root / path

    wiki = resolve(args.wiki)
    problems = audit(wiki)
    problems += audit_copies(repo_root, resolve(args.app_agents), resolve(args.app_readme),
                             args.pytest)
    if not problems:
        print(f"一致性巡检通过：{wiki.name}（6 类检查）")
        return 0
    print(f"发现 {len(problems)} 处不一致：")
    for p in problems:
        print(" -", p)
    return 1


if __name__ == "__main__":
    sys.exit(main())
