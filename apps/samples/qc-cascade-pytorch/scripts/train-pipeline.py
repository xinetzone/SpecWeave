#!/usr/bin/env python3
"""一条命令跑完：合成数据 → 训练检测段 → 训练分类段 → 真权重评估。

用法：
    python scripts/train-pipeline.py --quick
    python scripts/train-pipeline.py --epochs-det 8 --epochs-cls 6 --pretrained

说明：每一步都独立成可复跑的命令并原样打印，失败即停（不吞退出码）。
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"


def _resolve(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else (ROOT / path)


def run(step: str, cmd) -> None:
    printable = " ".join(str(part) for part in cmd)
    print(f"\n[pipeline] {step}\n[pipeline] $ {printable}")
    env = dict(os.environ)
    env["PYTHONPATH"] = str(SRC) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    proc = subprocess.run([str(part) for part in cmd], cwd=ROOT, env=env)
    if proc.returncode != 0:
        raise SystemExit(f"[pipeline] {step} 失败（exit={proc.returncode}）")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="训练 + 评估一条龙（合成数据可直接跑）")
    parser.add_argument("--data", default="data/synthetic")
    parser.add_argument("--artifacts", default="artifacts")
    parser.add_argument("--num-defect-classes", type=int, default=3)
    parser.add_argument("--train-images", type=int, default=32)
    parser.add_argument("--val-images", type=int, default=12)
    parser.add_argument("--width", type=int, default=320)
    parser.add_argument("--height", type=int, default=240)
    parser.add_argument("--epochs-det", type=int, default=8)
    parser.add_argument("--epochs-cls", type=int, default=6)
    parser.add_argument("--crop-size", type=int, default=224)
    parser.add_argument("--device", default="auto")
    parser.add_argument("--pretrained", action="store_true",
                        help="两段都用 ImageNet 预训练骨干（需联网或本地缓存）")
    parser.add_argument("--quick", action="store_true",
                        help="冒烟档：少量数据 + 2 epoch + 每 epoch 2 iter")
    parser.add_argument("--regenerate-data", action="store_true")
    parser.add_argument("--skip-data", action="store_true")
    args = parser.parse_args(argv)

    data = _resolve(args.data)
    artifacts = _resolve(args.artifacts)
    artifacts.mkdir(parents=True, exist_ok=True)

    train_images, val_images = args.train_images, args.val_images
    epochs_det, epochs_cls = args.epochs_det, args.epochs_cls
    crop_size, max_iters = args.crop_size, 0
    if args.quick:
        train_images, val_images = 8, 4
        epochs_det, epochs_cls = 2, 2
        crop_size, max_iters = 64, 2

    if not args.skip_data and (args.regenerate_data or not (data / "images").is_dir()):
        run("生成合成数据", [
            sys.executable, ROOT / "scripts" / "make-synthetic-data.py",
            "--out", data,
            "--train", train_images, "--val", val_images,
            "--width", args.width, "--height", args.height,
            "--num-classes", args.num_defect_classes,
            "--clean",
        ])

    detector = artifacts / "detector.pt"
    det_cmd = [
        sys.executable, "-m", "qc_cascade.train_det",
        "--images", data / "images", "--labels", data / "labels",
        "--out", detector,
        "--num-defect-classes", args.num_defect_classes,
        "--epochs", epochs_det,
        "--device", args.device,
        "--max-iters", max_iters,
    ]
    if args.pretrained:
        det_cmd.append("--pretrained-backbone")
    run("训练检测段", det_cmd)

    classifier = artifacts / "classifier.pt"
    cls_cmd = [
        sys.executable, "-m", "qc_cascade.train_cls",
        "--images", data / "images", "--labels", data / "labels",
        "--out", classifier,
        "--detector-weights", detector,
        "--num-defect-classes", args.num_defect_classes,
        "--epochs", epochs_cls,
        "--crop-size", crop_size,
        "--device", args.device,
        "--max-iters", max_iters,
    ]
    if args.pretrained:
        cls_cmd.append("--pretrained")
    run("训练分类段", cls_cmd)

    report_path = artifacts / "eval.json"
    run("真权重评估", [
        sys.executable, "-m", "qc_cascade.evaluate",
        "--images", data / "images", "--labels", data / "labels",
        "--detector-weights", detector,
        "--classifier-weights", classifier,
        "--out", report_path,
        "--device", args.device,
    ])

    report = json.loads(report_path.read_text(encoding="utf-8"))
    workpoint, metrics = report["workpoint"], report["metrics"]
    print("\n[pipeline] 完成")
    print(f"[pipeline] 工作点：τ_det={workpoint['tau_det']:.2f} "
          f"τ_cls={workpoint['tau_cls']:.2f}")
    print(f"[pipeline] 端到端：R_cascade={metrics['r_cascade']:.3f} "
          f"FPR={metrics['fpr']:.3f} 候选/图={metrics['cand_per_image']:.2f}")
    print(f"[pipeline] 权重：{detector} | {classifier}")
    print(f"[pipeline] 报告：{report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
