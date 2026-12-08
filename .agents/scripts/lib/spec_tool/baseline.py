"""Spec 检查基线台账。

spec.md 常描述子项目或外部仓的内部结构（`api/index.py`、`tests/test_asgi.py`），
这些路径在本仓不存在、也不应在本仓存在；另有历史 spec 只保留了 spec.md/tasks.md。
把它们一律判为 error 会让门禁长期红着，从而失去信号价值。

本模块提供「存量入账、只报新增」的台账能力，判据纪律：

1. **只降级 severity，不伪造 passed**：命中基线的项从 error 降为 warning，
   仍出现在报告里，不伪装成通过。
2. **不留 unclassified**：每条必须带 reason，且 reason 必须在 REASON_ENUM 内。
3. **带复审期**：每条必须有 since + review_by，防止台账变成永久垃圾桶。
4. **入账后必须探针反向自证**：注入一条不存在于基线的路径，门禁须精确报出且 EXIT=1。
"""

import json
from datetime import date, timedelta
from pathlib import Path

BASELINE_VERSION = 1
BASELINE_RELATIVE_PATH = ".agents/config/spec-baseline.json"
DEFAULT_REVIEW_DAYS = 90

KIND_MISSING_FILE = "missing_file"
KIND_CROSS_REFERENCE = "cross_reference"
KIND_DATA_CONSISTENCY = "data_consistency"
KIND_SCENARIO_STRUCTURE = "scenario_structure"
KIND_ENUM = (
    KIND_MISSING_FILE,
    KIND_CROSS_REFERENCE,
    KIND_DATA_CONSISTENCY,
    KIND_SCENARIO_STRUCTURE,
)

# missing_file 的 reason：缺的是哪个文件由 target 字段承载
REASON_MISSING_FILE = "legacy-spec-incomplete"
# cross_reference 的 reason
REASON_SUBDIR_PATH = "subproject-path"
REASON_EXTERNAL_REPO = "external-repo-path"
REASON_PLANNED_PATH = "planned-not-created"
# data_consistency 的 reason
REASON_DATA_WEAK_MATCH = "data-consistency-weak-match"
# scenario_structure 的 reason
REASON_SCENARIO_LEGACY = "scenario-structure-legacy"
REASON_ENUM = (
    REASON_MISSING_FILE,
    REASON_SUBDIR_PATH,
    REASON_EXTERNAL_REPO,
    REASON_PLANNED_PATH,
    REASON_DATA_WEAK_MATCH,
    REASON_SCENARIO_LEGACY,
)


class BaselineError(ValueError):
    """基线文件结构非法。"""


def default_review_by(since: str, days: int = DEFAULT_REVIEW_DAYS) -> str:
    """按入账日期推算复审期限。"""
    return (date.fromisoformat(since) + timedelta(days=days)).isoformat()


def fingerprint(kind: str, spec_dir: str, target: str) -> tuple[str, str, str]:
    """基线条目的唯一键。spec_dir 与 target 统一用 posix 形式，避免 Windows 分隔符漂移。"""
    return (kind, spec_dir.replace("\\", "/"), target.replace("\\", "/"))


def load_baseline(path: Path) -> set[tuple[str, str, str]]:
    """读取基线，返回指纹集合。文件不存在视为空基线。"""
    if not path.exists():
        return set()
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise BaselineError(f"基线文件不是合法 JSON: {path} ({exc})") from exc

    if not isinstance(raw, dict):
        raise BaselineError(f"基线文件顶层必须是对象: {path}")
    entries = raw.get("entries")
    if not isinstance(entries, list):
        raise BaselineError(f"基线文件缺少 entries 数组: {path}")

    fingerprints: set[tuple[str, str, str]] = set()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise BaselineError(f"entries[{index}] 必须是对象")
        for field in ("kind", "spec_dir", "target", "since", "reason", "review_by"):
            value = entry.get(field)
            if not isinstance(value, str) or not value.strip():
                raise BaselineError(f"entries[{index}] 缺少非空字段 {field}")
        if entry["kind"] not in KIND_ENUM:
            raise BaselineError(f"entries[{index}] kind 非法: {entry['kind']}")
        if entry["reason"] not in REASON_ENUM:
            raise BaselineError(f"entries[{index}] reason 非法: {entry['reason']}")
        fingerprints.add(fingerprint(entry["kind"], entry["spec_dir"], entry["target"]))
    return fingerprints


def save_baseline(path: Path, entries: list[dict], generated_at: str) -> None:
    """写入基线。entries 须已按 (kind, spec_dir, target) 排序，便于 diff 稳定。"""
    payload = {
        "version": BASELINE_VERSION,
        "generated_at": generated_at,
        "entries": entries,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def build_entry(
    kind: str,
    spec_dir: str,
    target: str,
    reason: str,
    since: str,
) -> dict:
    """构造单条基线记录。"""
    if kind not in KIND_ENUM:
        raise BaselineError(f"kind 非法: {kind}")
    if reason not in REASON_ENUM:
        raise BaselineError(f"reason 非法: {reason}")
    return {
        "kind": kind,
        "spec_dir": spec_dir.replace("\\", "/"),
        "target": target.replace("\\", "/"),
        "since": since,
        "reason": reason,
        "review_by": default_review_by(since),
    }
