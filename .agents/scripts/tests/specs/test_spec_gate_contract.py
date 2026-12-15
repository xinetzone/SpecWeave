"""spec 检查门禁判据契约测试。

覆盖三类曾长期误报的判据缺陷，以及基线台账的降级语义：

1. **三件套命名**：权威是 review.md（TRAE-spec-mode），checklist.md 为已废止的存量兼容。
   修判据前，仓内 750 个 spec 目录有 0 个 checklist.md、651 个 review.md，
   门禁却因缺 checklist.md 报 697 条假 FAIL。
2. **cross_references 非引用对象**：模板占位、glob 通配、brace expansion、绝对路径
   都不是具体引用，不应参与存在性校验。
3. **解析基准**：子项目顶层目录（apps/、projects/）不在 PROJECT_ROOT_PREFIXES 中，
   只按 spec 目录解析会把根下真实存在的文件误判为断链。
4. **基线降级语义**：命中项从 error 降为 warning，不伪造 passed；未命中项仍为 error。
"""

import json
from pathlib import Path

import pytest

from lib.spec.consistency_checkers import check_cross_references
from lib.spec_tool import baseline as spec_baseline
from lib.spec_tool.check_cmd import _resolve_checkpoint_file, _run_spec_checks


# ============================================================
# helpers
# ============================================================

def _make_spec_dir(tmp_path: Path, name: str, *, spec: str = "# Spec\n",
                   tasks: str | None = "# Tasks\n",
                   review: str | None = None,
                   checklist: str | None = None) -> Path:
    d = tmp_path / name
    d.mkdir()
    (d / "spec.md").write_text(spec, encoding="utf-8")
    if tasks is not None:
        (d / "tasks.md").write_text(tasks, encoding="utf-8")
    if review is not None:
        (d / "review.md").write_text(review, encoding="utf-8")
    if checklist is not None:
        (d / "checklist.md").write_text(checklist, encoding="utf-8")
    return d


# ============================================================
# 1. 三件套命名判据
# ============================================================

class TestCheckpointFileResolution:
    """review.md 为权威，checklist.md 为存量兼容。"""

    def test_review_only_is_accepted(self, tmp_path: Path):
        d = _make_spec_dir(tmp_path, "a", review="# Review\n")
        assert _resolve_checkpoint_file(d) == d / "review.md"

    def test_legacy_checklist_only_is_accepted(self, tmp_path: Path):
        """存量 spec 只有 checklist.md 时不得报缺文件。"""
        d = _make_spec_dir(tmp_path, "b", checklist="# Checklist\n")
        assert _resolve_checkpoint_file(d) == d / "checklist.md"

    def test_review_wins_when_both_exist(self, tmp_path: Path):
        d = _make_spec_dir(tmp_path, "c", review="# Review\n", checklist="# Checklist\n")
        assert _resolve_checkpoint_file(d) == d / "review.md"

    def test_neither_returns_none(self, tmp_path: Path):
        d = _make_spec_dir(tmp_path, "d")
        assert _resolve_checkpoint_file(d) is None

    def test_missing_reports_review_not_checklist(self, tmp_path: Path):
        """两者皆缺时，报的缺失文件名必须是权威命名 review.md。"""
        d = _make_spec_dir(tmp_path, "e")
        result = _run_spec_checks(d, tmp_path)
        assert result["missing_files"] == ["review.md"]
        assert result["error_count"] == 1

    def test_legacy_checklist_does_not_trigger_missing(self, tmp_path: Path):
        """负向自证：只有 checklist.md 的目录不得被判为缺文件。"""
        d = _make_spec_dir(tmp_path, "f", checklist="## 类别\n- [ ] 检查点一\n")
        result = _run_spec_checks(d, tmp_path)
        assert result["missing_files"] == []


# ============================================================
# 2. cross_references 非引用对象过滤
# ============================================================

