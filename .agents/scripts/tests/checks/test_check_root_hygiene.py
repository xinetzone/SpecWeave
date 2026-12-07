"""check-root-hygiene.py 单元测试（根目录卫生检查）。

覆盖：白名单完整性、AGENTS.md 表解析、三类发现的归类、空目录判定（含符号链接
与不可读路径）、git 索引读取（临时 git 仓库）、CLI 退出码与输出格式。

git 相关用例在 pytest 的 tmp_path 内 ``git init`` 一个只暂存、不提交的仓库，
只读索引（``git ls-files``），不依赖外部状态。
"""

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[2]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))


def _load_script():
    """脚本文件名含连字符，不能直接 import，按路径加载。"""
    spec = importlib.util.spec_from_file_location(
        "check_root_hygiene", SCRIPTS_DIR / "git-repo" / "check-root-hygiene.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules["check_root_hygiene"] = module
    spec.loader.exec_module(module)
    return module


crh = _load_script()


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def _make_repo(tmp_path: Path) -> Path:
    """建一个只含契约入口与说明文件的最小仓库，并暂存（不提交）。"""
    _git(tmp_path, "init", "-q")
    (tmp_path / "AGENTS.md").write_text("# 契约\n", encoding="utf-8")
    (tmp_path / "README.md").write_text("# demo\n", encoding="utf-8")
    _git(tmp_path, "add", "AGENTS.md", "README.md")
    return tmp_path


def _kinds(findings):
    return [(finding.kind, finding.name) for finding in findings]


class TestRegistry:
    def test_registry_is_sorted_with_notes(self):
        for registry in (crh.REGISTERED_DIRS, crh.REGISTERED_FILES):
            assert list(registry) == sorted(registry)
            assert all(note.strip() for note in registry.values())
        assert not set(crh.REGISTERED_DIRS) & set(crh.REGISTERED_FILES)

    def test_agents_table_names_are_directory_entries(self):
        agents = (SCRIPTS_DIR.parents[1] / "AGENTS.md").read_text(encoding="utf-8")
        names = crh.parse_agents_tables(agents)
        assert {".agents", "apps", "projects", "vendor", ".temp", ".chaos"} <= names
        assert names & set(crh.REGISTERED_FILES) == set()


class TestParseAgentsTables:
    def test_extracts_only_the_two_tables(self):
        text = "\n".join([
            "## 四大顶层区域", "", "| 目录 | 用途 |", "|---|---|",
            "| `.agents/` | 规范容器 |", "| apps/ | 应用 |",
            "## 别的章节", "", "| `not-a-root/` | 不应被提取 |",
            "## 本地非版本控制工作区", "", "| 目录 | 定位 |", "|---|---|",
            "| `.temp/` | 中间产物 |", "| `external/` | 外部参考 |",
        ])
        assert crh.parse_agents_tables(text) == {".agents", "apps", ".temp", "external"}

    def test_empty_text(self):
        assert crh.parse_agents_tables("") == set()


class TestAnalyze:
    def test_unregistered_dir_and_file(self, tmp_path):
        findings = crh.analyze(tmp_path, {"zone": True, "NOTES.md": False}, set(), set())
        assert _kinds(findings) == [("unregistered", "NOTES.md"), ("unregistered", "zone")]

    def test_registered_entries_pass(self, tmp_path):
        assert crh.analyze(tmp_path, {"docs": True, "AGENTS.md": False}, set(), set()) == []

    def test_unregistered_dir_listed_in_agents_md_is_annotated(self, tmp_path):
        findings = crh.analyze(tmp_path, {"zone": True}, set(), {"zone"})
        assert findings[0].detail.endswith("白名单应补上）")

    def test_untracked_ignores_tracked_names(self, tmp_path):
        findings = crh.analyze(tmp_path, {"docs": True}, {"docs", "scratch"}, set())
        assert _kinds(findings) == [("untracked", "scratch")]

    def test_empty_root_dirs_are_reported(self, tmp_path):
        (tmp_path / "hollow" / "nested").mkdir(parents=True)
        (tmp_path / "full").mkdir()
        (tmp_path / "full" / "a.txt").write_text("x", encoding="utf-8")
        assert _kinds(crh.analyze(tmp_path, {}, set(), set())) == [("empty-dir", "hollow")]

    def test_custom_registry_is_honoured(self, tmp_path):
        assert crh.analyze(tmp_path, {"x": True}, set(), set(), registered_dirs={"x": "测试"}) == []


class TestIsEmptyDir:
    def test_empty_and_nested_empty(self, tmp_path):
        assert crh.is_empty_dir(tmp_path)
        (tmp_path / "a" / "b").mkdir(parents=True)
        assert crh.is_empty_dir(tmp_path)

    def test_file_makes_it_non_empty(self, tmp_path):
        (tmp_path / "d").mkdir()
        (tmp_path / "d" / "f").write_text("", encoding="utf-8")
        assert not crh.is_empty_dir(tmp_path)

    def test_directory_link_counts_as_content(self, tmp_path):
        """符号链接（或 Windows 目录联接）算作内容：不跟随、也不判为空。"""
        target = tmp_path / "target"
        target.mkdir()
        links = tmp_path / "links"
        links.mkdir()
        link = links / "link"
        try:
            if os.name == "nt":
                import _winapi

                _winapi.CreateJunction(str(target), str(link))
            else:
                os.symlink(target, link, target_is_directory=True)
        except (OSError, NotImplementedError, ImportError) as exc:
            pytest.skip(f"当前环境无法创建目录链接: {exc}")
        assert not crh.is_empty_dir(links)
        assert crh._is_reparse_point(link)

    def test_unreadable_entry_is_not_empty(self, tmp_path, monkeypatch):
        def boom(_path):
            raise OSError("denied")

        monkeypatch.setattr(crh.os, "scandir", boom)
        assert not crh.is_empty_dir(tmp_path)

    def test_missing_path_counts_as_reparse_point(self, tmp_path):
        assert crh._is_reparse_point(tmp_path / "does-not-exist")


class TestGitReaders:
    def test_tracked_and_untracked_top_level(self, tmp_path):
        _make_repo(tmp_path)
        (tmp_path / "docs").mkdir()
        (tmp_path / "docs" / "a.md").write_text("a", encoding="utf-8")
        _git(tmp_path, "add", "docs/a.md")
        (tmp_path / ".gitignore").write_text("ignored/\n", encoding="utf-8")
        (tmp_path / "ignored").mkdir()
        (tmp_path / "scratch").mkdir()
        (tmp_path / "scratch" / "n.txt").write_text("n", encoding="utf-8")
        assert crh.tracked_top_level(tmp_path) == {
            "AGENTS.md": False, "README.md": False, "docs": True,
        }
        assert crh.untracked_top_level(tmp_path) == {".gitignore", "scratch"}

    def test_non_repo_raises_runtime_error(self, tmp_path):
        with pytest.raises(RuntimeError):
            crh.tracked_top_level(tmp_path)

    def test_names_with_spaces_and_unicode(self, tmp_path):
        """条目名含空格与中文时按 NUL 分隔解析，不串项、不崩溃。"""
        repo = _make_repo(tmp_path)
        (repo / "带 空格 目录").mkdir()
        (repo / "带 空格 目录" / "说明.txt").write_text("x", encoding="utf-8")
        assert crh.untracked_top_level(repo) == {"带 空格 目录"}
        assert crh.main(["--path", str(repo), "--json"]) == 1


class TestCli:
    def test_strict_exit_1_with_findings_and_json(self, tmp_path, capsys):
        _make_repo(tmp_path)
        (tmp_path / "scratch").mkdir()
        assert crh.main(["--path", str(tmp_path), "--json"]) == 1
        payload = json.loads(capsys.readouterr().out)
        assert payload["counts"] == {"unregistered": 0, "untracked": 1, "empty-dir": 1}
        assert {finding["name"] for finding in payload["findings"]} == {"scratch"}
        assert payload["root"] == str(tmp_path)

    def test_warn_only_exit_0(self, tmp_path, capsys):
        _make_repo(tmp_path)
        (tmp_path / "scratch").mkdir()
        assert crh.main(["--path", str(tmp_path), "--warn-only"]) == 0
        assert "warn-only" in capsys.readouterr().out

    def test_clean_repo_exit_0(self, tmp_path, capsys):
        _make_repo(tmp_path)
        assert crh.main(["--path", str(tmp_path)]) == 0
        assert "通过" in capsys.readouterr().out

    def test_verbose_writes_diagnostics_to_stderr_only(self, tmp_path, capsys):
        _make_repo(tmp_path)
        assert crh.main(["--path", str(tmp_path), "-vv"]) == 0
        captured = capsys.readouterr()
        assert "仓库根" in captured.err
        assert "[INFO]" not in captured.out and "[DEBUG]" not in captured.out

    def test_non_repo_exit_2(self, tmp_path, capsys):
        (tmp_path / "AGENTS.md").write_text("x", encoding="utf-8")
        assert crh.main(["--path", str(tmp_path)]) == 2
        assert "git" in capsys.readouterr().out

    def test_missing_root_exit_2(self, tmp_path, capsys):
        missing = tmp_path / "no" / "such" / "dir"
        assert crh.main(["--path", str(missing)]) == 2
        assert capsys.readouterr().out.strip()
