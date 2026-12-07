"""filename 门禁存量基线契约测试。

验收三条，缺一不可：
1. 正向——当前仓库在基线之外零违规（新增违规即失败）。
2. 基线不得腐化——基线条目必须**仍是被检出的违规**，且必须是已跟踪文件。
   只测第 1 条时，基线可以无限膨胀成放行清单而无人察觉。
3. 负向——基线外的违规必须报出、基线内的违规必须放行、基线损坏必须降级为更严。

为什么仓库级断言走 `git ls-files` 而非门禁自身的扫描：
门禁默认也只扫已跟踪文件（见 `filename._get_tracked`），但断言独立复算一遍更可信——
若门禁的扫描范围被改回工作树全扫，本测试仍按「仓库里提交了什么」下判，不会跟着漂移。
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parents[2]
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))
sys.path.insert(0, str(_SCRIPTS_DIR / "lib"))

from lib.checks import filename as gate

_REPO_ROOT = _SCRIPTS_DIR.parents[1]


def _tracked_files() -> list[Path]:
    out = subprocess.run(
        ["git", "ls-files", "-z"], cwd=str(_REPO_ROOT), capture_output=True,
    )
    return [_REPO_ROOT / p for p in out.stdout.decode("utf-8").split("\0") if p]


def _tracked_violations() -> dict[str, str]:
    """已跟踪文件中被门禁判为违规的条目 → 仓库相对路径（POSIX）。"""
    res: dict[str, str] = {}
    for fp in _tracked_files():
        if fp.name in gate.EXCLUDED_FILES:
            continue
        if any(ex in fp.parts for ex in gate.EXCLUDED_DIRS):
            continue
        ok, msg = gate._is_valid(fp.name, fp.suffix)
        if not ok:
            res[fp.relative_to(_REPO_ROOT).as_posix()] = msg
    return res


def _ns(baseline: Path | None, no_baseline: bool = False, worktree: bool = False) -> argparse.Namespace:
    return argparse.Namespace(
        directory=None, staged=False, fix=False,
        baseline=str(baseline) if baseline else None,
        no_baseline=no_baseline,
        worktree=worktree,
    )


def _write_baseline(path: Path, groups: list[dict]) -> Path:
    path.write_text(
        json.dumps({"version": 1, "groups": groups}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return path


# ---------------------------------------------------------------------------
# 1. 正向：基线之外零违规
# ---------------------------------------------------------------------------

def test_no_new_violations_beyond_baseline():
    """当前仓库在基线之外必须零违规——新增违规文件名即失败。"""
    baseline = gate.load_baseline()
    actual = _tracked_violations()
    new = sorted(set(actual) - baseline)
    assert not new, f"引入新的文件名违规（未登记基线）: {new[:20]}"


# ---------------------------------------------------------------------------
# 2. 基线不得腐化
# ---------------------------------------------------------------------------

def test_baseline_entries_still_violating():
    """基线条目必须仍是被检出的违规——否则基线会静默膨胀成放行清单。"""
    baseline = gate.load_baseline()
    actual = _tracked_violations()
    stale = sorted(baseline - set(actual))
    assert not stale, (
        f"基线条目已不再违规（应从基线移除）: {stale[:20]}"
    )


def test_baseline_paths_are_tracked_and_normalized():
    """基线只登记已跟踪文件，且用 POSIX 分隔符——否则跨平台匹配会静默失效。"""
    baseline = gate.load_baseline()
    tracked = {p.relative_to(_REPO_ROOT).as_posix() for p in _tracked_files()}
    untracked = sorted(baseline - tracked)
    assert not untracked, f"基线含未跟踪路径（CI 不会有这些文件）: {untracked[:20]}"
    bad = sorted(p for p in baseline if "\\" in p or p.startswith("./"))
    assert not bad, f"基线路径未归一为 POSIX 相对路径: {bad[:20]}"


def test_baseline_groups_carry_reason():
    """每个基线分组必须带 reason——无理由的豁免等于永久放行。"""
    raw = json.loads(gate.BASELINE_FILE.read_text(encoding="utf-8"))
    assert raw.get("version") == 1, "基线缺 version 字段"
    groups = raw.get("groups")
    assert isinstance(groups, list) and groups, "基线 groups 为空或格式非法"
    for g in groups:
        assert isinstance(g, dict), f"分组格式非法: {g!r}"
        reason = g.get("reason", "")
        assert isinstance(reason, str) and len(reason.strip()) >= 10, (
            f"分组缺可审计的 reason: {g.get('paths', [])[:3]}"
        )
        assert isinstance(g.get("paths"), list) and g["paths"], "分组 paths 为空"


# ---------------------------------------------------------------------------
# 3. 负向：报出 / 放行 / 降级
# ---------------------------------------------------------------------------

def test_new_violation_outside_baseline_is_reported(tmp_path):
    """基线之外的违规必须报出（退出码 1）。"""
    (tmp_path / "中文名.md").write_text("x", encoding="utf-8")
    bl = _write_baseline(tmp_path / "bl.json", [])
    assert gate.run(tmp_path, _ns(bl)) == 1, "基线外的违规被漏报"


def test_baseline_covered_violation_is_allowed(tmp_path):
    """基线内的违规必须放行（退出码 0），且仍不得污染白名单。"""
    (tmp_path / "中文名.md").write_text("x", encoding="utf-8")
    bl = _write_baseline(tmp_path / "bl.json", [
        {"reason": "测试用：登记一条存量违规", "paths": ["中文名.md"]},
    ])
    assert gate.run(tmp_path, _ns(bl)) == 0, "基线内的违规被误报"
    # 白名单不得被基线污染：.md 之外的新违规仍须报出
    (tmp_path / "另一个中文.md").write_text("x", encoding="utf-8")
    assert gate.run(tmp_path, _ns(bl)) == 1, "基线外的第二个违规被漏报"


def test_no_baseline_flag_reports_everything(tmp_path):
    """`--no-baseline` 必须报告全部违规（审计用），不得受基线影响。"""
    (tmp_path / "中文名.md").write_text("x", encoding="utf-8")
    bl = _write_baseline(tmp_path / "bl.json", [
        {"reason": "测试用：登记一条存量违规", "paths": ["中文名.md"]},
    ])
    assert gate.run(tmp_path, _ns(bl, no_baseline=True)) == 1, "--no-baseline 未报告存量违规"


def test_untracked_file_not_scanned_by_default(tmp_path):
    """默认只扫已跟踪文件：未跟踪的本地产物不得报出。

    反面实证：改用工作树全扫时，本仓实测 42636 条违规中 42447 条是未跟踪产物
    （`docs/_build` 的 31807 个 Sphinx `.doctree`、`.cowork-temp/` 下的 dummy 构建），
    门禁会被淹没到无法使用。`--worktree` 保留全扫能力供审计。
    """
    subprocess.run(["git", "init", "-q"], cwd=str(tmp_path), check=True, capture_output=True)
    (tmp_path / "ok.md").write_text("x", encoding="utf-8")
    subprocess.run(["git", "add", "ok.md"], cwd=str(tmp_path), check=True, capture_output=True)
    (tmp_path / "中文产物.md").write_text("x", encoding="utf-8")  # 未跟踪
    bl = _write_baseline(tmp_path / "bl.json", [])
    assert gate.run(tmp_path, _ns(bl)) == 0, "未跟踪文件被默认扫描误报"
    assert gate.run(tmp_path, _ns(bl, worktree=True)) == 1, "--worktree 未扫到未跟踪文件"


def test_corrupt_baseline_degrades_to_strict(tmp_path):
    """基线损坏必须降级为「无基线」（更严），绝不能静默放行。"""
    (tmp_path / "中文名.md").write_text("x", encoding="utf-8")
    bad = tmp_path / "bl.json"
    bad.write_text("{ not json", encoding="utf-8")
    assert gate.run(tmp_path, _ns(bad)) == 1, "损坏的基线被当作空基线放行了违规"

    top = tmp_path / "bl2.json"
    top.write_text(json.dumps([1, 2, 3]), encoding="utf-8")  # 顶层非对象
    assert gate.run(tmp_path, _ns(top)) == 1, "格式非法的基线被当作空基线放行了违规"
