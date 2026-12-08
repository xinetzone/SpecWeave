"""慢门禁性能优化的数学等价性与目录剪枝契约测试（OPT-08）。

验证两项优化在提速同时严格保持行为等价：
1. check-spec-duplication.py：Myers 位并行距离与字符多重集下界剪枝，
   对任意字符串对的 levenshtein / is_similar 结果与朴素 O(M*N) DP 完全一致。
2. check-pwsh7-compliance.py：os.walk 原地目录剪枝准确跳过非受管忽略目录
   （external/.chaos/_build/.venv-* 等）并保留有效受检 .ps1 文件。
"""
import importlib.util
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parents[2]


def _load_script(rel_path: str, mod_name: str):
    path = _SCRIPTS_DIR / rel_path
    spec = importlib.util.spec_from_file_location(mod_name, path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _naive_levenshtein(a: str, b: str) -> int:
    if len(a) < len(b):
        a, b = b, a
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            curr.append(min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = curr
    return prev[-1]


def test_myers_levenshtein_and_is_similar_match_naive_dp():
    mod = _load_script("spec-planning/check-spec-duplication.py", "check_spec_duplication_opt")
    samples = [
        "",
        "a",
        "ab",
        "ba",
        "kitten",
        "sitting",
        "standards-tools/spec-tool-fix",
        "standards-tools/spec-tool-fixes",
        "standards-tools/spec-loader-refactor",
        "retrospectives-insights/gate-20261207",
        "retrospectives-insights/gate-20261208",
        "docs-restructure/migrate-docs",
        "中文目录/复盘报告-20261208",
        "中文目录/复盘报告-20261207",
        "a" * 70,
        "a" * 68 + "bc",
    ]
    for a in samples:
        for b in samples:
            expected_dist = _naive_levenshtein(a, b)
            assert mod.levenshtein(a, b) == expected_dist, (a, b)
            max_len = max(len(a), len(b))
            expected_sim = True if a == b else (
                False if max_len == 0 else (expected_dist / max_len) <= mod.SIMILARITY_THRESHOLD
            )
            assert mod.is_similar(a, b) is expected_sim, (a, b)


def test_pwsh7_collect_ps1_files_prunes_ignored_dirs(tmp_path: Path):
    mod = _load_script("encoding-python/check-pwsh7-compliance.py", "check_pwsh7_opt")
    keep = tmp_path / "scripts" / "ok.ps1"
    keep.parent.mkdir(parents=True)
    keep.write_text("#Requires -Version 7.4\n", encoding="utf-8")

    ignored_paths = [
        tmp_path / "external" / "pkg" / "a.ps1",
        tmp_path / ".chaos" / "exp" / "b.ps1",
        tmp_path / "docs" / "_build" / "c.ps1",
        tmp_path / ".venv-support-agent" / "Scripts" / "Activate.ps1",
        tmp_path / "vendor" / "sub" / "d.ps1",
    ]
    for p in ignored_paths:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("Write-Host 'ignored'\n", encoding="utf-8")

    found = mod.collect_ps1_files(tmp_path)
    assert found == [keep]
