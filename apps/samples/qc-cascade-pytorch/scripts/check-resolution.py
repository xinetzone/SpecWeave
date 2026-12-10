#!/usr/bin/env python3
"""产线一条命令：判断「能不能把输入降到 416」。

用法（不需要安装任何东西，脚本自己会把 src 加进路径）：
    python scripts/check-resolution.py --labels data/labels --images data/images
    python scripts/check-resolution.py --labels data/labels --src-size 1280x960 --imgsz 416 640
    python scripts/check-resolution.py --theory 1280x960 640x480

退出码（可直接用于 CI / 交接门禁）：
    0 = 小输入可用（adopt_small）
    2 = 小输入不可用，需保持大输入或换硬件（keep_large）
    3 = 输入数据有问题（找不到标签/图像、标签格式错）
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from qc_cascade.recall_cli import collect_boxes, stage1_report, theory_table  # noqa: E402
from qc_cascade.recall_experiment import (  # noqa: E402
    decide,
    resolvable_coverage,
    size_histogram,
)

EXIT_OK = 0
EXIT_BLOCK = 2
EXIT_BAD_INPUT = 3

# 09 章实测延迟，用于把结论直接翻译成部署建议
LATENCY_HINT = {
    "416": "15~17 ms（416 + int8 静态，09 章实测）",
    "640": "25~55 ms（640 + int8 静态，09 章实测）",
    "800": "未实测，预计 40~80 ms（int8）；亦或上 GPU",
}

ADVICE_HEADER = {
    "adopt_small": "✅ 可以降到小输入，按下方延迟档位选型",
    "keep_large": "⚠️ 不能降到小输入，保持大输入（或用 GPU 换回延迟预算）",
    "insufficient_resolution": "❌ 两个输入都覆盖不住，问题不在选哪个尺寸",
}


def build_report(boxes, imgsz_small: int, imgsz_large: int,
                 max_drop: float = 0.02) -> dict:
    hist = size_histogram(boxes)
    cov_small = resolvable_coverage(boxes, imgsz_small)
    cov_large = resolvable_coverage(boxes, imgsz_large)
    cov_640 = resolvable_coverage(boxes, 640)
    decision = decide({str(imgsz_small): cov_small, str(imgsz_large): cov_large},
                      max_drop=max_drop)

    if decision["verdict"] == "adopt_small":
        latency = LATENCY_HINT.get(str(imgsz_small), "未实测")
        next_step = (f"锁 {imgsz_small} + int8，端到端预计 21~23 ms；"
                     "仍建议用双分辨率实测召回做最终确认（阶段 2）")
    elif decision["verdict"] == "keep_large":
        latency = LATENCY_HINT.get(str(imgsz_large), "未实测")
        next_step = (f"保持 {imgsz_large} + int8；若节拍不达标，上 GPU 或对缺陷做切片推理")
    else:
        latency = LATENCY_HINT["800"]
        next_step = ("提高输入到 800 或换更高分辨率相机、加 P2 头（stride 4）、或切片推理；"
                     "若缺陷 <12 px，改走异常检测/分割路线")

    return {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "defects": hist["total"],
        "histogram": {k: v for k, v in hist.items() if k != "total"},
        "small_size": imgsz_small,
        "large_size": imgsz_large,
        "coverage": {str(imgsz_small): cov_small, str(imgsz_large): cov_large,
                     "640": cov_640},
        "decision": decision,
        "latency_hint": latency,
        "next_step": next_step,
    }


def render(report: dict, boxes, argv_paths: str) -> str:
    lines = [
        "# 输入分辨率决策报告",
        "",
        f"- 生成时间：{report['generated_at']}",
        f"- 数据来源：{argv_paths}",
        f"- 缺陷实例数：{report['defects']}",
        "",
    ]
    if report["defects"] == 0:
        lines += ["**没有读到任何缺陷标注，无法判定。**请确认标签目录里有非空 `*.txt`。", ""]
        return "\n".join(lines)

    lines += [f"## 结论：{ADVICE_HEADER[report['decision']['verdict']]}", ""]
    d = report["decision"]
    lines += [
        f"- {d['large_size']} 可表示覆盖率 **{d['large_ratio']:.1%}**，"
        f"{d['small_size']} 为 **{d['small_ratio']:.1%}**，下降 **{d['drop']:.1%}**"
        f"（阈值 {d['max_drop']:.0%}）",
        f"- 部署建议延迟档：{report['latency_hint']}",
        f"- 下一步：{report['next_step']}",
        "",
        stage1_report(boxes, [report["small_size"], report["large_size"]]),
        "",
        "## 说明",
        "",
        "本报告只回答「几何上能不能看见」，属于**必要条件**判断：可表示不等于一定能学到。",
        "锁死输入尺寸前，请再用同一验证集做双分辨率实测召回（阶段 2，`--recall` 模式）。",
        "",
    ]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="判断能否把检测输入降到小尺寸（产线一条命令）")
    parser.add_argument("--labels", help="YOLO 标签目录（*.txt）")
    parser.add_argument("--images", help="原图目录（读取真实尺寸，推荐）")
    parser.add_argument("--src-size", help="统一图像尺寸，如 1280x960（无 --images 时使用）")
    parser.add_argument("--imgsz", type=int, nargs=2, default=[416, 640],
                        metavar=("SMALL", "LARGE"), help="比较的输入尺寸（默认 416 640）")
    parser.add_argument("--max-drop", type=float, default=0.02,
                        help="可接受的可表示覆盖率下降（默认 0.02）")
    parser.add_argument("--theory", nargs="+", help="只打印理论表，如 1280x960 640x480")
    parser.add_argument("--out", default="resolution-report.md",
                        help="报告输出路径；用 - 表示只打印不写文件")
    parser.add_argument("--json", dest="json_out", help="额外输出机器可读 JSON 到该路径")
    args = parser.parse_args(argv)

    if args.theory:
        sizes = [tuple(int(v) for v in item.lower().split("x")) for item in args.theory]
        print(theory_table(sizes, [args.imgsz[0], args.imgsz[1], 800]))
        return EXIT_OK

    if not args.labels:
        parser.error("需要 --labels（或改用 --theory）")

    src_size = None
    if args.src_size:
        try:
            w, h = (int(v) for v in args.src_size.lower().split("x"))
        except ValueError:
            print(f"[错误] --src-size 格式应为 WxH，收到 {args.src_size}", file=sys.stderr)
            return EXIT_BAD_INPUT
        src_size = (w, h)

    try:
        boxes = collect_boxes(Path(args.labels), Path(args.images) if args.images else None,
                              src_size)
    except (FileNotFoundError, ValueError) as exc:
        print(f"[错误] 读取标注失败：{exc}", file=sys.stderr)
        return EXIT_BAD_INPUT

    if not boxes:
        print("[错误] 没有读到任何缺陷标注（标签文件为空？）", file=sys.stderr)
        return EXIT_BAD_INPUT

    report = build_report(boxes, args.imgsz[0], args.imgsz[1], args.max_drop)

    text = render(report, boxes, args.labels + (f" / {args.images}" if args.images else ""))
    print(text)
    if args.out and args.out != "-":
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"\n报告已写入：{args.out}")
    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"JSON 已写入：{args.json_out}")

    return EXIT_OK if report["decision"]["verdict"] == "adopt_small" else EXIT_BLOCK


if __name__ == "__main__":
    raise SystemExit(main())
