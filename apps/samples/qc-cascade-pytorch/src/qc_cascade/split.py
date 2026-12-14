"""训练/验证切分：切分口径的唯一定义，训练与评估必须共用同一份。"""

import numpy as np


def split_indices(n: int, val_ratio: float = 0.25, seed: int = 0) -> tuple[list[int], list[int]]:
    """按种子打乱后切分，返回 (train_idx, val_idx)。

    `n == 1` 或 `val_ratio == 0` 时验证集为空；`val_ratio > 0` 时至少保留 1 条。
    先打乱再切分，避免"按文件名排序取尾部"把同一批采集条件全塞进验证集。
    """
    if n <= 0:
        raise ValueError("n 必须为正数")
    if not 0.0 <= val_ratio < 1.0:
        raise ValueError("val_ratio 需在 [0, 1) 内")
    perm = np.random.default_rng(seed).permutation(n).tolist()
    if val_ratio == 0.0 or n == 1:
        return perm, []
    n_val = min(max(1, int(round(n * val_ratio))), n - 1)
    return perm[n_val:], perm[:n_val]
