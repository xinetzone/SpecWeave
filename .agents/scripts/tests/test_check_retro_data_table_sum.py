"""check-retro-data.py 表格合计检查：只对纯数字合计单元格做加总校验。

回归背景：`_check_table_sums` 曾用 `_parse_number` 从任意文本单元格提取首个数字，
导致「编号区间」（F-001–F-014 → 1）与「含义」（仅 S1 单源 → 1）等文本列被误判为
数字列并报「表格合计不一致」。修复后合计单元格必须是纯数字才参与校验。
"""

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "retro-methodology" / "check-retro-data.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("check_retro_data_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _validate(tmp_path, text):
    md = tmp_path / "report.md"
    md.write_text(text, encoding="utf-8")
    mod = _load_module()
    validator = mod.RetroDataValidator(project_root=tmp_path)
    return validator.validate_file(md)


def test_text_total_cells_not_treated_as_numeric(tmp_path):
    report = _validate(
        tmp_path,
        "# 报告\n\n"
        "| 类型 | 条数 | 编号区间 | 含义 |\n"
        "|---|---|---|---|\n"
        "| page_fact | 14 | F-001–F-014 | 约 9,432 字符 / S1 单源 |\n"
        "| author_claim | 30 | F-015–F-044 | 详见 S2 |\n"
        "| **合计** | **44** | | 仅 S1 单源 |\n",
    )
    assert report.passed, [i.message for i in report.errors]


def test_numeric_total_mismatch_still_detected(tmp_path):
    report = _validate(
        tmp_path,
        "# 报告\n\n"
        "| 类型 | 条数 | 含义 |\n"
        "|---|---|---|\n"
        "| a | 3 | x |\n"
        "| b | 4 | y |\n"
        "| **合计** | **10** | 仅 S1 单源 |\n",
    )
    assert not report.passed
    assert any("条数" in i.message and "分项之和=7" in i.message for i in report.errors)
