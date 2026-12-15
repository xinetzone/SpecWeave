# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path

_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "spec-planning" / "suggest-spec-updates.py"
_spec = importlib.util.spec_from_file_location("suggest_spec_updates", SCRIPT)
mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mod)


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_find_related_specs_reuses_corpus_with_same_result(tmp_path):
    """共享语料与逐次加载必须给出完全一致的结果。"""
    _write(tmp_path / ".agents/standards/rules/mermaid.md", "# Mermaid\n使用 mermaid 图表\n")
    _write(
        tmp_path / "docs/tech/references/development-standards.md",
        "# 开发规范\nfrontmatter 与链接约定\n",
    )

    corpus = mod._load_spec_corpus(tmp_path)
    assert len(corpus) == 2

    got = mod.find_related_specs({"mermaid", "frontmatter"}, tmp_path, corpus)
    baseline = mod.find_related_specs({"mermaid", "frontmatter"}, tmp_path)

    assert got == baseline
    by_name = {Path(r["rel_path"]).name: r["matched_domains"] for r in got}
    assert set(by_name) == {"mermaid.md", "development-standards.md"}
    assert by_name["mermaid.md"] == {"mermaid"}
    assert by_name["development-standards.md"] == {"frontmatter"}


def test_find_related_specs_without_matching_keywords(tmp_path):
    _write(tmp_path / ".agents/standards/rules/a.md", "# A\n只是普通内容\n")
    corpus = mod._load_spec_corpus(tmp_path)
    assert mod.find_related_specs({"mermaid"}, tmp_path, corpus) == []


def test_missing_spec_dirs_yield_empty_corpus(tmp_path):
    assert mod._load_spec_corpus(tmp_path) == []


def test_scan_patterns_loads_corpus_once(tmp_path, monkeypatch):
    """整轮扫描只加载一次规范语料，避免逐模式重读文件。"""
    _write(tmp_path / "docs/retrospective/patterns/p1.md", "# 模式一\nfrontmatter 约定\n")
    _write(tmp_path / "docs/retrospective/patterns/p2.md", "# 模式二\n链接检查\n")
    _write(tmp_path / ".agents/standards/rules/a.md", "# A\nfrontmatter 与链接\n")

    calls = []
    original = mod._load_spec_corpus

    def counting(root):
        calls.append(root)
        return original(root)

    monkeypatch.setattr(mod, "_load_spec_corpus", counting)

    result = mod.scan_patterns(tmp_path, since_date="2000-01-01")

    assert len(result) == 2
    assert len(calls) == 1
