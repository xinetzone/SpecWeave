"""docgen.py 单元测试。

覆盖主要使用场景：
- _dash_parse_yaml_simple: YAML frontmatter 简单解析
- _dash_scan_spec: Spec 任务状态扫描（completed/pending/in_progress）
- ThemeStatus/SpecStatus 数据类属性
- _nav_generate_table/_apps_generate_table/_dash_generate_table: 表格生成
- _nav_extract_title/_nav_extract_description: 文档元信息提取
- _apps_extract_title/_apps_extract_desc: 应用元信息提取
- _apps_update_compat: 兼容模式章节更新
"""


# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import pytest
from pathlib import Path
from argparse import Namespace

from docgen import (
    _build_light_spec_readme,
    _build_theme_dashboard_table,
    _dash_parse_yaml_simple,
    _dash_scan_all_specs,
    _dash_scan_spec,
    _dash_generate_table,
    _dash_scan_themes,
    _nav_extract_title,
    _nav_extract_description,
    _nav_scan_docs,
    _nav_generate_table,
    _apps_extract_title,
    _apps_extract_desc,
    _apps_scan,
    _apps_generate_table,
    _apps_update_compat,
    _truncate_description,
    SpecStatus,
    ThemeStatus,
    UNCHECKED_LIST_RE,
    CHECKED_LIST_RE,
    UNCHECKED_HEADING_RE,
    CHECKED_HEADING_RE,
    COMPLETED_STATUSES,
)


class TestDashParseYamlSimple:
    """_dash_parse_yaml_simple 测试：简单 YAML frontmatter 解析。"""

    def test_empty_content(self):
        assert _dash_parse_yaml_simple("") == {}

    def test_no_frontmatter(self):
        content = "# Title\nSome content here."
        assert _dash_parse_yaml_simple(content) == {}

    def test_basic_frontmatter(self):
        content = "---\nstatus: completed\ntitle: Test\n---\n# Body"
        result = _dash_parse_yaml_simple(content)
        assert result["status"] == "completed"
        assert result["title"] == "Test"

    def test_quoted_values(self):
        content = '---\nstatus: "in progress"\ntitle: \'My Spec\'\n---\n'
        result = _dash_parse_yaml_simple(content)
        assert result["status"] == "in progress"
        assert result["title"] == "My Spec"

    def test_values_with_colons(self):
        content = "---\ndesc: this: has: colons\n---\n"
        result = _dash_parse_yaml_simple(content)
        assert result["desc"] == "this: has: colons"

    def test_whitespace_handling(self):
        content = "---\n  status  :  done  \n  priority : high\n---\n"
        result = _dash_parse_yaml_simple(content)
        assert result["status"] == "done"
        assert result["priority"] == "high"


class TestCheckboxRegex:
    """复选框正则测试。"""

    def test_unchecked_list(self):
        text = "- [ ] task 1\n- [x] task 2\n- [ ] task 3"
        assert len(UNCHECKED_LIST_RE.findall(text)) == 2

    def test_checked_list(self):
        text = "- [ ] task 1\n- [x] done\n- [X] DONE"
        assert len(CHECKED_LIST_RE.findall(text)) == 2

    def test_unchecked_heading(self):
        text = "## [ ] Section\n### [x] Done Section\n## [ ] Another"
        assert len(UNCHECKED_HEADING_RE.findall(text)) == 2

    def test_checked_heading_case_insensitive(self):
        text = "## [x] Done\n### [X] Also Done"
        assert len(CHECKED_HEADING_RE.findall(text)) == 2


class TestSpecStatus:
    """SpecStatus 数据类测试。"""

    def test_basic_creation(self):
        s = SpecStatus(name="test-spec", completed=False, total_tasks=5, done_tasks=2)
        assert s.name == "test-spec"
        assert s.completed is False
        assert s.total_tasks == 5
        assert s.done_tasks == 2


