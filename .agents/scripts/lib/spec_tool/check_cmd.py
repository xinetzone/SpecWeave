# 版本校验：相对导入共享库（depth=1）
from ..python310_version_check import enforce_python310

enforce_python310()

# 规范说明：三件套以 TRAE-spec-mode Skill 为唯一权威 —— spec.md + tasks.md + review.md。
# checklist.md 是已废止的历史命名（见 .constants.SPEC_TRIPLET_LEGACY_CHECKLIST），
# 仅作存量兼容：两者取先存在者，避免把已迁移到 review.md 的 spec 误判为缺文件。

import json
from pathlib import Path
from typing import Any

from lib.cli import print_warn, print_error, print_pass
from lib.project import resolve_project_root
from lib.spec import discover_spec_dirs
from lib.spec.parsers import parse_spec, parse_tasks, parse_checklist
from lib.spec.utils import detect_meta_document
from lib.spec.consistency_checkers import (
    check_requirement_task_coverage,
    check_scenario_checkpoint_coverage,
    check_data_consistency,
    check_cross_references,
    check_requirement_distinctness,
    check_requirement_clarity,
    check_scenario_executability,
)
from lib.spec.reporters import (
    generate_consistency_terminal_report,
    generate_consistency_json_report,
)
from .metadata_checker import scan_spec_metadata, format_terminal_report, check_spec_metadata
from .constants import SPEC_TRIPLET_LEGACY_CHECKLIST
from . import baseline as spec_baseline


def _resolve_checkpoint_file(spec_dir: Path) -> Path | None:
    """定位检查点文件：权威命名 review.md 优先，存量 checklist.md 兼容。

    返回 None 表示两者皆缺（真实缺失，由调用方报 missing）。
    """
    review_file = spec_dir / "review.md"
    if review_file.exists():
        return review_file
    legacy_file = spec_dir / SPEC_TRIPLET_LEGACY_CHECKLIST
    if legacy_file.exists():
        return legacy_file
    return None


def _spec_rel_dir(spec_dir: Path, project_root: Path) -> str:
    """spec 目录的仓库相对 posix 路径，作为基线指纹的一部分。"""
    try:
        return spec_dir.resolve().relative_to(project_root.resolve()).as_posix()
    except ValueError:
        return spec_dir.as_posix()


def _run_spec_checks(
    spec_dir: Path,
    project_root: Path,
    match_threshold: int = 1,
    baseline: set[tuple[str, str, str]] | None = None,
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "requirement_coverage": None,
        "scenario_coverage": None,
        "data_consistency": None,
        "cross_references": None,
        "requirement_distinctness": None,
        "requirement_clarity": None,
        "scenario_executability": None,
        "pass_count": 0,
        "warn_count": 0,
        "error_count": 0,
        "missing_files": [],
        "baselined": [],
    }

    spec_file = spec_dir / "spec.md"
    tasks_file = spec_dir / "tasks.md"
    checkpoint_file = _resolve_checkpoint_file(spec_dir)

    missing = []
    if not spec_file.exists():
        missing.append("spec.md")
    if not tasks_file.exists():
        missing.append("tasks.md")
    if checkpoint_file is None:
        missing.append("review.md")

    if missing:
        result["missing_files"] = missing
        result["error_count"] = 1
        # 基线命中只降级 severity：缺失项全部在账时 error 归零，但缺失事实仍进警告
        if baseline is not None:
            rel_dir = _spec_rel_dir(spec_dir, project_root)
            hits = [
                name for name in missing
                if spec_baseline.fingerprint(spec_baseline.KIND_MISSING_FILE, rel_dir, name) in baseline
            ]
            result["baselined"] = hits
            if len(hits) == len(missing):
                result["error_count"] = 0
                result["warn_count"] = len(missing)
        return result

    spec_data = parse_spec(spec_file)
    tasks_data = parse_tasks(tasks_file)
    checklist_data = parse_checklist(checkpoint_file)

    spec_text = spec_file.read_text(encoding="utf-8")
    is_meta, _ = detect_meta_document(spec_text)

    rc = check_requirement_task_coverage(spec_data["requirements"], tasks_data["tasks"], match_threshold=match_threshold)
    sc = check_scenario_checkpoint_coverage(spec_data["scenarios"], checklist_data["checkpoints"], match_threshold=match_threshold)
    dc = check_data_consistency(spec_data["data_refs"], tasks_data["stats"], checklist_data["stats"], is_meta=is_meta)
    cr = check_cross_references(spec_text, project_root, spec_dir)
    rd = check_requirement_distinctness(spec_data["requirements"])
    rcl = check_requirement_clarity(spec_data["requirements"])
    se = check_scenario_executability(spec_data["scenarios"], spec_text)

    # 基线过滤：命中的项从 error 降为 warning，仍保留在报告里（不伪装成通过）
    baselined_refs: list[str] = []
    baselined_data: list[str] = []
    baselined_scenarios: list[str] = []
    if baseline is not None:
        rel_dir = _spec_rel_dir(spec_dir, project_root)

        def _split(items, kind):
            new, hits = [], []
            for item in items:
                target = item["name"] if isinstance(item, dict) else item
                if spec_baseline.fingerprint(kind, rel_dir, target) in baseline:
                    hits.append(item)
                else:
                    new.append(item)
            return new, hits

        if cr["invalid"]:
            invalid_new, baselined_refs = _split(cr["invalid"], spec_baseline.KIND_CROSS_REFERENCE)
            cr = {**cr, "invalid": invalid_new, "baselined": baselined_refs}
        if dc["inconsistent"]:
            data_new, baselined_data = _split(dc["inconsistent"], spec_baseline.KIND_DATA_CONSISTENCY)
            dc = {**dc, "inconsistent": data_new}
        if se["missing_structure"]:
            se_new, baselined_scenarios = _split(se["missing_structure"], spec_baseline.KIND_SCENARIO_STRUCTURE)
            se = {**se, "missing_structure": se_new}

    baselined_total = len(baselined_refs) + len(baselined_data) + len(baselined_scenarios)
    result["baselined"] = baselined_refs + baselined_data + [
        s["name"] for s in baselined_scenarios if isinstance(s, dict)
    ]

    pass_c = len(rc["covered"]) + len(sc["covered"]) + len(dc["consistent"]) + len(cr["valid"])
    warn_c = (
        len(rc["uncovered"]) + len(sc["uncovered"]) + len(dc.get("warnings", []))
        + len(rd["duplicates"]) + len(rcl["repetitive"]) + baselined_total
    )
    err_c = len(dc["inconsistent"]) + len(cr["invalid"]) + len(se["missing_structure"])

    result.update({
        "requirement_coverage": rc,
        "scenario_coverage": sc,
        "data_consistency": dc,
        "cross_references": cr,
        "requirement_distinctness": rd,
        "requirement_clarity": rcl,
        "scenario_executability": se,
        "pass_count": pass_c,
        "warn_count": warn_c,
        "error_count": err_c,
    })
    return result


