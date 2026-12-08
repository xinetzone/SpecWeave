#!/usr/bin/env python3
"""声明式 CI/本地质量门禁统一执行器（读取 .agents/config/ci-gates.toml）。

用法示例:
  python .agents/scripts/git-repo/ci-runner.py --list --profile ci
  python .agents/scripts/git-repo/ci-runner.py --profile local --dry-run
  python .agents/scripts/git-repo/ci-runner.py --only spec-consistency,powershell-pipe-safety
  python .agents/scripts/git-repo/ci-runner.py --profile ci --json
"""

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import argparse
import json
import subprocess
import sys
import time
import tomllib
from pathlib import Path

from lib.cli import print_error, print_header, print_pass, print_summary, print_warn, setup_safe_output
from lib.project import resolve_project_root

DEFAULT_MANIFEST_REL = ".agents/config/ci-gates.toml"
VALID_PROFILES = ("ci", "local", "all")


def load_manifest(manifest_path: Path) -> list[dict]:
    """读取并校验声明式门禁清单，返回 gates 列表。"""
    if not manifest_path.is_file():
        raise FileNotFoundError(f"门禁清单不存在: {manifest_path}")
    data = tomllib.loads(manifest_path.read_text(encoding="utf-8"))
    gates = data.get("gates")
    if not isinstance(gates, list) or not gates:
        raise ValueError(f"门禁清单缺少非空 [[gates]] 数组: {manifest_path}")
    seen_ids: set[str] = set()
    for idx, gate in enumerate(gates):
        for req in ("id", "name", "script", "profiles", "blocking"):
            if req not in gate:
                raise ValueError(f"gates[{idx}] 缺少必填字段 {req}")
        gid = gate["id"]
        if gid in seen_ids:
            raise ValueError(f"gates[{idx}] 存在重复 id: {gid}")
        seen_ids.add(gid)
    return gates


def select_gates(
    gates: list[dict],
    *,
    profile: str = "local",
    only_ids: list[str] | None = None,
) -> list[dict]:
    """按 profile 与 --only 过滤待执行门禁。"""
    if only_ids:
        id_map = {g["id"]: g for g in gates}
        missing = [gid for gid in only_ids if gid not in id_map]
        if missing:
            raise ValueError(f"未知门禁 id: {', '.join(missing)}")
        return [id_map[gid] for gid in only_ids]
    if profile == "all":
        return list(gates)
    return [g for g in gates if profile in g.get("profiles", [])]


def validate_gate_scripts(gates: list[dict], repo_root: Path) -> list[str]:
    """校验清单中每项 script 均指向仓库内真实存在文件。"""
    missing: list[str] = []
    for gate in gates:
        script_path = repo_root / gate["script"]
        if not script_path.is_file():
            missing.append(f"{gate['id']}: {gate['script']}")
    return missing


def execute_gates(
    gates: list[dict],
    repo_root: Path,
    *,
    dry_run: bool = False,
) -> tuple[int, list[dict]]:
    """依次执行门禁并返回 (exit_code, results)。"""
    results: list[dict] = []
    exit_code = 0
    for gate in gates:
        cmd = [sys.executable, gate["script"], *gate.get("args", [])]
        if dry_run:
            results.append({
                "id": gate["id"],
                "name": gate["name"],
                "blocking": bool(gate["blocking"]),
                "status": "dry-run",
                "returncode": 0,
                "elapsed_s": 0.0,
                "cmd": cmd,
            })
            continue

        t0 = time.perf_counter()
        proc = subprocess.run(cmd, cwd=str(repo_root))
        dt = round(time.perf_counter() - t0, 2)
        if proc.returncode == 0:
            status = "pass"
        elif gate["blocking"]:
            status = "fail"
            exit_code = 1
        else:
            status = "warn"
        results.append({
            "id": gate["id"],
            "name": gate["name"],
            "blocking": bool(gate["blocking"]),
            "status": status,
            "returncode": proc.returncode,
            "elapsed_s": dt,
            "cmd": cmd,
        })
    return exit_code, results


def main(argv: list[str] | None = None) -> int:
    setup_safe_output()
    parser = argparse.ArgumentParser(description="声明式质量门禁统一执行器")
    parser.add_argument("--manifest", type=str, default=DEFAULT_MANIFEST_REL, help="门禁清单相对或绝对路径")
    parser.add_argument("--profile", choices=VALID_PROFILES, default="local", help="执行 profile（默认 local）")
    parser.add_argument("--only", type=str, default=None, help="仅执行指定 id（逗号分隔）")
    parser.add_argument("--list", action="store_true", dest="list_only", help="仅列出选定门禁，不执行")
    parser.add_argument("--dry-run", action="store_true", help="仅打印执行命令，不运行")
    parser.add_argument("--json", action="store_true", dest="json_output", help="以 JSON 格式输出摘要")
    args = parser.parse_args(argv)

    repo_root = resolve_project_root(__file__)
    manifest_path = Path(args.manifest)
    if not manifest_path.is_absolute():
        manifest_path = repo_root / manifest_path

    try:
        all_gates = load_manifest(manifest_path)
        only_ids = [x.strip() for x in args.only.split(",") if x.strip()] if args.only else None
        selected = select_gates(all_gates, profile=args.profile, only_ids=only_ids)
    except (FileNotFoundError, ValueError) as exc:
        print_error(str(exc))
        return 1

    if not selected:
        print_error(f"未匹配到任何门禁项（profile={args.profile}）")
        return 1

    missing = validate_gate_scripts(selected, repo_root)
    if missing:
        print_error(f"门禁清单包含不存在的脚本: {', '.join(missing)}")
        return 1

    if args.list_only:
        if args.json_output:
            print(json.dumps(selected, ensure_ascii=False, indent=2))
            return 0
        print_header(f"质量门禁清单（profile={args.profile}，共 {len(selected)} 项）")
        for idx, g in enumerate(selected, 1):
            mode = "BLOCK" if g["blocking"] else "WARN "
            print(f"  [{idx:02d}] [{mode}] {g['id']:24s} -> {g['script']} {' '.join(g.get('args', []))}")
        return 0

    exit_code, results = execute_gates(selected, repo_root, dry_run=args.dry_run)

    if args.json_output:
        print(json.dumps({"exit_code": exit_code, "results": results}, ensure_ascii=False, indent=2))
        return exit_code

    print_header(f"质量门禁执行结果（profile={args.profile}，共 {len(results)} 项）")
    passed = warned = failed = 0
    for r in results:
        if r["status"] in ("pass", "dry-run"):
            passed += 1
            suffix = f" ({r['elapsed_s']}s)" if r["status"] == "pass" else f" -> {' '.join(r['cmd'][1:])}"
            print_pass(f"{r['id']}{suffix}")
        elif r["status"] == "warn":
            warned += 1
            print_warn(f"{r['id']} rc={r['returncode']} ({r['elapsed_s']}s, non-blocking)")
        else:
            failed += 1
            print_error(f"{r['id']} rc={r['returncode']} ({r['elapsed_s']}s)")
    print_summary(passed, warned, failed)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
