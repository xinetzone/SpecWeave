"""产线脚本 check-resolution.py 的端到端测试：退出码、报告内容、错误处理。"""

import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check-resolution.py"


def _make_dataset(tmp: Path, sizes_px: list[int], img=1280) -> Path:
    """造一个 YOLO 数据集，缺陷为正方形、短边=给定像素。"""
    labels = tmp / "labels"
    labels.mkdir(parents=True, exist_ok=True)
    for idx, size in enumerate(sizes_px):
        side = size / img
        (labels / f"img{idx:03d}.txt").write_text(
            f"0 0.5 0.5 {side:.6f} {side:.6f}\n", encoding="utf-8")
    return labels


def _run(args, cwd=None):
    return subprocess.run([sys.executable, str(SCRIPT)] + args, capture_output=True,
                          text=True, encoding="utf-8", cwd=cwd)


def test_exit_0_when_defects_are_large(tmp_path):
    labels = _make_dataset(tmp_path, [120, 140, 160])
    out = tmp_path / "report.md"
    proc = _run(["--labels", str(labels), "--src-size", "1280x1280",
                 "--out", str(out), "--json", str(tmp_path / "r.json")])
    assert proc.returncode == 0, proc.stderr
    assert "adopt_small" in proc.stdout or "✅" in proc.stdout
    report = out.read_text(encoding="utf-8")
    assert "输入分辨率决策报告" in report
    payload = json.loads((tmp_path / "r.json").read_text(encoding="utf-8"))
    assert payload["decision"]["verdict"] == "adopt_small"
    assert payload["defects"] == 3


def test_exit_2_when_small_defects_dominate(tmp_path):
    labels = _make_dataset(tmp_path, [30] * 9 + [200])
    proc = _run(["--labels", str(labels), "--src-size", "1280x1280", "--out", "-"])
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert "keep_large" in proc.stdout or "❌" in proc.stdout


def test_exit_3_when_labels_missing(tmp_path):
    proc = _run(["--labels", str(tmp_path / "nope"), "--src-size", "1280x1280", "--out", "-"])
    assert proc.returncode == 3
    assert "错误" in proc.stderr


def test_exit_3_when_labels_empty(tmp_path):
    labels = tmp_path / "labels"
    labels.mkdir()
    (labels / "a.txt").write_text("", encoding="utf-8")
    proc = _run(["--labels", str(labels), "--src-size", "1280x1280", "--out", "-"])
    assert proc.returncode == 3


def test_malformed_label_reports_error(tmp_path):
    labels = tmp_path / "labels"
    labels.mkdir()
    (labels / "bad.txt").write_text("0 0.5 0.5 0.2\n", encoding="utf-8")
    proc = _run(["--labels", str(labels), "--src-size", "1280x1280", "--out", "-"])
    assert proc.returncode == 3
    assert "5 个字段" in proc.stderr


def test_high_max_drop_cannot_unblock_low_absolute_coverage(tmp_path):
    # 4/5 缺陷在 640 可表示、在 416 不可表示 → 小输入绝对覆盖只剩 80%：
    # 即使把相对阈值放宽到 30%，也必须拒绝（绝对线优先，这是实测踩过的坑）
    labels = _make_dataset(tmp_path, [30, 200, 200, 200, 200])
    default = _run(["--labels", str(labels), "--src-size", "1280x1280", "--out", "-"])
    relaxed = _run(["--labels", str(labels), "--src-size", "1280x1280",
                    "--max-drop", "0.3", "--out", "-"])
    assert default.returncode == 2
    assert relaxed.returncode == 2
    assert "keep_large" in relaxed.stdout


def test_exit_2_and_explicit_verdict_when_no_size_can_see_defects(tmp_path):
    # 缺陷只有 20px：416（阈值 36.9）与 640（阈值 24）都看不见 → 不是"选哪个"的问题
    labels = _make_dataset(tmp_path, [20] * 5)
    proc = _run(["--labels", str(labels), "--src-size", "1280x1280", "--out", "-"])
    assert proc.returncode == 2
    assert "insufficient_resolution" in proc.stdout
    assert "问题不在选哪个尺寸" in proc.stdout


def test_theory_mode_needs_no_data(tmp_path):
    proc = _run(["--theory", "1280x960", "640x480"], cwd=tmp_path)
    assert proc.returncode == 0
    assert "最小可表示" in proc.stdout
    assert "36.9" in proc.stdout
