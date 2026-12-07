#!/usr/bin/env python3
"""根目录卫生检查（Root Hygiene Checker）。

依据 AGENTS.md「根目录准入规则」检查仓库根层条目，回答一个问题：根层有没有
不该在这里的东西。本脚本只读，不修改任何文件。

检查项（每条发现含 条目 / 类型 / 说明 / 建议）：

1. ``unregistered`` 未登记的入库条目
   已入库的根目录或根文件不在下方白名单 ``REGISTERED_DIRS`` / ``REGISTERED_FILES`` 内。
   → 新条目按 AGENTS.md「根目录准入规则」找到落点后移走；确需留在根层的，
     在白名单补一行并注明登记处。
2. ``untracked`` 未忽略的未跟踪条目
   既未入库、也未被 .gitignore 覆盖的根层条目，可能被批量暂存误带入。
   → 确属仓库资产则登记后入库；否则加入 .gitignore 并注释用途。
3. ``empty-dir`` 空目录
   根层目录下没有任何文件，也不含目录联接或符号链接。

被忽略的本机产物目录（IDE 缓存、虚拟环境等）不计入前两类——它们因机器
而异，由 .gitignore 逐条注释用途；只有「空目录」一项会把它们列出来。

用法：
    python .agents/scripts/git-repo/check-root-hygiene.py                # 严格模式：有发现即退出码 1
    python .agents/scripts/git-repo/check-root-hygiene.py --warn-only    # 只告警不阻断（CI 渐进模式）
    python .agents/scripts/git-repo/check-root-hygiene.py --json         # 机器可读输出
    python .agents/scripts/git-repo/check-root-hygiene.py --path <目录>  # 指定仓库根（默认取本脚本所在仓库）

退出码：0 = 无发现，或处于 --warn-only；1 = 严格模式下有发现；
2 = 参数错误、找不到仓库根，或目标不是 git 仓库。

日志：默认静默，业务结果只写 stdout；-v / -vv / -vvv 把诊断日志写到 stderr
（见 development-standards.md「脚本开发规范」第 10 条）。
"""


# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import argparse
import json
import logging
import os
import re
import stat
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from lib.cli import (
    add_common_args,
    print_error,
    print_header,
    print_pass,
    print_summary,
    print_warn,
    setup_safe_output,
)
from lib.project import resolve_project_root

LOGGER_NAME = "check_root_hygiene"

# 根层入库目录白名单：条目名 -> 登记处（必须写明在哪里登记或为何保留）。
# 新增根层条目时同步此表；判定依据见 AGENTS.md「根目录准入规则」。
REGISTERED_DIRS: dict[str, str] = {
    ".agents": "AGENTS.md「四大顶层区域」",
    ".gitcode": "GitCode 工作流（.gitcode/workflows/）",
    ".githooks": "本地 git 钩子（.githooks/WINDOWS-SETUP.md）",
    ".github": "GitHub Actions 工作流（.github/workflows/）",
    ".meta": "外部 TOML 元数据（.meta/README.md）",
    ".trae": "Spec 规划区（AGENTS.md「内容敏感度预检」）",
    ".vscode": "编辑器工作区配置（extensions.json / settings.json，有意入库）",
    "apps": "AGENTS.md「四大顶层区域」",
    "docs": "AGENTS.md「文档边界」（唯一文档中心）",
    "projects": "AGENTS.md「四大顶层区域」",
    "promotion": "推广运营内容资产（promotion/README.md）",
    "scripts": "已登记独立工具命名空间：visual-verify 与 docs（文档站构建/门禁）；智能体治理脚本落 .agents/scripts/",
    "specweave-bridges": "宿主入口桥命名空间（AGENTS.md「核心规范入口」的宿主入口桥行）",
    "templates": "存量：可复制的根工作区模板（templates/README.md）；规范模板在 .agents/standards/templates/",
    "vendor": "AGENTS.md「四大顶层区域」",
    "work": "工作目录（部分入库，部分由 .gitignore 逐条忽略）",
}

# 根层入库文件白名单：文件名 -> 用途。
REGISTERED_FILES: dict[str, str] = {
    ".editorconfig": "编辑器基础配置",
    ".gitattributes": "换行与差异属性",
    ".gitignore": "忽略规则（逐条注释用途）",
    ".gitmessage": "提交信息模板",
    ".gitmodules": "子模块声明",
    ".pre-commit-config.yaml": "pre-commit 框架配置",
    ".readthedocs.yml": "Read the Docs 构建配置",
    ".vercelignore": "Vercel 部署忽略规则",
    "AGENTS.md": "智能体全局契约入口",
    "BUSFACTOR.md": "巴士因子说明",
    "CHANGELOG.md": "变更日志",
    "CLAUDE.md": "Claude Code 入口门面",
    "CONTRIBUTING.md": "贡献指南",
    "LICENSE": "开源许可证",
    "MAINTAINERS.md": "维护者名单",
    "README.md": "项目说明（面向人类读者）",
    "build.sh": "存量：vta-dev 镜像构建脚本（见 CLAUDE.md「build.sh」）",
    "check_mermaid.py": "存量：兼容包装，转发到 .agents/scripts/git-repo/repo-check.py mermaid",
    "pytest.ini": "pytest 配置（testpaths 指向 .agents/scripts/tests）",
    "vercel.json": "Vercel 部署配置",
}

