# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

from lib import patterns as pt

from .conftest import _write_pattern, _complete_fm


class TestScanPatterns:

    def test_missing_domain_dir_creates_issue(self, tmp_path):
        for d in pt.PATTERN_DOMAINS:
            (tmp_path / d).mkdir(parents=True, exist_ok=True)
        patterns, issues = pt.scan_patterns(str(tmp_path))
        assert patterns == []
        assert issues == []

    def test_missing_directory_issue(self, tmp_path):
        (tmp_path / "methodology-patterns").mkdir(parents=True)
        patterns, issues = pt.scan_patterns(str(tmp_path))
        assert len(issues) >= 1
        assert any(i["type"] == "missing_directory" for i in issues)

    def test_excludes_readme(self, tmp_path):
        d = tmp_path / "methodology-patterns"
        d.mkdir(parents=True)
        (d / "README.md").write_text("# Index\n", encoding="utf-8")
        _write_pattern(tmp_path, "methodology-patterns", "p1.md", _complete_fm(id="p1"))
        patterns, issues = pt.scan_patterns(str(tmp_path))
        assert len(patterns) == 1
        assert patterns[0]["id"] == "p1"

    def test_missing_frontmatter_issue(self, tmp_path):
        for d in pt.PATTERN_DOMAINS:
            (tmp_path / d).mkdir(parents=True, exist_ok=True)
        bad = tmp_path / "methodology-patterns" / "bad.md"
        bad.write_text("# No fm\n", encoding="utf-8")
        patterns, issues = pt.scan_patterns(str(tmp_path))
        fm_issues = [i for i in issues if i["type"] == "missing_frontmatter"]
        assert len(fm_issues) == 1

    def test_missing_fields_issue(self, tmp_path):
        for d in pt.PATTERN_DOMAINS:
            (tmp_path / d).mkdir(parents=True, exist_ok=True)
        p = tmp_path / "methodology-patterns" / "partial.md"
        p.write_text('+++\nid = "x"\n+++\n\n# B\n', encoding="utf-8")
        patterns, issues = pt.scan_patterns(str(tmp_path))
        field_issues = [i for i in issues if i["type"] == "missing_fields"]
        assert len(field_issues) == 1
        assert "domain" in field_issues[0]["fields"]

    def test_domain_stripped_suffix(self, tmp_path):
        _write_pattern(tmp_path, "architecture-patterns", "arch.md", _complete_fm(id="arch1"))
        patterns, _ = pt.scan_patterns(str(tmp_path))
        assert len(patterns) == 1
        assert patterns[0]["domain"] == "architecture"
        assert "file" in patterns[0]

    def test_filepath_added(self, tmp_path):
        _write_pattern(tmp_path, "code-patterns", "c1.md", _complete_fm(id="c1"))
        patterns, _ = pt.scan_patterns(str(tmp_path))
        assert "filepath" in patterns[0]
        assert patterns[0]["filepath"].endswith("c1.md")



class TestIterPatternMd:
    """门禁只判已入库内容：被 gitignore 的中间产物不得进入成熟度检查。

    负向自证：docs/.../research-knowledge/.writing/files/*.md 未被 git 跟踪
    且被 .gitignore:220 忽略，却曾被判「缺少 frontmatter」把 CI 判红。
    """

    def test_untracked_file_excluded_in_git_repo(self, tmp_path):
        import subprocess
        subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
        root = tmp_path / "methodology-patterns"
        root.mkdir()
        (root / "tracked.md").write_text("# tracked\n", encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
        draft_dir = root / ".writing" / "files"
        draft_dir.mkdir(parents=True)
        (draft_dir / "draft.md").write_text("# draft\n", encoding="utf-8")

        names = {f.name for f in pt.iter_pattern_md(root)}
        assert "tracked.md" in names
        assert "draft.md" not in names, "未跟踪的草稿被纳入成熟度检查"

    def test_fallback_to_rglob_outside_repo(self, tmp_path):
        """非 git 目录回退 rglob，保证脱离仓库仍可运行。"""
        root = tmp_path / "methodology-patterns"
        root.mkdir()
        (root / "a.md").write_text("# a\n", encoding="utf-8")
        assert [f.name for f in pt.iter_pattern_md(root)] == ["a.md"]

    def test_scan_excludes_untracked(self, tmp_path):
        import subprocess
        subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
        for d in pt.PATTERN_DOMAINS:
            (tmp_path / d).mkdir(parents=True, exist_ok=True)
        target = tmp_path / "methodology-patterns"
        (target / "ok.md").write_text("# 无 frontmatter\n", encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
        junk = target / ".writing"
        junk.mkdir()
        (junk / "draft.md").write_text("# 草稿\n", encoding="utf-8")

        _patterns, issues = pt.scan_patterns(str(tmp_path))
        paths = [i["path"] for i in issues]
        assert not any("draft.md" in p for p in paths), f"未跟踪草稿产生 issue：{paths}"
