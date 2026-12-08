"""spec-tool check --summary-only 契约测试。

验证多 spec 目录扫描在 --summary-only 模式下：
1. 正向（真实仓库）：--baseline --summary-only 返回 0 且输出收敛至 20 行以内（防 3 万行刷屏）。
2. 负向（合成夹具）：存在失败 spec 时返回 1、打印失败目录报错、静默通过目录详报。
3. 基线降级（合成夹具）：缺失文件全部在基线台账时返回 0 并准确统计基线降级数。
"""
import argparse
import json
import sys
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parents[2]
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))
if str(_SCRIPTS_DIR / "lib") not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR / "lib"))

from lib.spec_tool.check_cmd import cmd_check

_REPO_ROOT = _SCRIPTS_DIR.parents[1]


def _make_args(root: Path, *, baseline: bool = False, summary_only: bool = True) -> argparse.Namespace:
    return argparse.Namespace(
        path=root,
        spec_dir=None,
        json=False,
        match_threshold=2,
        meta_only=False,
        baseline=baseline,
        baseline_file=".agents/config/spec-baseline.json",
        summary_only=summary_only,
    )


def _create_valid_spec(spec_dir: Path) -> None:
    spec_dir.mkdir(parents=True, exist_ok=True)
    (spec_dir / "spec.md").write_text("# Spec\n\n## 需求\n- REQ-01 简洁输出\n", encoding="utf-8")
    (spec_dir / "tasks.md").write_text("# Tasks\n\n- [x] REQ-01 简洁输出\n", encoding="utf-8")
    (spec_dir / "review.md").write_text("# Review\n\n- [x] 验证通过\n", encoding="utf-8")


def test_real_repo_summary_only_is_compact_and_passes(capsys):
    """正向：真实仓库 --baseline --summary-only 返回 0 且输出 <= 20 行。"""
    rc = cmd_check(_make_args(_REPO_ROOT, baseline=True, summary_only=True))
    out = capsys.readouterr().out
    lines = out.strip().splitlines()
    assert rc == 0, f"期望 rc=0，实得 {rc}\n{out}"
    assert len(lines) <= 20, f"期望 <=20 行，实得 {len(lines)} 行"
    assert "Spec 一致性汇总:" in out
    assert "基线台账降级:" in out


def test_summary_only_reports_failure_and_hides_passing_detail(tmp_path: Path, capsys):
    """负向：1 通过 + 1 缺文件失败时返回 1，只输出失败目录与汇总。"""
    _create_valid_spec(tmp_path / ".trae/specs/theme-a/ok-spec")
    bad = tmp_path / ".trae/specs/theme-a/bad-spec"
    bad.mkdir(parents=True)
    (bad / "spec.md").write_text("# Bad\n", encoding="utf-8")

    rc = cmd_check(_make_args(tmp_path, baseline=False, summary_only=True))
    out = capsys.readouterr().out
    assert rc == 1
    assert "bad-spec" in out
    assert "ok-spec" not in out
    assert "通过 1 | 失败 1" in out


def test_summary_only_counts_baselined_missing_files_as_pass(tmp_path: Path, capsys):
    """基线降级：缺失文件均在基线台账时返回 0 并统计降级项数。"""
    _create_valid_spec(tmp_path / ".trae/specs/theme-a/ok-spec")
    bad = tmp_path / ".trae/specs/theme-a/legacy-spec"
    bad.mkdir(parents=True)
    (bad / "spec.md").write_text("# Legacy\n", encoding="utf-8")

    bl_path = tmp_path / ".agents/config/spec-baseline.json"
    bl_path.parent.mkdir(parents=True, exist_ok=True)
    bl_path.write_text(
        json.dumps({
            "version": 1,
            "generated_at": "2026-12-08",
            "entries": [
                {
                    "kind": "missing_file",
                    "spec_dir": ".trae/specs/theme-a/legacy-spec",
                    "target": "tasks.md",
                    "since": "2026-12-08",
                    "reason": "legacy-spec-incomplete",
                    "review_by": "2027-03-08",
                },
                {
                    "kind": "missing_file",
                    "spec_dir": ".trae/specs/theme-a/legacy-spec",
                    "target": "review.md",
                    "since": "2026-12-08",
                    "reason": "legacy-spec-incomplete",
                    "review_by": "2027-03-08",
                },
            ],
        }),
        encoding="utf-8",
    )

    rc = cmd_check(_make_args(tmp_path, baseline=True, summary_only=True))
    out = capsys.readouterr().out
    assert rc == 0
    assert "通过 2 | 失败 0 | 新增错误 0" in out
    assert "基线台账降级: 2 项" in out
