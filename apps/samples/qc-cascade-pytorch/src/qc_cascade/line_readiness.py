"""产线就绪判定：把 11~14 章的实测结论变成一条可执行的门禁。

它不跑推理，只读压测产物 + 部署配置，回答一个问题：
**按当前配置，能不能对客户承诺一个节拍（P99）？**

判定全部来自已实测的边界：
- 长跑判定必须 `stable`（14 章：单图 P95 离散度 182%，批处理 5.6%）；
- 承诺值取 P99 并乘缓冲系数（14 章：批处理 P99 67.2 ms ≈ P95 的 1.34 倍）；
- 候选数 ≤1000 且 NMS 在设备端（13 章：8400 候选设备端 3.67 ms vs 主机端 51.74 ms）；
- GPU 未锁频且走串行单图 → 不可承诺（14 章：dGPU 在间隙掉到 307 MHz）；
- 热降频 → 不可承诺（功耗墙稳压不算，见 14 章 F-066）。

退出码（可直接接 CI / 交接门禁）：
    0 = 可以承诺（commit_ok）
    2 = 需调整后重测（needs_adjust）
    3 = 不能承诺 / 数据不足（cannot_commit）
"""

import argparse
import json
import statistics
import subprocess
from datetime import UTC, datetime
from pathlib import Path

EXIT_OK = 0
EXIT_ADJUST = 2
EXIT_BLOCK = 3

# 14 章：承诺值缓冲系数
P95_BUFFER = 1.5
P99_BUFFER = 1.2
# 13 章：候选数上限（设备端 NMS 单次 6 ms 以上就没有节拍余量了）
CANDIDATE_CAP = 1000
# 14 章：跨窗离散度告警线
SPREAD_ALERT_PCT = 100.0


def load_long_run(path: str) -> dict:
    """读取 long_run 产物；结构不符时抛出 ValueError（不静默）。"""
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    for key in ("config", "windows", "telemetry", "verdict"):
        if key not in payload:
            raise ValueError(f"{path} 缺少字段 {key}（需 long_run 产物）")
    return payload


def summarize_long_run(payload: dict) -> dict:
    """从长跑产物提取承诺相关的统计量。"""
    p95 = [w["p95"] for w in payload["windows"]]
    p99 = [w["p99"] for w in payload["windows"]]
    verdict = payload["verdict"]
    spread = None
    if len(p95) >= 2:
        med = statistics.median(p95)
        if med:
            spread = round(100 * (max(p95) - min(p95)) / med, 1)
    return {
        "runner": payload["config"].get("runner", "?"),
        "engine": payload["config"].get("engine", "?"),
        "batch": payload["config"].get("batch", 1),
        "windows": len(p95),
        "p95_median_ms": round(statistics.median(p95), 3),
        "p95_max_ms": max(p95),
        "p99_max_ms": max(p99),
        "p95_spread_pct": spread,
        "verdict_level": verdict["level"],
        "thermal_throttle_samples": verdict.get("thermal_throttle_samples", 0),
        "power_cap_samples": verdict.get("power_cap_samples", 0),
        "drift_pct": verdict.get("drift_pct"),
    }


def clock_lock_state() -> dict:
    """探测是否锁频：`nvidia-smi -q -d CLOCK` 里出现 Applications Clocks 即视为已锁。

    不可用时返回 reason，不假设"没锁"以外的结论。
    """
    try:
        out = subprocess.run(["nvidia-smi", "-q", "-d", "CLOCK"],
                             capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError) as exc:
        return {"available": False, "locked": None,
                "reason": f"{type(exc).__name__}: {exc}"}
    if out.returncode != 0:
        return {"available": False, "locked": None, "reason": out.stderr.strip()[:200]}
    text = out.stdout
    locked = "Applications Clocks" in text or "APPLICATIONS CLOCKS" in text.upper()
    return {"available": True, "locked": locked, "reason": "nvidia-smi -q -d CLOCK 读取成功"}