class TestThemeStatus:
    """ThemeStatus 数据类属性测试。"""

    def test_empty_theme(self):
        t = ThemeStatus(name="empty", specs=[])
        assert t.total == 0
        assert t.completed_count == 0
        assert t.in_progress_count == 0
        assert t.pending_count == 0
        assert t.progress == 100

    def test_all_completed(self):
        specs = [
            SpecStatus("a", True, 3, 3),
            SpecStatus("b", True, 5, 5),
        ]
        t = ThemeStatus(name="done", specs=specs)
        assert t.total == 2
        assert t.completed_count == 2
        assert t.in_progress_count == 0
        assert t.pending_count == 0
        assert t.progress == 100

    def test_mixed_status(self):
        specs = [
            SpecStatus("done", True, 3, 3),
            SpecStatus("ip", False, 5, 2),
            SpecStatus("pending", False, 4, 0),
        ]
        t = ThemeStatus(name="mixed", specs=specs)
        assert t.total == 3
        assert t.completed_count == 1
        assert t.in_progress_count == 1
        assert t.pending_count == 1
        assert t.progress == 33

    def test_all_pending(self):
        specs = [
            SpecStatus("a", False, 0, 0),
            SpecStatus("b", False, 0, 0),
        ]
        t = ThemeStatus(name="pending", specs=specs)
        assert t.completed_count == 0
        assert t.progress == 0


class TestDashScanSpec:
    """_dash_scan_spec 测试：Spec 目录任务状态扫描。"""

    def test_no_tasks_file(self, tmp_path):
        spec_dir = tmp_path / "my-spec"
        spec_dir.mkdir()
        status = _dash_scan_spec(spec_dir)
        assert status.name == "my-spec"
        assert status.completed is False
        assert status.total_tasks == 0

    def test_all_unchecked(self, tmp_path):
        spec_dir = tmp_path / "spec1"
        spec_dir.mkdir()
        tasks = spec_dir / "tasks.md"
        tasks.write_text("""# Tasks
- [ ] Task 1
- [ ] Task 2
- [ ] Task 3
""", encoding="utf-8")
        status = _dash_scan_spec(spec_dir)
        assert status.total_tasks == 3
        assert status.done_tasks == 0
        assert status.completed is False

    def test_all_checked(self, tmp_path):
        spec_dir = tmp_path / "spec2"
        spec_dir.mkdir()
        tasks = spec_dir / "tasks.md"
        tasks.write_text("""# Tasks
- [x] Task 1
- [x] Task 2
""", encoding="utf-8")
        status = _dash_scan_spec(spec_dir)
        assert status.total_tasks == 2
        assert status.done_tasks == 2
        assert status.completed is True

    def test_partial_done(self, tmp_path):
        spec_dir = tmp_path / "spec3"
        spec_dir.mkdir()
        tasks = spec_dir / "tasks.md"
        tasks.write_text("""# Tasks
- [x] Done
- [ ] Not done
- [x] Also done
""", encoding="utf-8")
        status = _dash_scan_spec(spec_dir)
        assert status.total_tasks == 3
        assert status.done_tasks == 2
        assert status.completed is False

    def test_status_from_toml_frontmatter(self, tmp_path):
        spec_dir = tmp_path / "spec4"
        spec_dir.mkdir()
        tasks = spec_dir / "tasks.md"
        tasks.write_text("""---
status: completed
---
# Tasks
- [ ] Remaining
""", encoding="utf-8")
        status = _dash_scan_spec(spec_dir)
        assert status.completed is True
        assert status.done_tasks == status.total_tasks

    def test_status_from_yaml_frontmatter(self, tmp_path):
        spec_dir = tmp_path / "spec5"
        spec_dir.mkdir()
        tasks = spec_dir / "tasks.md"
        tasks.write_text("""---
status: done
---
# Tasks
- [ ] Still open
""", encoding="utf-8")
        status = _dash_scan_spec(spec_dir)
        assert status.completed is True

    def test_code_blocks_ignored(self, tmp_path):
        spec_dir = tmp_path / "spec6"
        spec_dir.mkdir()
        tasks = spec_dir / "tasks.md"
        tasks.write_text("""# Tasks
- [x] Real task

```markdown
- [ ] This is in code block
- [x] Also code
```

- [ ] Another real task
""", encoding="utf-8")
        status = _dash_scan_spec(spec_dir)
        assert status.total_tasks == 2
        assert status.done_tasks == 1

    def test_heading_checkboxes_counted(self, tmp_path):
        spec_dir = tmp_path / "spec7"
        spec_dir.mkdir()
        tasks = spec_dir / "tasks.md"
        tasks.write_text("""## [x] Phase 1
- [x] Task A
## [ ] Phase 2
- [ ] Task B
""", encoding="utf-8")
        status = _dash_scan_spec(spec_dir)
        assert status.total_tasks == 4
        assert status.done_tasks == 2