def _check_single(
    spec_dir: Path,
    project_root: Path,
    json_output: bool,
    match_threshold: int,
    baseline: set[tuple[str, str, str]] | None = None,
) -> int:
    result = _run_spec_checks(spec_dir, project_root, match_threshold, baseline)
    if result["missing_files"]:
        baselined = result.get("baselined") or []
        all_baselined = len(baselined) == len(result["missing_files"])
        if json_output:
            print(json.dumps({
                "spec_dir": str(spec_dir),
                "summary": {
                    "pass": 0,
                    "warning": len(result["missing_files"]) if all_baselined else 0,
                    "error": 0 if all_baselined else 1,
                },
                "checks": {},
                "error": f"缺少文件: {', '.join(result['missing_files'])}",
                "baselined": baselined,
            }, ensure_ascii=False, indent=2))
        elif all_baselined:
            print_warn(
                f"spec 目录 {spec_dir} 中缺少文件: {', '.join(result['missing_files'])}（已在基线台账）"
            )
        else:
            print_error(f"spec 目录 {spec_dir} 中缺少文件: {', '.join(result['missing_files'])}")
        return 0 if all_baselined else 1

    if json_output:
        print(generate_consistency_json_report(
            str(spec_dir),
            result["requirement_coverage"], result["scenario_coverage"],
            result["data_consistency"], result["cross_references"],
            result["requirement_distinctness"], result["requirement_clarity"],
            result["scenario_executability"],
            result["pass_count"], result["warn_count"], result["error_count"],
        ))
    else:
        generate_consistency_terminal_report(
            str(spec_dir),
            result["requirement_coverage"], result["scenario_coverage"],
            result["data_consistency"], result["cross_references"],
            result["requirement_distinctness"], result["requirement_clarity"],
            result["scenario_executability"],
        )
        baselined_refs = result.get("baselined") or []
        if baselined_refs:
            print_warn(f"  {len(baselined_refs)} 项已在基线台账（降级为警告）")
    return 0 if result["error_count"] == 0 else 1


def _load_baseline(args, root: Path) -> set[tuple[str, str, str]] | None:
    """按 --baseline 开关加载基线；未启用返回 None（不做任何降级）。"""
    if not getattr(args, "baseline", False):
        return None
    baseline_path = Path(getattr(args, "baseline_file", None) or spec_baseline.BASELINE_RELATIVE_PATH)
    if not baseline_path.is_absolute():
        baseline_path = root / baseline_path
    try:
        return spec_baseline.load_baseline(baseline_path)
    except spec_baseline.BaselineError as exc:
        print_error(f"基线台账非法: {exc}")
        raise