def decide(*, runs: list, beat_budget_ms: float | None, cameras: int = 1,
           fps: float = 1.0, candidates: int = CANDIDATE_CAP,
           host_nms: bool = False, clock_locked: bool | None = None) -> dict:
    """核心判定：逐项检查 + 汇总结论。

    `beat_budget_ms` 是单帧预算；给 `cameras`/`fps` 时按吞吐折算成单帧预算。
    """
    checks = []

    def add(check_id: str, status: str, reason: str, fix: str = "") -> None:
        checks.append({"id": check_id, "status": status, "reason": reason, "fix": fix})

    if not runs:
        add("DATA", "block", "没有可用的长跑产物，无法判定承诺值",
            "先跑 python -m qc_cascade.long_run --minutes 10")
        return _wrap(checks, runs, None, None)

    summaries = [summarize_long_run(r) for r in runs]
    best = max(summaries, key=lambda s: s["batch"])  # 批处理的优先作为候选
    stable = [s for s in summaries if s["verdict_level"] == "stable"]

    # 1) 长跑判定
    if stable:
        add("LONG_RUN", "pass",
            f"{len(stable)}/{len(summaries)} 份长跑判定 stable（P95 中位 "
            f"{stable[0]['p95_median_ms']} ms、离散度 {stable[0]['p95_spread_pct']}%）")
    else:
        levels = ", ".join(f"{s['runner']}={s['verdict_level']}" for s in summaries)
        fix = ("改用批处理（--engine torch --batch 32）并重跑长跑：14 章实测串行单图离散度 182%、"
               "批处理 5.6%")
        add("LONG_RUN", "block", f"没有 stable 的长跑结果（{levels}）", fix)

    # 2) 离散度（只判选中的基准配置；其它配置的差只作参考，不该拦住已选方案）
    base = stable[0] if stable else best
    worst_spread = base["p95_spread_pct"] or 0
    if worst_spread > SPREAD_ALERT_PCT:
        add("SPREAD", "block", f"基准 `{base['runner']}` 跨窗 P95 离散度 {worst_spread}% > "
            f"{SPREAD_ALERT_PCT}%，抖动幅度超过任何优化收益",
            "锁频后重测，或改用批处理让功耗墙稳压")
    else:
        add("SPREAD", "pass", f"基准 `{base['runner']}` 跨窗 P95 离散度 {worst_spread}% "
            f"≤ {SPREAD_ALERT_PCT}%")

    # 3) 热降频（功耗墙稳压不算；同样只判基准配置）
    thermal = base["thermal_throttle_samples"]
    if thermal:
        add("THERMAL", "block", f"基准配置有 {thermal} 个采样点报告热降频/硬件降速",
            "降低环境温度或换散热方案后重测；功耗墙稳压型降频不计入此项")
    else:
        add("THERMAL", "pass", "基准配置无热降频/硬件降速采样点（功耗墙稳压单列，不算劣化）")

    # 4) 候选数与 NMS 位置
    if host_nms:
        add("NMS", "block", "NMS 放在主机端：13 章实测 8400 候选 51.74 ms（设备端 3.67 ms，14 倍）",
            "改用设备端 NMS（torchvision.ops.nms 直接在 CUDA 张量上做）")
    elif candidates > CANDIDATE_CAP:
        add("NMS", "adjust", f"候选数 {candidates} > 上限 {CANDIDATE_CAP}："
            f"设备端 NMS 会从 ~0.54 ms 升到 ~3.67 ms", f"预筛到 ≤{CANDIDATE_CAP} 候选后再 NMS")
    else:
        add("NMS", "pass", f"候选数 {candidates} ≤ {CANDIDATE_CAP} 且 NMS 在设备端")

    # 5) 锁频（只对串行单图强制）
    serial_only = all(s["batch"] == 1 for s in summaries)
    if serial_only and clock_locked is False:
        add("CLOCK", "block", "走串行单图且未锁频：dGPU 会在推理间隙掉到空闲频率（实测 307 MHz）",
            "nvidia-smi -lgc <min>,<max> 锁频（需管理员权限），或改用批处理")
    elif serial_only and clock_locked is None:
        add("CLOCK", "adjust", "走串行单图且锁频状态未知（nvidia-smi 不可用）",
            "在目标机上确认 -lgc 是否生效后再判定")
    else:
        add("CLOCK", "pass", "批处理路径由功耗墙稳压，不依赖锁频" if not serial_only
            else "已锁频")

    # 6) 承诺值 vs 节拍预算（base 已在上面选定）
    commit_p99 = round(base["p99_max_ms"] * P99_BUFFER, 1)
    commit_p95 = round(base["p95_median_ms"] * P95_BUFFER, 1)
    budget = beat_budget_ms
    if budget is None and cameras and fps:
        budget = round(1000.0 / (cameras * fps), 1)
    if budget is None:
        add("BUDGET", "adjust", f"未给节拍预算；当前配置的承诺值为 P99 {commit_p99} ms / "
            f"P95×1.5 {commit_p95} ms", "用 --beat-ms 或 --cameras/--fps 给出预算再判定")
    elif commit_p99 <= budget:
        add("BUDGET", "pass", f"承诺 P99 {commit_p99} ms ≤ 预算 {budget} ms"
            f"（P95×1.5 = {commit_p95} ms）")
    else:
        gap = round(commit_p99 - budget, 1)
        add("BUDGET", "adjust", f"承诺 P99 {commit_p99} ms 超预算 {budget} ms（差 {gap} ms）",
            "提高节拍预算、加相机侧队列吸收抖动，或换更强设备")

    return _wrap(checks, runs, base, commit_p99)