class TestCrossReferenceFiltering:
    """模板/glob/brace/绝对路径不是具体引用，不参与存在性校验。"""

    @pytest.mark.parametrize("literal", [
        ".trae/specs/<theme>/<project>/",           # 模板占位
        ".agents/scripts/check-*.py",               # glob 通配
        "concepts/{index,00-revenue}.md",           # brace expansion
        "/workspace/caffex/Makefile.config",        # POSIX 绝对路径
        "~/local/notes.md",                         # 家目录
        "C:\\Users\\x\\notes.md",                   # Windows 绝对路径
        "git@github.com:aduoge/xiaoman.git",        # SSH 远程仓库
        "gitee.com/xinetzone/SpecWeave",            # 省略 scheme 的网址
    ])
    def test_non_reference_is_ignored(self, tmp_path: Path, literal: str):
        text = f"见 `{literal}` 一节。\n"
        result = check_cross_references(text, tmp_path, tmp_path)
        assert result["invalid"] == []
        assert result["valid"] == []

    def test_real_broken_path_still_reported(self, tmp_path: Path):
        """负向自证：真断链仍须被报出，过滤不得把门禁变瞎。"""
        text = "见 `api/index.py`。\n"
        result = check_cross_references(text, tmp_path, tmp_path)
        assert result["invalid"] == ["api/index.py"]

    def test_relative_path_inside_spec_dir_resolves(self, tmp_path: Path):
        d = tmp_path / "spec"
        d.mkdir()
        (d / "notes.md").write_text("x", encoding="utf-8")
        result = check_cross_references("见 `./notes.md`。\n", tmp_path, d)
        assert result["valid"] == ["./notes.md"]
        assert result["invalid"] == []


# ============================================================
# 3. 解析基准：项目根回退
# ============================================================

class TestProjectRootFallback:
    """子项目顶层目录不在 PROJECT_ROOT_PREFIXES 时，须回退项目根。"""

    def test_root_relative_path_found_via_fallback(self, tmp_path: Path):
        root = tmp_path / "repo"
        spec_dir = root / ".trae" / "specs" / "demo"
        spec_dir.mkdir(parents=True)
        (root / "apps").mkdir()
        (root / "apps" / "AGENTS.md").write_text("x", encoding="utf-8")

        result = check_cross_references("见 `apps/AGENTS.md`。\n", root, spec_dir)
        assert result["valid"] == ["apps/AGENTS.md"]
        assert result["invalid"] == []

    def test_spec_dir_relative_still_preferred(self, tmp_path: Path):
        """spec 目录内同名文件优先，不得被根回退覆盖语义。"""
        root = tmp_path / "repo"
        spec_dir = root / ".trae" / "specs" / "demo"
        spec_dir.mkdir(parents=True)
        (spec_dir / "local.md").write_text("x", encoding="utf-8")

        result = check_cross_references("见 `./local.md`。\n", root, spec_dir)
        assert result["valid"] == ["./local.md"]


# ============================================================
# 4. 基线降级语义
# ============================================================

