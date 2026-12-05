"""对抗审查运行报告的默认落点回归测试。"""

from datetime import datetime, timezone
from pathlib import Path

from lib import knowledge_adversarial


def test_report_dir_constant_defaults_to_project_temp_exports():
    """生产常量不得再指向 docs/retrospective/reports。"""
    expected = knowledge_adversarial.PROJECT_ROOT / ".temp" / "exports"
    assert knowledge_adversarial.REPORT_DIR == expected


def test_default_report_dir_is_dated_temp_exports(monkeypatch, tmp_path):
    """未显式传 output_dir 时，报告必须进入按 UTC 日期聚合的 .temp/exports。"""
    fixed_now = datetime(2026, 12, 5, 1, 2, 3, tzinfo=timezone.utc)

    class FixedDateTime(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed_now if tz is not None else fixed_now.replace(tzinfo=None)

    monkeypatch.setattr(knowledge_adversarial, "datetime", FixedDateTime)
    monkeypatch.setattr(
        knowledge_adversarial,
        "REPORT_DIR",
        tmp_path / ".temp" / "exports",
    )

    result = {
        "metadata": {
            "review_time": "2026-12-05T01:02:03Z",
            "total_scenarios": 0,
            "elapsed_seconds": 0,
            "profiles_used": [],
        },
        "stats": {"P0": 0, "P1": 0, "P2": 0, "total": 0},
        "vulnerabilities": [],
    }

    report_path = knowledge_adversarial.generate_review_report(result)

    expected_dir = Path(".temp") / "exports" / "20261205-adversarial-reviews"
    assert report_path == tmp_path / expected_dir / "adversarial-review-20261205T010203Z.md"
    assert report_path.is_file()