# AGENTS.md 中登记根层目录的两张表
AGENTS_TABLE_SECTIONS = ("## 四大顶层区域", "## 本地非版本控制工作区")
_AGENTS_ROW_RE = re.compile(r"^\|\s*`?([A-Za-z0-9_.-]+?)/`?\s*\|")

KIND_LABELS = {
    "unregistered": "未登记",
    "untracked": "未忽略",
    "empty-dir": "空目录",
}


@dataclass(frozen=True)
class Finding:
    """一条根目录卫生发现。"""

    kind: str
    name: str
    detail: str
    suggestion: str


def _setup_logging(verbosity: int) -> None:
    """配置日志：默认静默，业务结果只经 print 写 stdout；诊断日志按 -v 分级写 stderr。"""
    log = logging.getLogger(LOGGER_NAME)
    log.handlers.clear()
    if verbosity == 0:
        log.addHandler(logging.NullHandler())
        log.setLevel(logging.CRITICAL + 1)
        log.propagate = False
        return
    level = {1: logging.INFO, 2: logging.DEBUG}.get(verbosity, 5)
    handler = logging.StreamHandler(sys.stderr)
    handler.setFormatter(
        logging.Formatter("[%(levelname)s] %(name)s: %(message)s", datefmt="%H:%M:%S")
    )
    log.addHandler(handler)
    log.setLevel(level)
    log.propagate = False


def _git(root: Path, *args: str) -> str:
    """在 root 下执行 git 并返回 stdout；失败时抛出 RuntimeError。"""
    proc = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
    )
    if proc.returncode != 0:
        message = proc.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(message or f"git {' '.join(args)} 失败（退出码 {proc.returncode}）")
    return proc.stdout.decode("utf-8", errors="replace")


def tracked_top_level(root: Path) -> dict[str, bool]:
    """已入库条目的根层名字 -> 是否目录。"""
    result: dict[str, bool] = {}
    for entry in _git(root, "ls-files", "-z").split("\0"):
        if not entry:
            continue
        name, sep, _rest = entry.partition("/")
        if name not in result or sep:
            result[name] = bool(sep)
    return result


def untracked_top_level(root: Path) -> set[str]:
    """未入库且未被忽略的根层条目名（未跟踪目录按整目录折叠）。"""
    names: set[str] = set()
    output = _git(root, "ls-files", "--others", "--exclude-standard", "--directory", "-z")
    for entry in output.split("\0"):
        if entry:
            names.add(entry.split("/", 1)[0])
    return names


def list_root_entries(root: Path) -> list[Path]:
    """根层条目（跳过 .git），按名字排序。"""
    return sorted(
        (path for path in root.iterdir() if path.name != ".git"),
        key=lambda path: path.name,
    )


def _is_reparse_point(path: Path) -> bool:
    """是否为符号链接或 Windows 目录联接（junction）；无法判定时按「是」处理。"""
    try:
        st = os.lstat(path)
    except OSError:
        return True
    reparse_flag = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
    return stat.S_ISLNK(st.st_mode) or bool(
        getattr(st, "st_file_attributes", 0) & reparse_flag
    )


def is_empty_dir(path: Path) -> bool:
    """目录下没有任何文件、目录联接或符号链接才算空；不跟随链接。"""
    stack = [path]
    while stack:
        current = stack.pop()
        try:
            children = list(os.scandir(current))
        except OSError:
            return False
        for child in children:
            child_path = Path(child.path)
            if _is_reparse_point(child_path):
                return False
            try:
                if child.is_dir(follow_symlinks=False):
                    stack.append(child_path)
                else:
                    return False
            except OSError:
                return False
    return True


def parse_agents_tables(text: str) -> set[str]:
    """提取 AGENTS.md 两张根目录表中登记的目录名（去掉尾部斜杠）。"""
    names: set[str] = set()
    in_section = False
    for line in text.splitlines():
        if line.startswith("## "):
            in_section = line.strip() in AGENTS_TABLE_SECTIONS
            continue
        if in_section:
            match = _AGENTS_ROW_RE.match(line)
            if match:
                names.add(match.group(1))
    return names