def cmd_check(args) -> int:
    root = args.path or resolve_project_root(__file__)
    meta_only = getattr(args, "meta_only", False)

    # === 模式 1：只检查元数据 ===
    if meta_only:
        return _cmd_meta_only(args, root)

    baseline = _load_baseline(args, root)

    # === 模式 2：原有一致性检查（未来可加上元数据检查作为前置）===
    if args.spec_dir:
        spec_dir = Path(args.spec_dir)
        if not spec_dir.is_absolute():
            spec_dir = root / args.spec_dir
        if not spec_dir.exists():
            print_error(f"spec 目录不存在: {spec_dir}")
            return 1
        return _check_single(spec_dir, root, args.json, args.match_threshold, baseline)

    spec_dirs = discover_spec_dirs(root)
    if not spec_dirs:
        print_warn("未找到任何 spec 目录")
        return 0

    exit_code = 0
    if args.json:
        reports = []
        for sd in spec_dirs:
            r = _run_spec_checks(sd, root, args.match_threshold, baseline)
            if r["missing_files"]:
                baselined = r.get("baselined") or []
                all_baselined = len(baselined) == len(r["missing_files"])
                reports.append({
                    "spec_dir": str(sd),
                    "summary": {
                        "pass": 0,
                        "warning": len(r["missing_files"]) if all_baselined else 0,
                        "error": 0 if all_baselined else 1,
                    },
                    "checks": {},
                    "error": f"缺少文件: {', '.join(r['missing_files'])}",
                    "baselined": baselined,
                })
                if not all_baselined:
                    exit_code = 1
                continue
            if r["error_count"] > 0:
                exit_code = 1
            reports.append(json.loads(generate_consistency_json_report(
                str(sd), r["requirement_coverage"], r["scenario_coverage"],
                r["data_consistency"], r["cross_references"],
                r["requirement_distinctness"], r["requirement_clarity"],
                r["scenario_executability"],
                r["pass_count"], r["warn_count"], r["error_count"],
            )))
        print(json.dumps(reports, ensure_ascii=False, indent=2))
    elif getattr(args, "summary_only", False):
        passed_specs = 0
        failed_specs = 0
        total_baselined = 0
        total_errors = 0
        for sd in spec_dirs:
            r = _run_spec_checks(sd, root, args.match_threshold, baseline)
            baselined = r.get("baselined") or []
            total_baselined += len(baselined)
            if r["missing_files"]:
                all_baselined = len(baselined) == len(r["missing_files"])
                if all_baselined:
                    passed_specs += 1
                    continue
                failed_specs += 1
                total_errors += len(r["missing_files"]) - len(baselined)
                exit_code = 1
                print_error(f"spec 目录 {sd} 中缺少文件: {', '.join(r['missing_files'])}")
                continue
            if r["error_count"] > 0:
                failed_specs += 1
                total_errors += r["error_count"]
                exit_code = 1
                generate_consistency_terminal_report(
                    str(sd),
                    r["requirement_coverage"], r["scenario_coverage"],
                    r["data_consistency"], r["cross_references"],
                    r["requirement_distinctness"], r["requirement_clarity"],
                    r["scenario_executability"],
                )
                print()
            else:
                passed_specs += 1

        print("=" * 60)
        print(
            f"Spec 一致性汇总: 共扫描 {len(spec_dirs)} 个目录 | "
            f"通过 {passed_specs} | 失败 {failed_specs} | 新增错误 {total_errors}"
        )
        if total_baselined:
            print_warn(f"基线台账降级: {total_baselined} 项（已入基线，不阻断）")
        if exit_code == 0:
            print_pass("所有 spec 目录均无新增一致性错误")
        print("=" * 60)
    else:
        for sd in spec_dirs:
            ec = _check_single(sd, root, False, args.match_threshold, baseline)
            if ec != 0:
                exit_code = 1
            print()
    return exit_code


def _cmd_meta_only(args, root: Path) -> int:
    """--meta-only 模式：仅检查元数据（frontmatter/status/三件套）。"""
    import json as _json  # 避免与外层 json 导入歧义
    from pathlib import Path as _Path

    # 优先使用用户指定的 spec 目录，否则默认 .trae/specs
    if args.spec_dir:
        spec_path = _Path(args.spec_dir)
        if not spec_path.is_absolute():
            spec_path = root / args.spec_dir
    else:
        spec_path = root / ".trae" / "specs"

    if not spec_path.exists():
        print_error(f"spec 目录不存在: {spec_path}")
        return 1

    # 如果指向单个 spec.md 文件，只检查它
    if spec_path.is_file() and spec_path.name == "spec.md":
        r = check_spec_metadata(spec_path, root)
        report = {
            "total": 1,
            "no_frontmatter": 0 if r["has_frontmatter"] else 1,
            "error_count": sum(1 for v in r["violations"] if v["severity"] == "error"),
            "warning_count": sum(1 for v in r["violations"] if v["severity"] == "warning"),
            "violations": r["violations"],
            "status_dist": {r["status"] or "(none)": 1},
        }
    else:
        report = scan_spec_metadata(spec_path, root)

    if args.json:
        print(_json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_terminal_report(report, spec_path))

    return 1 if report["error_count"] > 0 else 0