class TestDashGenerateTable:
    """_dash_generate_table 测试：看板表格生成。"""

    def test_all_completed_themes(self):
        themes = [
            ThemeStatus("core", [SpecStatus("a", True, 3, 3), SpecStatus("b", True, 2, 2)]),
        ]
        table = _dash_generate_table(themes)
        assert "100%" in table
        assert "🎉" in table
        assert "✅" in table

    def test_zero_progress(self):
        themes = [
            ThemeStatus("new", [SpecStatus("a", False, 0, 0)]),
        ]
        table = _dash_generate_table(themes)
        assert "0%" in table
        assert "📋" in table

    def test_partial_progress(self):
        themes = [
            ThemeStatus("wip", [
                SpecStatus("done", True, 3, 3),
                SpecStatus("ip", False, 5, 2),
            ]),
        ]
        table = _dash_generate_table(themes)
        assert "🔧" in table
        assert "50%" in table

    def test_empty_themes_list(self):
        table = _dash_generate_table([])
        assert "0/0" in table
        assert "0%" in table
        assert "🎉" in table

    def test_table_structure(self):
        themes = [ThemeStatus("test", [SpecStatus("a", True, 1, 1)])]
        table = _dash_generate_table(themes)
        assert "| 主题 |" in table
        assert "| Spec 数 |" in table
        assert "test" in table


class TestNavExtractTitle:
    """_nav_extract_title 测试。"""

    def test_with_h1(self, tmp_path):
        f = tmp_path / "doc.md"
        f.write_text("# My Document\nSome content", encoding="utf-8")
        assert _nav_extract_title(f) == "My Document"

    def test_without_h1_uses_stem(self, tmp_path):
        f = tmp_path / "my-doc.md"
        f.write_text("No title here\nJust content", encoding="utf-8")
        assert _nav_extract_title(f) == "my-doc"

    def test_h1_with_special_chars(self, tmp_path):
        f = tmp_path / "guide.md"
        f.write_text("# Guide: Part 1 — Intro\n", encoding="utf-8")
        assert "Guide" in _nav_extract_title(f)


class TestNavExtractDescription:
    """_nav_extract_description 测试。"""

    def test_manual_description_takes_priority(self, tmp_path):
        f = tmp_path / "project-overview.md"
        f.write_text("# Project\nWrong desc", encoding="utf-8")
        desc = _nav_extract_description(f)
        assert "项目定位" in desc

    def test_extracted_description_truncated(self, tmp_path):
        f = tmp_path / "long.md"
        long_desc = "A" * 100
        f.write_text(f"# Long\n\n{long_desc}", encoding="utf-8")
        desc = _nav_extract_description(f)
        assert len(desc) <= 60
        assert desc.endswith("...")

    def test_falls_back_to_title(self, tmp_path):
        f = tmp_path / "empty.md"
        f.write_text("# Just A Title", encoding="utf-8")
        desc = _nav_extract_description(f)
        assert "Just A Title" in desc or desc == "empty"


class TestNavGenerateTable:
    """_nav_generate_table 测试。"""

    def test_basic_table(self):
        entries = [
            ("Doc A", "a.md", "Description A", False),
            ("Doc B", "b.md", "Description B", False),
        ]
        table = _nav_generate_table(entries, "docs/", "")
        assert "| 文档 | 说明 |" in table
        assert "[Doc A](docs/a.md)" in table
        assert "[Doc B](docs/b.md)" in table
        assert "Description A" in table

    def test_root_file_prefix(self):
        entries = [("Root", "README.md", "Root doc", True)]
        table = _nav_generate_table(entries, "docs/", "")
        assert "[Root](README.md)" in table

    def test_empty_entries(self):
        table = _nav_generate_table([], "docs/", "")
        assert "| 文档 | 说明 |" in table
        assert "|------|------|" in table


