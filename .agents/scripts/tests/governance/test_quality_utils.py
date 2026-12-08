# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import subprocess
import sys

import pytest
from dataclasses import dataclass
from pathlib import Path

from lib.quality_report import ResultGroupMixin, issue_list, score_to_ansi, print_result_lines
from lib.quality_rules import count_file_urls


@dataclass
class DummyResult:
    name: str
    passed: bool
    severity: str
    message: str


@dataclass
class DummyReport(ResultGroupMixin):
    results: list[DummyResult]


def test_count_file_urls() -> None:
    content = "[a](file:///C:/x/y.md) <file:///D:/a/b.md>"
    assert count_file_urls(content) == 2


def test_result_group_mixin_classifies() -> None:
    report = DummyReport(
        results=[
            DummyResult(name="a", passed=False, severity="error", message="e"),
            DummyResult(name="b", passed=False, severity="warn", message="w"),
            DummyResult(name="c", passed=True, severity="warn", message="p"),
        ]
    )
    assert [r.name for r in report.errors] == ["a"]
    assert [r.name for r in report.warnings] == ["b"]
    assert [r.name for r in report.passes] == ["c"]


def test_issue_list() -> None:
    items = [DummyResult(name="x", passed=False, severity="error", message="m")]
    assert issue_list(items) == [{"name": "x", "message": "m"}]


def test_score_to_ansi() -> None:
    assert score_to_ansi(80) == "\033[92m"
    assert score_to_ansi(60) == "\033[93m"
    assert score_to_ansi(59) == "\033[91m"


def test_print_result_lines_surfaces_ungrouped_result() -> None:
    """passed=False 且 severity=info 的结果历史上被静默丢弃，必须显式暴露。"""
    out = {"pass": [], "warn": [], "error": []}
    results = [
        DummyResult(name="ok_info", passed=True, severity="info", message="p"),
        DummyResult(name="orphan_info", passed=False, severity="info", message="m"),
        DummyResult(name="weird", passed=False, severity="fatal", message="x"),
    ]
    print_result_lines(
        results,
        verbose=False,
        print_pass=out["pass"].append,
        print_warn=out["warn"].append,
        print_error=out["error"].append,
    )
    assert out["pass"] == []
    assert out["error"] == []
    assert len(out["warn"]) == 2
    assert "orphan_info" in out["warn"][0] and "'info'" in out["warn"][0]
    assert "UNGROUPED" in out["warn"][0]
    assert "weird" in out["warn"][1] and "'fatal'" in out["warn"][1]


def test_print_result_lines_normal_severities_unchanged() -> None:
    """兜底分支不得影响 error/warn/pass 的既有渲染。"""
    out = {"pass": [], "warn": [], "error": []}
    results = [
        DummyResult(name="e", passed=False, severity="error", message="E"),
        DummyResult(name="w", passed=False, severity="warn", message="W"),
        DummyResult(name="p", passed=True, severity="warn", message="P"),
    ]
    print_result_lines(
        results,
        verbose=True,
        print_pass=out["pass"].append,
        print_warn=out["warn"].append,
        print_error=out["error"].append,
    )
    assert len(out["error"]) == 1 and "[FAIL]" in out["error"][0]
    assert len(out["warn"]) == 1 and "[WARN]" in out["warn"][0]
    assert len(out["pass"]) == 1 and "[PASS]" in out["pass"][0]
    assert all("UNGROUPED" not in line for line in out["pass"] + out["warn"] + out["error"])


def test_lib_init_can_run_as_script() -> None:
    lib_init = Path(__file__).resolve().parents[2] / "lib" / "__init__.py"
    result = subprocess.run(
        [sys.executable, str(lib_init)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode == 0
    stdout = result.stdout or ""
    assert "# .agents/scripts/lib/ API" in stdout
    assert "lib.project" in stdout



class TestPlaceholderPathExclusion:
    """演示 file:/// 语法用的占位路径不得判违规。

    负向自证：TRAE-code-review/SKILL.md 的 review 表格示例写着
    `[file:line](file:///path/to/file#L123-L145)`，并在正文明确说明
    "the cell above shows the literal syntax to emit"——这是格式演示，
    不是真实绝对路径。
    """

    @pytest.mark.parametrize("content", [
        "`[file:line](file:///path/to/file#L123-L145)`",
        "`[x](file:///<your-path>/a.md)`",
        "`[x](file:///{project}/src/a.py)`",
        "`[x](file:///xxx/a.md)`",
        "`[x](file:///your-project/a.md)`",
        "`[x](file:///example/a.md)`",
    ])
    def test_placeholder_not_counted(self, content):
        assert count_file_urls(content) == 0

    @pytest.mark.parametrize("content", [
        "[a](file:///C:/x/y.md)",
        "<file:///D:/a/b.md>",
        "[a](file:///Users/me/proj/src/main.py)",
        "[a](file:///home/user/x.py)",
        "[a](file:///d:/spaces/SpecWeave/x.md)",
    ])
    def test_real_path_still_counted(self, content):
        """放宽不得过头：真实绝对路径仍须检出。"""
        assert count_file_urls(content) == 1

    def test_autolink_angle_brackets_not_treated_as_placeholder(self):
        """`<file:///...>` 整体是 autolink 语法，尖括号是定界符而非占位符。"""
        assert count_file_urls("<file:///D:/a/b.md>") == 1
