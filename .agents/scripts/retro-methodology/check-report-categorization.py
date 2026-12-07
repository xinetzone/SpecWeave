#!/usr/bin/env python3
"""复盘报告归类验证：检查 reports/ 根目录下是否存在未归类的报告。

扫描 `docs/retrospective/reports/` 目录，检测两类违规：
  1. 直接放置在 reports/ 根目录下的报告子目录（应归入分类子目录）
  2. 直接放置在 reports/ 根目录下的独立 .md 文件（README.md 除外）

用法：
  python check-report-categorization.py
  python check-report-categorization.py --json   # JSON 格式输出
"""


# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

from lib.project import resolve_project_root
from lib.cli import print_pass, print_warn, print_error, print_header, print_summary, add_common_args

# ── 四组 + 组内分类（2026-12-04 第二轮 IA 重构）──────────────
# 一级只允许 milestones/governance/engineering/research；
# 分类目录必须位于指定分组内，禁止回到 reports/ 根平级。
# 维护规则：调整分组或分类时，须同步本白名单、测试与 reports/index.md。

CATEGORY_GROUPS = {
    "milestones": {
        "milestone",
        "iteration-reports",
        "project-reports",
        "task-reports",
    },
    "governance": {
        "project-governance",
        "documentation-governance",
        "spec-system",
        "roles-teams",
        "standards-tools",
    },
    "engineering": {
        "atomization",
        "bug-fix",
        "build-engineering",
        "code-optimization",
        "environment-setup",
        "feature-development",
        "incident-reports",
    },
    "research": {
        "adversarial-reviews",
        "competitive-analysis",
        "exported",
        "insight-extraction",
        "knowledge-content",
    },
}

KNOWN_GROUPS = set(CATEGORY_GROUPS)
KNOWN_CATEGORIES = {cat for cats in CATEGORY_GROUPS.values() for cat in cats}
META_FILES = {"README.md", "index.md", "log.md"}

REPORTS_DIR_NAME = "docs/retrospective/reports"
INDEX_FILE = "README.md"


def scan_reports_dir(reports_dir: Path) -> tuple[list[str], list[str]]:
    """扫描 reports/ 根目录，分离四个合法分组与违规项。

    Returns:
        (known_groups, violations): 合法分组名列表、违规项路径列表（相对路径）。
    """
    if not reports_dir.exists():
        return [], []

    known: list[str] = []
    violations: list[str] = []
    reports_root = reports_dir.resolve()

    for entry in sorted(reports_dir.iterdir()):
        rel = entry.resolve().relative_to(reports_root.parent.parent).as_posix()

        if entry.is_dir():
            if entry.name not in KNOWN_GROUPS:
                if not entry.name.startswith("."):
                    violations.append(rel)
                continue
            known.append(entry.name)
            allowed = CATEGORY_GROUPS[entry.name]
            for child in sorted(entry.iterdir()):
                if child.is_dir() and not child.name.startswith(".") and child.name not in allowed:
                    violations.append(
                        child.resolve().relative_to(reports_root.parent.parent).as_posix()
                    )
        elif entry.is_file() and entry.suffix == ".md":
            if entry.name not in META_FILES and not entry.name.startswith("."):
                violations.append(rel)

    return known, violations


def main() -> None:
    parser = argparse.ArgumentParser(
        description="复盘报告归类验证：检查 reports/ 根目录下是否存在未归类的报告"
    )
    add_common_args(parser)
    args = parser.parse_args()

    root_dir = resolve_project_root(__file__)
    reports_dir = root_dir / REPORTS_DIR_NAME

    known, violations = scan_reports_dir(reports_dir)

    # ── JSON 输出 ──────────────────────────────────────────
    if args.json:
        result = {
            "reports_dir": str(reports_dir),
            "known_categories": known,
            "known_groups": sorted(KNOWN_GROUPS),
            "missing_categories": sorted(KNOWN_CATEGORIES - {
                p.name for group in KNOWN_GROUPS if (reports_dir / group).exists()
                for p in (reports_dir / group).iterdir() if p.is_dir()
            }),
            "violations": violations,
            "violation_count": len(violations),
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    # ── 终端输出 ────────────────────────────────────────────
    print_header("复盘报告归类验证")
    print(f"  扫描目录: {reports_dir}")
    print(f"  已注册分类 ({len(KNOWN_CATEGORIES)} 个): {', '.join(sorted(KNOWN_CATEGORIES))}")
    print()

    # 检查缺失的分组
    missing = KNOWN_GROUPS - set(known)
    if missing:
        for group in sorted(missing):
            print_warn(f"分组目录不存在: {group}/")

    # 检查分组内缺失分类
    for group, categories in CATEGORY_GROUPS.items():
        group_dir = reports_dir / group
        if not group_dir.exists():
            continue
        for cat in sorted(categories - {p.name for p in group_dir.iterdir() if p.is_dir()}):
            print_warn(f"分类目录不存在: {group}/{cat}/")

    # 检查已注册但为空的分类目录
    for group in known:
        group_dir = reports_dir / group
        for cat in CATEGORY_GROUPS[group]:
            cat_dir = group_dir / cat
            if cat_dir.exists():
                sub_items = [e for e in cat_dir.iterdir() if not e.name.startswith(".")]
                if not sub_items:
                    print_warn(f"分类目录为空: {group}/{cat}/")

    # 违规项
    if violations:
        print()
        for v in violations:
            print_error(f"未归类报告: {v}")
    else:
        print()
        print_pass("所有报告均已正确归入分类子目录")

    # 摘要
    print()
    print_summary(
        pass_count=0 if violations else 1,
        warn_count=len(missing) if missing else 0,
        error_count=len(violations),
    )

    if violations:
        print()
        print("修复指引：")
        print("  1. 对照 docs/retrospective/reports/README.md「一、分类标准」确定归属分类")
        print("  2. 将报告目录移入对应分类子目录")
        print("  3. 在 README.md 中更新索引（第二节 + 四.1 + 四.2）")
        print("  4. 重新运行本脚本验证")

    sys.exit(1 if violations else 0)


if __name__ == "__main__":
    main()