class TestAppsExtractTitle:
    """_apps_extract_title 测试。"""

    def test_no_readme(self, tmp_path):
        app_dir = tmp_path / "myapp"
        app_dir.mkdir()
        assert _apps_extract_title(app_dir / "README.md", "myapp") == "myapp"

    def test_readme_with_title(self, tmp_path):
        app_dir = tmp_path / "coolapp"
        app_dir.mkdir()
        readme = app_dir / "README.md"
        readme.write_text("# Cool Application\nDesc here", encoding="utf-8")
        assert _apps_extract_title(readme, "coolapp") == "Cool Application"

    def test_readme_without_title(self, tmp_path):
        app_dir = tmp_path / "util"
        app_dir.mkdir()
        readme = app_dir / "README.md"
        readme.write_text("Just some text without title", encoding="utf-8")
        assert _apps_extract_title(readme, "util") == "util"


class TestTruncateDescription:
    """_truncate_description：按语义边界截断，不产出半句。"""

    def test_short_text_untouched(self):
        text = "短描述不需要截断"
        assert _truncate_description(text, 120) == text

    def test_cut_at_sentence_end_without_ellipsis(self):
        text = "第一句完整描述。" + "第二句更长的补充内容" * 10
        out = _truncate_description(text, 40)
        assert out.endswith("。")
        assert "..." not in out
        assert len(out) <= 40

    def test_clause_end_gets_ellipsis_and_no_dangling_comma(self):
        # 「……六个页面，」这种以逗号收尾的半句是本次要消灭的形态
        text = "面向全人类的活动报名小程序：活动首页、活动详情、报名记录、我的活动六个页面，" + "后续内容" * 20
        out = _truncate_description(text, 40)
        assert out.endswith("...")
        assert not out.rstrip(".").endswith("，")
        assert len(out) <= 40

    def test_no_cut_inside_brackets(self):
        text = "道德大师兄品牌规范层（AI 协作入口 + 18 条品牌红线 + 内容规范；产品设计文档在产品站）"
        out = _truncate_description(text, 20)
        # 切在括号内会留下未闭合左括号；这里必须退到括号外
        assert out.count("（") == out.count("）")
        assert len(out) <= 20

    def test_hard_cut_without_punctuation(self):
        out = _truncate_description("A" * 100, 60)
        assert len(out) <= 60
        assert out.endswith("...")

    def test_whitespace_normalized(self):
        out = _truncate_description("多行\n描述   含空白", 120)
        assert out == "多行 描述 含空白"


class TestAppsExtractDesc:
    """_apps_extract_desc 测试。"""

    def test_no_readme(self, tmp_path):
        readme = tmp_path / "nonexistent" / "README.md"
        desc = _apps_extract_desc(readme, "myapp")
        assert "myapp" in desc
        assert "应用" in desc

    def test_description_truncated(self, tmp_path):
        app_dir = tmp_path / "longapp"
        app_dir.mkdir()
        readme = app_dir / "README.md"
        long_desc = "B" * 200
        readme.write_text(f"# Long\n{long_desc}", encoding="utf-8")
        desc = _apps_extract_desc(readme, "longapp")
        assert len(desc) <= 120
        assert desc.endswith("...")

    def test_complete_first_sentence_kept_whole(self, tmp_path):
        """首句能装进上限时必须整句保留，不再按字数硬切。"""
        app_dir = tmp_path / "sentenceapp"
        app_dir.mkdir()
        readme = app_dir / "README.md"
        readme.write_text(
            "# Sentence\n\n本地单用户 Web 应用：多行程管理、每日编排、预算跟踪。第二句不再收。\n",
            encoding="utf-8",
        )
        desc = _apps_extract_desc(readme, "sentenceapp")
        assert desc.endswith("预算跟踪")
        assert "第二句" not in desc

    def test_falls_back_to_title(self, tmp_path):
        app_dir = tmp_path / "plain"
        app_dir.mkdir()
        readme = app_dir / "README.md"
        readme.write_text("# Plain App", encoding="utf-8")
        desc = _apps_extract_desc(readme, "plain")
        assert "Plain App" in desc or "plain" in desc


