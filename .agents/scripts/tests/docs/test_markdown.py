"""lib.markdown 单元测试。"""


# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

from pathlib import Path

import os
import subprocess

import pytest

from lib import markdown as md
from lib import project as proj


def _create_junction(link: Path, target: Path) -> bool:
    """创建可穿越的目录 junction；平台不支持或运行环境受限时返回 False。"""
    if os.name != "nt":
        return False
    result = subprocess.run(
        ["cmd", "/c", "mklink", "/J", str(link), str(target)],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        return False
    try:
        os.listdir(link)
    except OSError:
        # 受限环境（如文件系统沙箱）会建出 reparse point 但无法穿越，清理后放弃
        subprocess.run(["cmd", "/c", "rmdir", str(link)], capture_output=True)
        return False
    return True


@pytest.fixture
def make_junction(tmp_path):
    """按需创建 junction，并在用例结束后主动删除（junction 会阻塞 rmtree）。"""
    created: list[Path] = []

    def _make(link: Path, target: Path) -> Path:
        if not _create_junction(link, target):
            pytest.skip("当前环境不支持可穿越的目录 junction")
        created.append(link)
        return link

    yield _make

    for link in created:
        subprocess.run(["cmd", "/c", "rmdir", str(link)], capture_output=True)


class TestFindMarkdownFiles:

    def test_finds_md_files(self, tmp_path):
        (tmp_path / "a.md").write_text("# A\n", encoding="utf-8")
        (tmp_path / "b.md").write_text("# B\n", encoding="utf-8")
        sub = tmp_path / "sub"
        sub.mkdir()
        (sub / "c.md").write_text("# C\n", encoding="utf-8")
        files = md.find_markdown_files(tmp_path)
        names = sorted(f.name for f in files)
        assert names == ["a.md", "b.md", "c.md"]

    def test_excludes_default_dirs(self, tmp_path):
        (tmp_path / "keep.md").write_text("# K\n", encoding="utf-8")
        for d in [".git", "vendor", "__pycache__", ".temp", "node_modules", ".venv"]:
            bad = tmp_path / d
            bad.mkdir()
            (bad / "bad.md").write_text("# bad\n", encoding="utf-8")
        files = md.find_markdown_files(tmp_path)
        assert len(files) == 1
        assert files[0].name == "keep.md"

    def test_excludes_non_worktree_prefixes(self, tmp_path):
        (tmp_path / "keep.md").write_text("# K\n", encoding="utf-8")
        backup_dir = tmp_path / ".meta" / "backup" / "docs"
        backup_dir.mkdir(parents=True)
        (backup_dir / "backup.md").write_text("# backup\n", encoding="utf-8")
        external_dir = tmp_path / "external" / "vendor-docs"
        external_dir.mkdir(parents=True)
        (external_dir / "external.md").write_text("# external\n", encoding="utf-8")
        playground_dir = tmp_path / "playground" / "reports"
        playground_dir.mkdir(parents=True)
        (playground_dir / "playground.md").write_text("# playground\n", encoding="utf-8")

        files = md.find_markdown_files(tmp_path)

        names = sorted(f.name for f in files)
        assert names == ["keep.md"]

    def test_extra_exclude_dirs(self, tmp_path):
        (tmp_path / "keep.md").write_text("# K\n", encoding="utf-8")
        hidden = tmp_path / "drafts"
        hidden.mkdir()
        (hidden / "x.md").write_text("# x\n", encoding="utf-8")
        files = md.find_markdown_files(tmp_path, exclude_dirs=["drafts/"])
        assert len(files) == 1
        assert files[0].name == "keep.md"

    def test_repo_root_relative_exclude_works_in_subdir_scan(self, tmp_path):
        # 工程根标记（resolve_project_root 以 AGENTS.md 为锚点）
        (tmp_path / "AGENTS.md").write_text("# Root\n", encoding="utf-8")
        scan_root = tmp_path / "sub"
        excluded_dir = scan_root / "example-wiki"
        excluded_dir.mkdir(parents=True)
        (excluded_dir / "placeholder.md").write_text("# P\n", encoding="utf-8")
        (scan_root / "keep.md").write_text("# K\n", encoding="utf-8")
        # 排除项为工程根相对路径，扫描根为其子目录时仍应生效
        files = md.find_markdown_files(scan_root, exclude_dirs=["sub/example-wiki"])
        names = sorted(f.name for f in files)
        assert names == ["keep.md"]

    def test_absolute_path_exclude(self, tmp_path):
        (tmp_path / "keep.md").write_text("# K\n", encoding="utf-8")
        hidden = tmp_path / "private"
        hidden.mkdir()
        (hidden / "secret.md").write_text("# S\n", encoding="utf-8")
        files = md.find_markdown_files(tmp_path, exclude_dirs=[str(hidden)])
        assert len(files) == 1
        assert files[0].name == "keep.md"

    def test_no_md_files(self, tmp_path):
        (tmp_path / "a.txt").write_text("text\n", encoding="utf-8")
        assert md.find_markdown_files(tmp_path) == []


class TestJunctionResolution:
    """junction 别名场景：判定必须以解析后的真实位置为准。"""

    def test_alias_to_non_worktree_is_filtered(self, tmp_path, make_junction):
        external = tmp_path / "external"
        external.mkdir()
        (external / "secret.md").write_text("# s\n", encoding="utf-8")
        alias = make_junction(tmp_path / "alias", external)

        path = alias / "secret.md"
        # 词法相对路径是 alias/...（不命中任何前缀），解析后落在 external/ 下
        assert path.relative_to(tmp_path).as_posix() == "alias/secret.md"
        assert proj.is_non_worktree_path(path, tmp_path) is True
        # 传入预解析根（批量扫描优化路径）时结论必须一致
        assert proj.is_non_worktree_path(path, tmp_path, tmp_path.resolve()) is True

    def test_alias_inside_prefix_follows_real_target(self, tmp_path, make_junction):
        docs = tmp_path / "docs"
        docs.mkdir()
        (docs / "keep.md").write_text("# k\n", encoding="utf-8")
        external = tmp_path / "external"
        external.mkdir()
        link = make_junction(external / "link", docs)

        path = link / "keep.md"
        # 词法前缀命中 external/，但真实位置在 docs/ 下，不应被判为非工作树
        assert path.relative_to(tmp_path).as_posix() == "external/link/keep.md"
        assert proj.is_non_worktree_path(path, tmp_path) is False
        assert proj.is_non_worktree_path(path, tmp_path, tmp_path.resolve()) is False

    def test_find_markdown_files_skips_alias_to_non_worktree(self, tmp_path, make_junction):
        external = tmp_path / "external"
        external.mkdir()
        (external / "secret.md").write_text("# s\n", encoding="utf-8")
        docs = tmp_path / "docs"
        docs.mkdir()
        (docs / "keep.md").write_text("# k\n", encoding="utf-8")
        make_junction(tmp_path / "alias", external)

        files = md.find_markdown_files(tmp_path)

        rels = sorted(p.relative_to(tmp_path).as_posix() for p in files)
        assert rels == ["docs/keep.md"]


class TestExtractTitle:

    def test_extracts_h1(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text("# Hello World\n\nSome content.\n", encoding="utf-8")
        assert md.extract_title(p) == "Hello World"

    def test_takes_first_h1(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text("# First\n\n## Second\n\n# Third\n", encoding="utf-8")
        assert md.extract_title(p) == "First"

    def test_no_h1_returns_empty(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text("## No H1\n\nContent.\n", encoding="utf-8")
        assert md.extract_title(p) == ""


class TestExtractDescription:

    def test_extracts_first_paragraph(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text("# Title\n\n这是第一个段落。这是更多内容。\n", encoding="utf-8")
        desc = md.extract_description(p)
        assert "这是第一个段落" in desc

    def test_skips_blockquotes(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text("# Title\n\n> A quote\n\n实际描述文字。更多内容。\n", encoding="utf-8")
        desc = md.extract_description(p)
        assert "实际描述文字" in desc

    def test_no_description_returns_empty(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text("# Title\n", encoding="utf-8")
        assert md.extract_description(p) == ""

    def test_stops_at_period_followed_by_space(self, tmp_path):
        """中文句号后须跟空白才分句。"""
        p = tmp_path / "doc.md"
        p.write_text("# Title\n\n第一句。 第二句。第三句。\n", encoding="utf-8")
        desc = md.extract_description(p)
        assert desc == "第一句"

    def test_folds_manually_wrapped_paragraph(self, tmp_path):
        """首段被手工换行时折叠成一行，避免只取半句（如「……六个页面，」）。"""
        p = tmp_path / "doc.md"
        p.write_text(
            "# Title\n\n面向全人类的活动报名小程序：活动首页、报名记录六个页面，\n"
            "支持微信授权登录，数据存于云端。\n",
            encoding="utf-8",
        )
        desc = md.extract_description(p)
        assert "六个页面，支持微信授权登录" in desc
        assert not desc.endswith("，")

    def test_bold_lead_is_not_treated_as_list(self, tmp_path):
        """段首加粗（**…**）不是列表，不能被当成结构性行而丢掉整段描述。"""
        p = tmp_path / "doc.md"
        p.write_text(
            "# Title\n\n**Python 3.14 平台** —— 自主循环 + 沙箱通道。\n",
            encoding="utf-8",
        )
        desc = md.extract_description(p)
        assert desc.startswith("**Python 3.14 平台**")

    def test_ordered_list_is_not_description(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text("# Title\n\n1. 第一步\n2. 第二步\n", encoding="utf-8")
        assert md.extract_description(p) == ""

    def test_blockquote_used_when_no_paragraph(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text(
            "# Title\n\n> 一句话导语。\n\n## 小节\n\n正文。\n", encoding="utf-8"
        )
        assert md.extract_description(p) == "一句话导语"


class TestParseInlineLinks:

    def test_finds_links(self):
        content = "See [the docs](doc.md) and [other](path/to/file.md)."
        links = md.parse_inline_links(content)
        assert len(links) == 2
        assert links[0] == ("the docs", "doc.md")
        assert links[1] == ("other", "path/to/file.md")

    def test_no_links(self):
        assert md.parse_inline_links("Just plain text.") == []

    def test_strips_url_whitespace(self):
        content = "[click](  page.md  )"
        links = md.parse_inline_links(content)
        assert links[0] == ("click", "page.md")


class TestUpdateMarkerRegion:

    def test_replaces_marker_content(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text(
            "Before\n<!-- START -->\nold content\n<!-- END -->\nAfter\n",
            encoding="utf-8",
        )
        md.update_marker_region(p, "<!-- START -->", "<!-- END -->", "new content")
        result = p.read_text(encoding="utf-8")
        assert "new content" in result
        assert "old content" not in result
        assert "Before" in result
        assert "After" in result

    def test_missing_start_marker_raises(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text("<!-- END -->\nx\n", encoding="utf-8")
        with pytest.raises(ValueError, match="未找到标记"):
            md.update_marker_region(p, "<!-- START -->", "<!-- END -->", "new")

    def test_missing_end_marker_raises(self, tmp_path):
        p = tmp_path / "doc.md"
        p.write_text("<!-- START -->\nx\n", encoding="utf-8")
        with pytest.raises(ValueError, match="未找到标记"):
            md.update_marker_region(p, "<!-- START -->", "<!-- END -->", "new")

