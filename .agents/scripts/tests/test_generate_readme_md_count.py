"""generate-readme 的子目录「文档数」口径：必须排除 README.md，与顶层文档索引表一致。

回归背景：顶层文档索引表一直排除 README（防自我引用行），但子目录计数用
`glob('*.md')` 把 README 也算进去，导致「N 篇文档」与点进去看到的条目数差 1。
该口径不一致从脚本搬迁重构（1b2bba75e）起就存在，2026-12-11 修正。
"""

import argparse
import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "docs-metadata" / "generate-readme.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("gen_readme_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_subdir_doc_count_excludes_readme(tmp_path):
    root = tmp_path
    docs = root / "docs"
    sub = docs / "reports"
    sub.mkdir(parents=True)
    (sub / "README.md").write_text("# reports\n", encoding="utf-8")
    (sub / "alpha.md").write_text("# alpha\n", encoding="utf-8")
    (sub / "beta.md").write_text("# beta\n", encoding="utf-8")
    (sub / "case-insensitive").mkdir()
    (sub / "case-insensitive" / "readme.md").write_text("# lower\n", encoding="utf-8")

    mod = _load_module()
    _docs, dir_entries = mod.scan_directory(docs, root)

    reports = next(d for d in dir_entries if d.dirname == "reports")
    # 2 篇真实文档 + 1 个大小写不同的 readme.md 目录（其 md 应计 0）
    assert reports.md_count == 2, f"子目录文档数应排除 README，实际 {reports.md_count}"


def test_top_level_doc_table_and_subdir_use_same_rule(tmp_path):
    root = tmp_path
    docs = root / "docs"
    docs.mkdir()
    (docs / "README.md").write_text("# docs\n", encoding="utf-8")
    (docs / "guide.md").write_text("# guide\n", encoding="utf-8")

    mod = _load_module()
    doc_entries, _dirs = mod.scan_directory(docs, root)

    # 顶层：只有 guide.md 进索引表，README 不进
    assert [d.filename for d in doc_entries] == ["guide.md"]


def test_check_stale_gate_detects_outdated_index(tmp_path):
    """--check-stale 门禁：索引与实际目录不符时退出非 0，相符时退出 0。"""
    root = tmp_path
    section = root / "docs" / "sec"
    section.mkdir(parents=True)
    (section / "a.md").write_text("# a\n", encoding="utf-8")

    mod = _load_module()
    ok, _msg = mod.generate_for_directory(section, root)
    assert ok

    args = argparse.Namespace(path=root, docs_root="docs")
    assert mod.cmd_check_stale(args) == 0, "刚生成的索引应判为最新"

    (section / "b.md").write_text("# b\n", encoding="utf-8")
    assert mod.cmd_check_stale(args) == 1, "新增文档后索引过期，门禁应失败"