class TestAppsGenerateTable:
    """_apps_generate_table 测试。"""

    def test_basic_table(self):
        entries = [
            ("app1", "App One", "First application", True),
            ("app2", "App Two", "Second application", True),
        ]
        table = _apps_generate_table(entries)
        assert "| 应用 | 说明 | 入口 |" in table
        assert "`app1/`" in table
        assert "First application" in table
        assert "[README.md](app1/README.md)" in table

    def test_no_readme_uses_backtick(self):
        entries = [("no-readme", "No Readme App", "App without README", False)]
        table = _apps_generate_table(entries)
        assert "`no-readme/`（暂无 README）" in table
        assert "[README.md](no-readme/README.md)" not in table

    def test_empty_entries(self):
        table = _apps_generate_table([])
        assert "| 应用 | 说明 | 入口 |" in table


class TestThemeDashboardSpecLink:
    """主题看板不得为不存在的 spec.md 生成链接。

    背景（2026-11-09 基线复核）：`_build_theme_dashboard_table` 无条件输出
    `[name](name/spec.md)`，导致 `.trae/specs/okf-wiki-ecosystem/README.md`
    等看板产生 19 条指向不存在文件的死链，并被记入链接基线。
    """

    def test_scan_marks_spec_presence(self, tmp_path):
        specs_root = tmp_path / "specs"
        with_spec = specs_root / "theme" / "has-spec"
        with_spec.mkdir(parents=True)
        (with_spec / "spec.md").write_text("# spec\n", encoding="utf-8")
        (with_spec / "tasks.md").write_text("- [ ] a\n", encoding="utf-8")
        no_spec = specs_root / "theme" / "no-spec"
        no_spec.mkdir(parents=True)
        (no_spec / "tasks.md").write_text("- [ ] b\n", encoding="utf-8")

        themes = _dash_scan_all_specs(specs_root)
        flags = {s.name: s.has_spec for s in themes[0].specs}
        assert flags == {"has-spec": True, "no-spec": False}

    def test_missing_spec_renders_plain_text(self):
        specs = [
            SpecStatus(
                name="has-spec",
                completed=False,
                total_tasks=0,
                done_tasks=0,
                has_spec=True,
            ),
            SpecStatus(
                name="no-spec",
                completed=False,
                total_tasks=0,
                done_tasks=0,
                has_spec=False,
            ),
        ]
        table = _build_theme_dashboard_table(specs)
        assert "[has-spec](has-spec/spec.md)" in table
        assert "(no-spec/spec.md)" not in table
        assert "| 2 | no-spec |" in table


class TestThemeDashboardTrio:
    """主题看板「三件套」列必须反映真实文件存在性。

    背景（2026-12-15 修复）：旧实现用 `total_tasks > 0` 推断 tasks.md 是否存在，
    并把 review 写死为 `False`（注释为「暂不检测」）。后果有二：

    1. spec-mode 规格的 tasks.md 用 `- **Status**: pending` 描述任务、不含 `- [ ]`
       复选框，被误判成「没有 tasks」，三件套显示 ✗；
    2. review.md 即便存在也永远显示 ✗。

    两者叠加，看板对「有 tasks 有 review」的规格一律谎报 `✓✗✗`。
    """

    def test_scan_marks_trio_by_file_existence(self, tmp_path):
        specs_root = tmp_path / "specs"
        full = specs_root / "theme" / "full-trio"
        full.mkdir(parents=True)
        (full / "spec.md").write_text("# spec\n", encoding="utf-8")
        (full / "tasks.md").write_text("- [ ] a\n", encoding="utf-8")
        (full / "review.md").write_text("# review\n", encoding="utf-8")
        partial = specs_root / "theme" / "tasks-only"
        partial.mkdir(parents=True)
        (partial / "spec.md").write_text("# spec\n", encoding="utf-8")
        (partial / "tasks.md").write_text("- [ ] b\n", encoding="utf-8")

        themes = _dash_scan_all_specs(specs_root)
        flags = {s.name: (s.has_tasks, s.has_review) for s in themes[0].specs}

        assert flags == {"full-trio": (True, True), "tasks-only": (True, False)}

    def test_spec_mode_tasks_without_checkbox_mark_tasks_present(self, tmp_path):
        """无复选框的 tasks.md（spec-mode 写法）仍须标记 tasks 存在。"""
        spec_dir = tmp_path / "spec-mode"
        spec_dir.mkdir()
        (spec_dir / "spec.md").write_text("# spec\n", encoding="utf-8")
        (spec_dir / "tasks.md").write_text(
            "## Task 1\n- **Status**: `pending`\n- **Priority**: high\n", encoding="utf-8"
        )

        status = _dash_scan_spec(spec_dir)

        assert status.total_tasks == 0, "无复选框时任务计数仍为 0（状态判定口径不变）"
        assert status.has_tasks is True, "三件套必须按文件存在性标记 tasks"

    def test_table_renders_three_marks(self):
        specs = [
            SpecStatus(
                name="full", completed=False, total_tasks=2, done_tasks=1,
                has_spec=True, has_tasks=True, has_review=True,
            ),
            SpecStatus(
                name="skeleton", completed=False, total_tasks=0, done_tasks=0,
                has_spec=True, has_tasks=False, has_review=False,
            ),
        ]

        table = _build_theme_dashboard_table(specs)

        assert "| ✓/✓/✓ |" in table
        assert "| ✓/✗/✗ |" in table


