"""合成数据脚本：能生成成对的 PNG + YOLO 标签 + 清单。"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("PIL")
pytest.importorskip("numpy")

ROOT = Path(__file__).resolve().parents[1]


def test_script_generates_dataset(tmp_path):
    out = tmp_path / "synthetic"
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "make-synthetic-data.py"),
         "--out", str(out), "--train", "2", "--val", "1",
         "--width", "96", "--height", "64", "--num-classes", "2"],
        capture_output=True, text=True,
    )
    assert proc.returncode == 0, proc.stderr
    images = sorted((out / "images").glob("*.png"))
    labels = sorted((out / "labels").glob("*.txt"))
    assert len(images) == len(labels) == 3
    manifest = json.loads((out / "dataset.json").read_text(encoding="utf-8"))
    assert manifest["splits"]["train"]["images"] == 2
    assert manifest["splits"]["val"]["images"] == 1
    for label in labels:
        for line in label.read_text(encoding="utf-8").splitlines():
            assert len(line.split()) == 5
