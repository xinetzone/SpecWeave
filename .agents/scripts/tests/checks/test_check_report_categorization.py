"""check-report-categorization 四分组契约测试。"""
import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "retro-methodology" / "check-report-categorization.py"
spec = importlib.util.spec_from_file_location("check_report_categorization", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def make_reports(tmp_path, groups):
    reports = tmp_path / "reports"
    reports.mkdir()
    (reports / "index.md").write_text("# index\n", encoding="utf-8")
    (reports / "log.md").write_text("# log\n", encoding="utf-8")
    for group, categories in groups.items():
        for category in categories:
            d = reports / group / category
            d.mkdir(parents=True)
            (d / "index.md").write_text("# category\n", encoding="utf-8")
    return reports


def test_four_groups_and_meta_files_are_valid(tmp_path):
    reports = make_reports(tmp_path, mod.CATEGORY_GROUPS)
    known, violations = mod.scan_reports_dir(reports)
    assert set(known) == set(mod.CATEGORY_GROUPS)
    assert violations == []


def test_stray_root_report_is_violation(tmp_path):
    reports = make_reports(tmp_path, {"milestones": ["task-reports"]})
    (reports / "2026-12-04-stray.md").write_text("# stray\n", encoding="utf-8")
    _, violations = mod.scan_reports_dir(reports)
    assert any("2026-12-04-stray.md" in v for v in violations)


def test_category_under_wrong_group_is_violation(tmp_path):
    reports = make_reports(tmp_path, {"research": ["bug-fix"]})
    _, violations = mod.scan_reports_dir(reports)
    assert any("research/bug-fix" in v.replace("\\", "/") for v in violations)


def test_legacy_root_category_is_violation(tmp_path):
    reports = make_reports(tmp_path, {})
    (reports / "bug-fix").mkdir()
    _, violations = mod.scan_reports_dir(reports)
    assert any(v.endswith("bug-fix") for v in violations)