class TestAppsUpdateCompat:
    """_apps_update_compat 测试：兼容模式章节替换。"""

    def test_no_section_found(self):
        content = "# README\nSome content without apps section"
        result = _apps_update_compat(content, "| new table |")
        assert result is None

    def test_section_with_table(self):
        content = """# Main
Some text

### 2.3 应用清单

| 应用 | 说明 | 入口 |
|---|---|---|
| old/ | Old app | [README](old/README.md) |

## Next Section
More content
"""
        new_table = "| 应用 | 说明 | 入口 |\n|---|---|---|\n| new/ | New | [README](new/README.md) |"
        result = _apps_update_compat(content, new_table)
        assert result is not None
        assert "new/" in result
        assert "New" in result
        assert "## Next Section" in result
        assert "old/" not in result

    def test_section_at_end_of_file(self):
        content = """# Main
### 2.3 应用清单

Old content here
No more sections after this
"""
        new_table = "| new table |"
        result = _apps_update_compat(content, new_table)
        assert result is not None
        assert "new table" in result


class TestCompletedStatuses:
    """完成状态关键词测试。"""

    def test_known_completed_statuses(self):
        assert "completed" in COMPLETED_STATUSES
        assert "done" in COMPLETED_STATUSES
        assert "finished" in COMPLETED_STATUSES
        assert "complete" in COMPLETED_STATUSES

    def test_case_insensitive_matching(self):
        for s in ["Completed", "DONE", "Finished", "COMPLETE"]:
            assert s.lower() in COMPLETED_STATUSES


class TestBuildLightSpecReadmeLinks:
    """全局看板只对真实存在的主题 README 生成链接。

    回归背景：53 个主题目录里只有 13 个有 README.md，旧实现无条件生成
    `./<theme>/README.md` 链接，使 .trae/specs/README.md 自身贡献 114 条
    断链（每个缺失主题在总览表和主题索引各一条）。
    """

    def test_missing_theme_readme_is_not_linked(self, tmp_path):
        (tmp_path / "with-readme").mkdir()
        (tmp_path / "with-readme" / "README.md").write_text("# x\n", encoding="utf-8")
        (tmp_path / "no-readme").mkdir()
        themes = [
            ThemeStatus(name="with-readme", specs=[]),
            ThemeStatus(name="no-readme", specs=[]),
        ]

        out = _build_light_spec_readme(themes, 0, tmp_path)

        assert "./with-readme/README.md" in out
        assert "./no-readme/README.md" not in out
        # 缺 README 的主题仍出现在看板中，只是不带链接
        assert "| no-readme |" in out

    def test_all_themes_with_readme_are_linked(self, tmp_path):
        for name in ("alpha", "beta"):
            (tmp_path / name).mkdir()
            (tmp_path / name / "README.md").write_text("# x\n", encoding="utf-8")
        themes = [ThemeStatus(name=n, specs=[]) for n in ("alpha", "beta")]

        out = _build_light_spec_readme(themes, 0, tmp_path)

        # 每个主题在总览表(主题名 + 查看)与主题索引各出现一次，共 3 处链接
        assert out.count("./alpha/README.md") == 3
        assert out.count("./beta/README.md") == 3


