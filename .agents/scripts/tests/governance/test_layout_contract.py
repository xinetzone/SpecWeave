"""测试套件布局契约：守护目录分组与 __file__ 路径锚点。

本文件是 2026-12-05 分组重构的预防措施，属于测试套件自身的元测试，因此放在
`governance/`：它约束的是测试目录结构，而不是某个脚本的行为。测试文件依赖
「从 __file__ 向上数层」定位 `.agents/scripts` 与仓库根；文件一旦被移动而层数未
同步，导入与脚本路径会静默失效。这里把该约定变成可执行的断言。
"""

import re
from pathlib import Path

import pytest

TESTS_DIR = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = Path(__file__).resolve().parents[2]
REPO_ROOT = Path(__file__).resolve().parents[4]

# 根级只允许这些条目，其余必须成组（新增组时同步 README.md 导航表）
ALLOWED_ROOT_FILES = {"conftest.py", "README.md"}
KNOWN_GROUPS = {
    "checks",
    "links",
    "mermaid",
    "docs",
    "frontmatter",
    "specs",
    "guardrails",
    "patterns",
    "mdi",
    "governance",
    "runtime",
    "conflict",
    "powershell",
    "demos",
    "references",
}

SCRIPTS_NAMES = {"SCRIPTS_DIR", "_SCRIPTS_DIR"}
ROOT_NAMES = {"REPO_ROOT", "_REPO_ROOT", "PROJECT_ROOT", "_PROJECT_ROOT"}

ASSIGN_RE = re.compile(
    r"^(?P<name>_?(?:SCRIPTS_DIR|REPO_ROOT|PROJECT_ROOT))\s*(?::\s*[^=\n]+)?=\s*(?P<expr>.+?)\s*$",
    re.MULTILINE,
)


def _python_files() -> list[Path]:
    return sorted(
        p for p in TESTS_DIR.rglob("*.py") if "__pycache__" not in p.parts
    )


def test_root_entries_are_grouped() -> None:
    """根级不允许再出现散落的测试文件。"""
    stray = sorted(
        p.name
        for p in TESTS_DIR.iterdir()
        if p.is_file() and p.name not in ALLOWED_ROOT_FILES and p.suffix == ".py"
    )
    assert stray == [], f"根级出现未分组的测试文件：{stray}"

    unknown = sorted(
        p.name
        for p in TESTS_DIR.iterdir()
        if p.is_dir() and p.name not in KNOWN_GROUPS and p.name != "__pycache__"
    )
    assert unknown == [], f"出现未登记的分组目录：{unknown}"


@pytest.mark.parametrize("path", _python_files(), ids=lambda p: p.relative_to(TESTS_DIR).as_posix())
def test_anchor_expressions_resolve_to_expected_roots(path: Path) -> None:
    """模块级锚点表达式必须解析到 `.agents/scripts` 与仓库根。"""
    text = path.read_text(encoding="utf-8", errors="replace")
    namespace: dict[str, object] = {"Path": Path, "_Path": Path, "__file__": str(path)}

    for match in ASSIGN_RE.finditer(text):
        name = match.group("name")
        expr = match.group("expr").rstrip("\\")
        if "__file__" not in expr and not any(
            key in expr for key in (*SCRIPTS_NAMES, *ROOT_NAMES)
        ):
            continue
        try:
            value = eval(expr, {"__builtins__": {}}, dict(namespace))  # noqa: S307 - 仓库内自有表达式
        except Exception:  # noqa: BLE001 - 表达式依赖运行期变量时跳过
            continue
        namespace[name] = value
        if not isinstance(value, Path):
            continue
        if name in SCRIPTS_NAMES:
            assert value.resolve() == SCRIPTS_DIR.resolve(), (
                f"{path.name}: {name} 解析为 {value}，应为 {SCRIPTS_DIR}"
            )
        elif name in ROOT_NAMES:
            assert value.resolve() == REPO_ROOT.resolve(), (
                f"{path.name}: {name} 解析为 {value}，应为 {REPO_ROOT}"
            )
