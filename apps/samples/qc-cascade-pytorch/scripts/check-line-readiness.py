#!/usr/bin/env python3
"""产线一条命令：判断「按当前配置能不能承诺节拍」。

读长跑压测产物（`python -m qc_cascade.long_run`）+ 部署配置，输出可承诺/需调整/不能承诺，
并给出具体修复项。判定阈值全部来自调研包 11~14 章的实测边界。

用法：
    # 有批处理长跑产物 + 明确的单帧预算
    python scripts/check-line-readiness.py \
        --long-run bench/results/20261210-long-run-torch-416x32.json --beat-ms 80

    # 按相机数与帧率折算预算（4 路 × 30 fps → 每帧 8.3 ms）
    python scripts/check-line-readiness.py --long-run ... --cameras 4 --fps 30

    # 交付评审时把反模式配置也一起判（NMS 在主机端、候选数没压）
    python scripts/check-line-readiness.py --long-run ... --host-nms --candidates 8400

退出码（可直接用于 CI / 交接门禁）：
    0 = 可以承诺节拍
    2 = 需调整后重测（有可修复项）
    3 = 不能承诺（有阻断项）或产物读取失败
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from qc_cascade.line_readiness import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