class TestBaselineSemantics:
    """命中基线只降级 severity，不伪造 passed。"""

    def _entry(self, kind, spec_dir, target, reason):
        return spec_baseline.build_entry(kind, spec_dir, target, reason, "2026-12-08")

    def test_baselined_broken_link_becomes_warning(self, tmp_path: Path):
        d = _make_spec_dir(tmp_path, "demo", spec="见 `api/index.py`。\n", review="# Review\n")
        rel = d.resolve().relative_to(tmp_path.resolve()).as_posix()
        baseline = {spec_baseline.fingerprint(spec_baseline.KIND_CROSS_REFERENCE, rel, "api/index.py")}

        result = _run_spec_checks(d, tmp_path, baseline=baseline)
        assert result["error_count"] == 0
        # 降级项必须仍可见，不得伪装成通过
        assert "api/index.py" in result["baselined"]
        assert result["warn_count"] >= 1

    def test_unbaselined_broken_link_stays_error(self, tmp_path: Path):
        """负向自证：未入账的断链仍须是 error，基线不得致盲门禁。"""
        d = _make_spec_dir(tmp_path, "demo", spec="见 `api/index.py`。\n", review="# Review\n")
        result = _run_spec_checks(d, tmp_path, baseline=set())
        assert result["error_count"] == 1
        assert result["cross_references"]["invalid"] == ["api/index.py"]

    def test_baselined_missing_file_becomes_warning(self, tmp_path: Path):
        d = _make_spec_dir(tmp_path, "demo")
        rel = d.resolve().relative_to(tmp_path.resolve()).as_posix()
        baseline = {spec_baseline.fingerprint(spec_baseline.KIND_MISSING_FILE, rel, "review.md")}

        result = _run_spec_checks(d, tmp_path, baseline=baseline)
        assert result["missing_files"] == ["review.md"]   # 缺失事实仍保留
        assert result["error_count"] == 0
        assert result["warn_count"] == 1

    def test_partial_baseline_keeps_error(self, tmp_path: Path):
        """只入账部分缺失项时，仍须报 error。"""
        d = _make_spec_dir(tmp_path, "demo", tasks=None)
        rel = d.resolve().relative_to(tmp_path.resolve()).as_posix()
        baseline = {spec_baseline.fingerprint(spec_baseline.KIND_MISSING_FILE, rel, "review.md")}

        result = _run_spec_checks(d, tmp_path, baseline=baseline)
        assert result["missing_files"] == ["tasks.md", "review.md"]
        assert result["error_count"] == 1

    def test_no_baseline_means_no_downgrade(self, tmp_path: Path):
        d = _make_spec_dir(tmp_path, "demo", spec="见 `api/index.py`。\n", review="# Review\n")
        result = _run_spec_checks(d, tmp_path, baseline=None)
        assert result["error_count"] == 1


# ============================================================
# 5. 基线模块自身的校验
# ============================================================

class TestBaselineModule:
    def _entry(self, kind, spec_dir, target, reason):
        return spec_baseline.build_entry(kind, spec_dir, target, reason, "2026-12-08")

    def test_roundtrip(self, tmp_path: Path):
        path = tmp_path / "b.json"
        entries = [self._entry(spec_baseline.KIND_CROSS_REFERENCE, "a/b", "x.py",
                               spec_baseline.REASON_SUBDIR_PATH)]
        spec_baseline.save_baseline(path, entries, "2026-12-08")
        loaded = spec_baseline.load_baseline(path)
        assert loaded == {spec_baseline.fingerprint(spec_baseline.KIND_CROSS_REFERENCE, "a/b", "x.py")}

    def test_missing_file_is_empty_baseline(self, tmp_path: Path):
        assert spec_baseline.load_baseline(tmp_path / "nope.json") == set()

    def test_rejects_unknown_reason(self, tmp_path: Path):
        path = tmp_path / "b.json"
        path.write_text(json.dumps({
            "version": 1, "generated_at": "2026-12-08",
            "entries": [{"kind": "cross_reference", "spec_dir": "a", "target": "x",
                         "since": "2026-12-08", "reason": "unclassified", "review_by": "2027-03-08"}],
        }), encoding="utf-8")
        with pytest.raises(spec_baseline.BaselineError):
            spec_baseline.load_baseline(path)

    def test_rejects_unknown_kind(self, tmp_path: Path):
        path = tmp_path / "b.json"
        path.write_text(json.dumps({
            "version": 1, "generated_at": "2026-12-08",
            "entries": [{"kind": "bogus", "spec_dir": "a", "target": "x",
                         "since": "2026-12-08", "reason": "subproject-path", "review_by": "2027-03-08"}],
        }), encoding="utf-8")
        with pytest.raises(spec_baseline.BaselineError):
            spec_baseline.load_baseline(path)

    def test_rejects_missing_field(self, tmp_path: Path):
        path = tmp_path / "b.json"
        path.write_text(json.dumps({
            "version": 1, "generated_at": "2026-12-08",
            "entries": [{"kind": "cross_reference", "spec_dir": "a", "target": "x",
                         "since": "2026-12-08", "reason": "subproject-path"}],
        }), encoding="utf-8")
        with pytest.raises(spec_baseline.BaselineError):
            spec_baseline.load_baseline(path)

    def test_fingerprint_normalizes_separators(self):
        assert spec_baseline.fingerprint("cross_reference", "a\\b", "x\\y") == \
               spec_baseline.fingerprint("cross_reference", "a/b", "x/y")
