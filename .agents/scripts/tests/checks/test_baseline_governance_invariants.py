"""四份活跃门禁基线台账的治理不变式与只减不增棘轮测试（OPT-09）。

背景（2026-12-08 全面复盘 I-2）：
仓库现有 4 份活跃存量基线（mermaid 5,180 / spec 1,656 / link 904 / filename 189，
合计 7,929 条），分散在 2 个目录、使用 3 套 Schema。本契约在不重写各门禁解析器的前提下，
从治理层锁死四条不变式：
1. 四份基线文件存在且 JSON 可解析；
2. 单调递减棘轮上限（ratchet ceiling）：允许随时压降存量，禁止未经评审静默膨胀；
3. link / spec 基线每条均带合法 ISO 日期 `since` 与 `review_by`（且 `review_by >= since`）；
4. 台账内无重复指纹或重复路径，防止基线腐化。
"""
import json
from datetime import date
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parents[2]
_REPO_ROOT = _SCRIPTS_DIR.parents[1]

# 2026-12-08 锁定的存量棘轮上限（只允许随清理下调，禁止静默上涨）
BASELINE_CEILINGS = {
    "link": (".agents/config/link-baseline.json", 904),
    "spec": (".agents/config/spec-baseline.json", 1656),
    "filename": (".agents/scripts/data/filename-baseline.json", 189),
    "mermaid": (".agents/scripts/data/mermaid-baseline.json", 5180),
}


def validate_ratchet(name: str, actual: int, ceiling: int) -> list[str]:
    """棘轮断言：actual 超过 ceiling 即返回错误列表。"""
    if actual > ceiling:
        return [
            f"{name} 基线膨胀: 当前 {actual} 条 > 棘轮上限 {ceiling} 条；"
            "新增违规应修复而非静默入账"
        ]
    return []


def validate_entry_dates(entries: list[dict], baseline_name: str) -> list[str]:
    """校验每条 entry 的 since / review_by 为合法 ISO 日期且 review_by >= since。"""
    errors: list[str] = []
    for idx, entry in enumerate(entries):
        since_raw = entry.get("since")
        review_raw = entry.get("review_by")
        if not isinstance(since_raw, str) or not isinstance(review_raw, str):
            errors.append(f"{baseline_name}[{idx}] 缺少字符串型 since/review_by")
            continue
        try:
            since_d = date.fromisoformat(since_raw)
            review_d = date.fromisoformat(review_raw)
        except ValueError as exc:
            errors.append(f"{baseline_name}[{idx}] 日期格式非法: {exc}")
            continue
        if review_d < since_d:
            errors.append(
                f"{baseline_name}[{idx}] review_by({review_raw}) 早于 since({since_raw})"
            )
    return errors


def _load_json(rel_path: str) -> dict:
    p = _REPO_ROOT / rel_path
    assert p.is_file(), f"基线文件不存在: {rel_path}"
    data = json.loads(p.read_text(encoding="utf-8"))
    assert isinstance(data, dict), f"基线顶层必须为 JSON 对象: {rel_path}"
    return data


def test_all_four_baselines_respect_ratchet_ceilings():
    """正向：四份活跃基线条目数均不得突破 2026-12-08 棘轮上限。"""
    link_data = _load_json(BASELINE_CEILINGS["link"][0])
    spec_data = _load_json(BASELINE_CEILINGS["spec"][0])
    filename_data = _load_json(BASELINE_CEILINGS["filename"][0])
    mermaid_data = _load_json(BASELINE_CEILINGS["mermaid"][0])

    counts = {
        "link": len(link_data.get("entries", [])),
        "spec": len(spec_data.get("entries", [])),
        "filename": sum(len(g.get("paths", [])) for g in filename_data.get("groups", [])),
        "mermaid": len(mermaid_data.get("findings", [])),
    }

    violations: list[str] = []
    for name, (_, ceiling) in BASELINE_CEILINGS.items():
        violations.extend(validate_ratchet(name, counts[name], ceiling))
    assert not violations, "\n".join(violations)


def test_link_and_spec_baselines_have_valid_review_dates_and_unique_keys():
    """正向：link 与 spec 基线日期合法且无重复指纹。"""
    link_entries = _load_json(BASELINE_CEILINGS["link"][0]).get("entries", [])
    spec_entries = _load_json(BASELINE_CEILINGS["spec"][0]).get("entries", [])

    date_errors = (
        validate_entry_dates(link_entries, "link-baseline")
        + validate_entry_dates(spec_entries, "spec-baseline")
    )
    assert not date_errors, "\n".join(date_errors[:10])

    link_keys = [(e.get("kind"), e.get("source"), e.get("target")) for e in link_entries]
    assert len(link_keys) == len(set(link_keys)), "link-baseline 存在重复指纹"

    spec_keys = [(e.get("kind"), e.get("spec_dir"), e.get("target")) for e in spec_entries]
    assert len(spec_keys) == len(set(spec_keys)), "spec-baseline 存在重复指纹"


def test_filename_baseline_has_no_duplicate_paths():
    """正向：filename-baseline 跨分组无重复路径。"""
    groups = _load_json(BASELINE_CEILINGS["filename"][0]).get("groups", [])
    all_paths = [p for g in groups for p in g.get("paths", [])]
    assert len(all_paths) == len(set(all_paths)), "filename-baseline 存在重复路径"


def test_ratchet_and_date_validators_reject_regressions():
    """负向：棘轮超限、非法日期与 review_by 早于 since 必须全部被拦截。"""
    assert validate_ratchet("link", 905, 904), "超出棘轮上限未被拦截"
    assert not validate_ratchet("link", 900, 904), "低于上限时不应误报"

    bad_entries = [
        {"since": "2026-12-08", "review_by": "not-a-date"},
        {"since": "2026-12-08", "review_by": "2026-11-01"},
        {"since": "2026-12-08"},
    ]
    errs = validate_entry_dates(bad_entries, "synthetic")
    assert len(errs) == 3, f"期望 3 条日期错误，实得 {errs}"