def analyze(
    root: Path,
    tracked: dict[str, bool],
    untracked: set[str],
    agents_registered: set[str],
    registered_dirs: dict[str, str] = REGISTERED_DIRS,
    registered_files: dict[str, str] = REGISTERED_FILES,
) -> list[Finding]:
    """把根层事实归类为发现项；不修改任何文件。"""
    findings: list[Finding] = []
    for name, is_dir in sorted(tracked.items()):
        registered = registered_dirs if is_dir else registered_files
        if name in registered:
            continue
        where = "根目录" if is_dir else "根文件"
        if is_dir and name in agents_registered:
            detail = f"已入库的{where}不在白名单内（AGENTS.md 已登记，白名单应补上）"
        else:
            detail = f"已入库的{where}不在白名单内"
        findings.append(
            Finding(
                kind="unregistered",
                name=name,
                detail=detail,
                suggestion="按 AGENTS.md「根目录准入规则」确定落点；确需留在根层的，"
                "在本脚本白名单补一行并注明登记处",
            )
        )
    for name in sorted(untracked - set(tracked)):
        findings.append(
            Finding(
                kind="untracked",
                name=name,
                detail="未入库且未被 .gitignore 覆盖，可能被批量暂存误带入",
                suggestion="确属仓库资产则登记后入库；否则加入 .gitignore 并注释用途",
            )
        )
    for path in list_root_entries(root):
        if path.is_dir() and not _is_reparse_point(path) and is_empty_dir(path):
            findings.append(
                Finding(
                    kind="empty-dir",
                    name=path.name,
                    detail="根层空目录（不含任何文件）",
                    suggestion="删除；确有用途的由其所属工具按需重建",
                )
            )
    return findings


def render(findings: list[Finding], as_json: bool, root: Path) -> None:
    """把发现写到 stdout；--json 时输出机器可读结构。"""
    if as_json:
        payload = {
            "root": str(root),
            "findings": [asdict(finding) for finding in findings],
            "counts": {
                kind: sum(1 for finding in findings if finding.kind == kind)
                for kind in KIND_LABELS
            },
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    if not findings:
        print_pass("根目录卫生检查通过：入库条目均已登记，没有未忽略的未跟踪条目，没有空目录")
        return
    for finding in findings:
        line = f"[{KIND_LABELS[finding.kind]}] {finding.name}: {finding.detail}"
        if finding.kind == "empty-dir":
            print_warn(line)
        else:
            print_error(line)
        print(f"     -> 建议: {finding.suggestion}")


def main(argv: list[str] | None = None) -> int:
    setup_safe_output()
    parser = argparse.ArgumentParser(description="根目录卫生检查：未登记的入库条目 / 未忽略的未跟踪条目 / 空目录")
    add_common_args(parser)
    parser.add_argument("--warn-only", action="store_true", help="只告警不阻断：有发现也返回退出码 0")
    parser.add_argument(
        "-v", "--verbose", action="count", default=0,
        help="诊断日志级别：-v INFO，-vv DEBUG，-vvv TRACE（写 stderr）",
    )
    args = parser.parse_args(argv)
    _setup_logging(args.verbose)
    logger = logging.getLogger(LOGGER_NAME)

    try:
        root = resolve_project_root(args.path if args.path is not None else __file__)
    except FileNotFoundError as exc:
        print_error(str(exc))
        return 2
    logger.info("仓库根: %s", root)

    try:
        tracked = tracked_top_level(root)
        untracked = untracked_top_level(root)
    except RuntimeError as exc:
        print_error(f"无法读取 git 索引（目标不是 git 仓库？）: {exc}")
        return 2
    logger.debug("已入库根层条目 %d 个，未忽略的未跟踪条目 %d 个", len(tracked), len(untracked))

    agents_md = root / "AGENTS.md"
    agents_registered: set[str] = set()
    if agents_md.is_file():
        agents_registered = parse_agents_tables(agents_md.read_text(encoding="utf-8"))

    findings = analyze(root, tracked, untracked, agents_registered)
    logger.debug("发现 %d 项", len(findings))

    if not args.json:
        print_header("根目录卫生检查")
    render(findings, args.json, root)
    if findings and not args.json:
        print_summary(
            pass_count=0,
            warn_count=sum(1 for finding in findings if finding.kind == "empty-dir"),
            error_count=sum(1 for finding in findings if finding.kind != "empty-dir"),
        )
        if args.warn_only:
            print("（warn-only：以上发现不阻断，处理后再考虑升级为硬门禁）")
    return 0 if (not findings or args.warn_only) else 1


if __name__ == "__main__":
    sys.exit(main())