def _wrap(checks: list, runs: list, base: dict | None, commit_p99: float | None) -> dict:
    blocking = [c for c in checks if c["status"] == "block"]
    adjusting = [c for c in checks if c["status"] == "adjust"]
    if blocking:
        verdict = "cannot_commit"
    elif adjusting:
        verdict = "needs_adjust"
    else:
        verdict = "commit_ok"
    return {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "verdict": verdict,
        "checks": checks,
        "base_run": base,
        "commit_p99_ms": commit_p99,
        "blocking": [c["id"] for c in blocking],
        "adjusting": [c["id"] for c in adjusting],
        "inputs": {"runs": len(runs)},
    }


def to_markdown(payload: dict) -> str:
    icon = {"commit_ok": "✅", "needs_adjust": "⚠️", "cannot_commit": "❌"}
    head = {
        "commit_ok": "可以承诺节拍（按下方 P99 值）",
        "needs_adjust": "需调整后重测，暂不可承诺",
        "cannot_commit": "不能承诺：存在阻断项",
    }[payload["verdict"]]
    lines = [f"{icon.get(payload['verdict'], '❔')} **{head}**", ""]
    base = payload.get("base_run")
    if base:
        lines += [f"基准：`{base['runner']}` · 长跑 {base['windows']} 窗 · "
                  f"P95 中位 {base['p95_median_ms']} ms · P99 最大 {base['p99_max_ms']} ms · "
                  f"离散度 {base['p95_spread_pct']}% · 判定 {base['verdict_level']}", ""]
    lines += ["| 检查项 | 结论 | 依据 | 修复建议 |", "|---|---|---|---|"]
    mark = {"pass": "✅", "adjust": "⚠️", "block": "❌"}
    for c in payload["checks"]:
        lines.append(f"| {c['id']} | {mark[c['status']]} | {c['reason']} | {c['fix'] or '—'} |")
    if payload.get("commit_p99_ms"):
        lines += ["", f"**承诺值（P99 × {P99_BUFFER} 缓冲）：{payload['commit_p99_ms']} ms**"]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="产线就绪判定：能不能承诺节拍")
    parser.add_argument("--long-run", action="append", default=[],
                        help="long_run 产物 JSON，可重复传多份")
    parser.add_argument("--beat-ms", type=float, default=None, help="单帧预算（毫秒）")
    parser.add_argument("--cameras", type=int, default=1)
    parser.add_argument("--fps", type=float, default=0.0)
    parser.add_argument("--candidates", type=int, default=CANDIDATE_CAP)
    parser.add_argument("--host-nms", action="store_true", help="NMS 放在主机端（反模式）")
    parser.add_argument("--no-clock-probe", action="store_true", help="跳过 nvidia-smi 锁频探测")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args(argv)

    runs = []
    for path in args.long_run:
        try:
            runs.append(load_long_run(path))
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"❌ 读取 {path} 失败：{exc}")
            return EXIT_BLOCK

    lock = {"available": False, "locked": None, "reason": "已跳过"}
    if not args.no_clock_probe:
        lock = clock_lock_state()

    payload = decide(runs=runs, beat_budget_ms=args.beat_ms, cameras=args.cameras,
                     fps=args.fps, candidates=args.candidates, host_nms=args.host_nms,
                     clock_locked=lock.get("locked"))
    payload["clock_probe"] = lock

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(payload))
        if lock.get("available") is False:
            print(f"\n⚠️ 锁频探测不可用：{lock.get('reason')}")

    return {"commit_ok": EXIT_OK, "needs_adjust": EXIT_ADJUST,
            "cannot_commit": EXIT_BLOCK}[payload["verdict"]]


if __name__ == "__main__":
    raise SystemExit(main())
