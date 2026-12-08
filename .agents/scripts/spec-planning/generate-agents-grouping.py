#!/usr/bin/env python3
"""生成 `.agents` 二级能力分组清单。

只枚举 `skills/` 的一级子目录与 `scripts/` 的一级条目，不移动文件，
不推断能力语义；名称规则无法可靠归类的条目进入 `other`。
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

SKILL_FAMILY_ORDER = [
    "cmd",
    "governance",
    "doc",
    "design",
    "vendor",
    "local",
    "other",
]

SKILL_FAMILY_LABELS = {
    "cmd": "`*-cmd` 命令门面",
    "governance": "治理 / 自检",
    "doc": "文档 / 内容体裁",
    "design": "`*-design` 设计库",
    "vendor": "第三方平台 / 框架",
    "local": "`local-*` 本机能力",
    "other": "其他 / 待人工归类",
}

SCRIPT_FAMILY_ORDER = [
    "check",
    "fix",
    "generate",
    "build",
    "spec",
    "verify",
    "test",
    "migrate",
    "scan",
    "git",
    "setup",
    "ops",
    "directory",
    "runtime",
    "other",
]

SCRIPT_FAMILY_LABELS = {
    "check": "检查 / 验证",
    "fix": "修复 / 迁移",
    "generate": "生成 / 索引",
    "build": "构建",
    "spec": "Spec 工具",
    "verify": "验证 / 冒烟",
    "test": "测试入口",
    "migrate": "迁移",
    "scan": "扫描 / 取证",
    "git": "Git / 提交",
    "setup": "安装 / 环境初始化",
    "ops": "运维 / 环境",
    "directory": "功能子目录",
    "runtime": "运行时产物（排除）",
    "other": "其他 / 待人工归类",
}

SCRIPT_DIRECTORY_FAMILIES = {
    "archive": "directory",
    "config": "directory",
    "forum_bot": "directory",
    "gil-bench": "directory",
    "git-baidu-sync": "directory",
    "hooks": "directory",
    "include": "directory",
    "lib": "directory",
    "mdi": "directory",
    "shell": "directory",
    "sg_dashboard": "directory",
    "templates": "directory",
    "tests": "directory",
    "trae_edge_case_handler": "directory",
}

RUNTIME_NAMES = {
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
    ".benchmarks",
    ".coverage",
    ".temp",
}

GOVERNANCE_RE = re.compile(
    r"(check|stale|scoped|shared|user-level|skill-|atomiz|declared|"
    r"version-floor|readonly|windows-|bundled|native|registered|ci-|retro|"
    r"cross-period|knowledge-|artifact-|chat-session|generation-|"
    r"task-execution|zero-intrusion|workspace-)"
)
VENDOR_RE = re.compile(
    r"(ali|douyin|byted|wechat|weixin|zhihu|tmeet|trae|vercel|workrally|"
    r"home-assistant|redis|electron|shadcn|gsap)"
)
DOC_RE = re.compile(
    r"(docx|pptx|xlsx|pdf|doc-|report|xmind|okf|wiki|blog|course|podcast|slides)"
)


def classify_skill(name: str) -> str:
    """按 GROUPING.md §4 的固定先命中顺序归类技能目录。"""
    if name.endswith("-cmd"):
        return "cmd"
    if name.endswith("-design"):
        return "design"
    if name.startswith("local-"):
        return "local"
    if GOVERNANCE_RE.search(name):
        return "governance"
    if VENDOR_RE.search(name):
        return "vendor"
    if DOC_RE.search(name):
        return "doc"
    return "other"


def classify_script(name: str, is_dir: bool) -> str:
    if name in RUNTIME_NAMES:
        return "runtime"
    if is_dir:
        return SCRIPT_DIRECTORY_FAMILIES.get(name, "directory")
    if name.startswith(("check-", "check_")):
        return "check"
    if name.startswith(("fix-", "fix_")):
        return "fix"
    if name.startswith("generate-"):
        return "generate"
    if name.startswith(("build-", "build_")):
        return "build"
    if name.startswith("spec-"):
        return "spec"
    if name.startswith(("verify-", "verify_")):
        return "verify"
    if name.startswith(("test-", "test_")):
        return "test"
    if name.startswith("migrate-"):
        return "migrate"
    if name.startswith(("scan-", "scan_")):
        return "scan"
    if name.startswith("git-"):
        return "git"
    if name.startswith(("setup-", "Install-")):
        return "setup"
    if name.startswith(("compact-", "compress-", "restore-", "docker-", "podman-", "deploy-")):
        return "ops"
    return "other"


def _entry(path: Path, family: str) -> dict[str, object]:
    return {
        "name": path.name,
        "path": path,
        "is_dir": path.is_dir(),
        "family": family,
    }


def collect_inventory(agents_dir: Path) -> dict[str, list[dict[str, object]]]:
    skills_root = agents_dir / "skills"
    scripts_root = agents_dir / "scripts"
    skills = []
    if skills_root.is_dir():
        for path in skills_root.iterdir():
            if path.is_dir():
                skills.append(_entry(path, classify_skill(path.name)))
    scripts = []
    if scripts_root.is_dir():
        for path in scripts_root.iterdir():
            scripts.append(_entry(path, classify_script(path.name, path.is_dir())))
    sorter = lambda item: str(item["name"]).lower()
    return {
        "skills": sorted(skills, key=sorter),
        "scripts": sorted(scripts, key=sorter),
    }


def readme_tree_diff(agents_dir: Path) -> tuple[set[str], set[str]]:
    """比较 README 目录树中的一级目录与真实一级目录。

    只解析顶层树条目；``contract/`` 与 ``standards/`` 下的二级目录由
    GROUPING.md 的迁移映射负责，不与一级目录混算。
    """
    readme = agents_dir / "README.md"
    actual = {path.name for path in agents_dir.iterdir() if path.is_dir()}
    if not readme.is_file():
        return actual, set()
    text = readme.read_text(encoding="utf-8")
    blocks = re.findall(r"```[^\n]*\n(.*?)```", text, flags=re.DOTALL)
    tree = next((block for block in blocks if ".agents/" in block), "")
    declared = set()
    for line in tree.splitlines():
        match = re.match(r"^[├└]──\s+([^/\s]+)/", line)
        if match:
            declared.add(match.group(1))
    return actual - declared, declared - actual


def _link_for_skill(item: dict[str, object]) -> str:
    path = item["path"]
    assert isinstance(path, Path)
    skill_file = path / "SKILL.md"
    if skill_file.is_file():
        return f"[SKILL.md](skills/{path.name}/SKILL.md)"
    return "无一级 `SKILL.md`"


def _link_for_script(item: dict[str, object]) -> str:
    path = item["path"]
    assert isinstance(path, Path)
    name = path.name
    if name == ".coverage":
        return "覆盖率数据"
    if path.is_dir():
        readme = path / "README.md"
        if readme.is_file():
            return f"[README.md](scripts/{name}/README.md)"
        return "子目录"
    return f"[打开](scripts/{name})"


def _summary_rows(inventory: dict[str, list[dict[str, object]]]) -> list[str]:
    skills = inventory["skills"]
    scripts = inventory["scripts"]
    return [
        "| 技能目录 | {} | `skills/` 一级子目录 |".format(len(skills)),
        "| 技能 SKILL.md | {} | 一级技能目录内的 `SKILL.md` |".format(
            sum((item["path"] / "SKILL.md").is_file() for item in skills)
        ),
        "| 脚本根级文件 | {} | `scripts/` 一级文件，含运行时文件 |".format(
            sum(not item["is_dir"] for item in scripts)
        ),
        "| 脚本一级子目录 | {} | 不递归展开 |".format(
            sum(bool(item["is_dir"]) for item in scripts)
        ),
    ]


def build_document(agents_dir: Path) -> str:
    inventory = collect_inventory(agents_dir)
    lines = [
        "---",
        'id: "agents-grouping-inventory"',
        'title: ".agents 二级分组全量映射"',
        'source: "GROUPING.md"',
        'x-toml-ref: "../.meta/toml/.agents/GROUPING-INVENTORY.toml"',
        "---",
        "# .agents 二级分组全量映射",
        "",
        "> 本文件由 `scripts/spec-planning/generate-agents-grouping.py` 生成，禁止手工编辑。",
        "> 它只登记**一级条目**，不移动文件，也不替代 `capability-registry/` 的能力详情。",
        "> 名称规则用于稳定分桶；`other` 表示尚无可机械复用的可靠语义规则，不代表无价值。",
        "",
        "## 1. 覆盖口径",
        "",
        "| 指标 | 数量 | 说明 |",
        "|---|---:|---|",
        *_summary_rows(inventory),
        "",
        "验收不变量：每个一级技能目录与脚本一级条目恰好出现一次；`runtime` 只表示可再生成的运行时产物。",
        "",
        "## 2. 技能目录七族",
        "",
        "| 族 | 数量 |",
        "|---|---:|",
    ]
    skill_counts = Counter(str(item["family"]) for item in inventory["skills"])
    for family in SKILL_FAMILY_ORDER:
        lines.append(f"| {SKILL_FAMILY_LABELS[family]} | {skill_counts[family]} |")

    for family in SKILL_FAMILY_ORDER:
        entries = [item for item in inventory["skills"] if item["family"] == family]
        lines.extend([
            "",
            f"### {SKILL_FAMILY_LABELS[family]}（{len(entries)}）",
            "",
            "| 目录 | 入口 |",
            "|---|---|",
        ])
        for item in entries:
            name = str(item["name"])
            lines.append(f"| `{name}` | {_link_for_skill(item)} |")
        if not entries:
            lines.append("| — | 0 个条目 |")

    lines.extend([
        "",
        "## 3. 脚本一级条目",
        "",
        "| 族 | 数量 |",
        "|---|---:|",
    ])
    script_counts = Counter(str(item["family"]) for item in inventory["scripts"])
    for family in SCRIPT_FAMILY_ORDER:
        lines.append(f"| {SCRIPT_FAMILY_LABELS[family]} | {script_counts[family]} |")

    for family in SCRIPT_FAMILY_ORDER:
        entries = [item for item in inventory["scripts"] if item["family"] == family]
        lines.extend([
            "",
            f"### {SCRIPT_FAMILY_LABELS[family]}（{len(entries)}）",
            "",
            "| 条目 | 类型 | 入口 / 说明 |",
            "|---|---|---|",
        ])
        for item in entries:
            kind = "目录" if item["is_dir"] else "文件"
            lines.append(
                f"| `{item['name']}` | {kind} | {_link_for_script(item)} |"
            )
        if not entries:
            lines.append("| — | — | 0 个条目 |")

    lines.extend([
        "",
        "## 4. 复跑",
        "",
        "```powershell",
        "python .agents/scripts/spec-planning/generate-agents-grouping.py --check",
        "python .agents/scripts/spec-planning/generate-agents-grouping.py --write",
        "```",
        "",
        "`--check` 在清单与当前目录不一致时退出 1；`--write` 只更新本清单，不改动被登记条目。",
        "",
    ])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    default_agents = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agents-dir", type=Path, default=default_agents)
    parser.add_argument("--output", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="写入生成文件")
    mode.add_argument("--check", action="store_true", help="检查是否为最新（默认）")
    args = parser.parse_args(argv)

    agents_dir = args.agents_dir.resolve()
    output = args.output or agents_dir / "GROUPING-INVENTORY.md"
    document = build_document(agents_dir)
    missing_dirs, stale_dirs = readme_tree_diff(agents_dir)
    tree_problem = bool(missing_dirs or stale_dirs)
    if tree_problem:
        print(
            "README 目录树漂移: 漏列={} 失效={}".format(
                sorted(missing_dirs), sorted(stale_dirs)
            ),
            file=sys.stderr,
        )

    if args.write:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(document)
        print(f"已生成: {output}")
        return 1 if tree_problem else 0

    if not output.is_file():
        print(f"清单不存在，请先 --write: {output}", file=sys.stderr)
        return 1
    current = output.read_text(encoding="utf-8")
    if current != document:
        print(f"清单已漂移，请 --write: {output}", file=sys.stderr)
        return 1
    if tree_problem:
        return 1
    print(f"清单与 README 目录树均为最新: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
