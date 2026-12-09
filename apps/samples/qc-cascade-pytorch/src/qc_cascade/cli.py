"""命令行冒烟演示：不下载任何权重，用桩模型验证级联数据流与标定流程。

用法：
    python -m qc_cascade.cli            # 默认：级联冒烟 + 联合标定演示
    python -m qc_cascade.cli --mode calibrate   # 仅跑标定（无需 torch）
"""

import argparse

import numpy as np

from .calibration import calibrate_joint, loss_surface


def _make_image(height=480, width=640):
    import torch

    torch.manual_seed(0)
    return torch.rand(3, height, width)


class _StubDetector:
    """返回固定框的桩检测器，用于验证裁剪与阈值链路。"""

    def eval(self):
        return self

    def __call__(self, images):
        import torch

        out = []
        for img in images:
            _, h, w = img.shape
            boxes = torch.tensor([
                [w * 0.10, h * 0.20, w * 0.22, h * 0.34],
                [w * 0.55, h * 0.60, w * 0.90, h * 0.68],   # 细长缺陷：验证 letterbox 不变形
                [w * 0.30, h * 0.05, w * 0.33, h * 0.09],
            ], dtype=torch.float32)
            scores = torch.tensor([0.91, 0.55, 0.08], dtype=torch.float32)
            out.append({"boxes": boxes, "scores": scores,
                        "labels": torch.ones(len(boxes), dtype=torch.long)})
        return out


class _StubClassifier:
    """按裁剪块亮度给出 logits 的桩分类器。"""

    def eval(self):
        return self

    def __call__(self, crops):
        import torch

        means = crops.mean(dim=(1, 2, 3), keepdim=False)  # (N,)
        logits = torch.stack([means * 4.0, (1.0 - means) * 4.0, torch.full_like(means, 0.5)], dim=-1)
        return logits


def run_cascade_demo() -> int:
    try:
        from .cascade import CascadeInference
    except ImportError:
        print("[skip] 未安装 torch，跳过级联冒烟；标定演示可用 --mode calibrate")
        return 0

    model = CascadeInference(_StubDetector(), _StubClassifier(), num_classes=3,
                             det_thr=0.15, cls_thr=0.5, topk=8, crop_size=64)
    results = model([_make_image()])[0]
    print(f"候选数（τ_det=0.15 后）: {len(results['boxes'])}")
    for box, ds, cs, cid, ok in zip(results["boxes"].tolist(), results["det_scores"].tolist(),
                                    results["cls_scores"].tolist(), results["cls_ids"].tolist(),
                                    results["accepted"].tolist()):
        flag = "拦截" if ok else "放行"
        print(f"  box={[round(v, 1) for v in box]} det={ds:.3f} cls={cs:.3f} ->{cid} {flag}")
    return 0


def run_calibrate_demo() -> int:
    rng = np.random.default_rng(7)
    n_gt, n_images = 100, 100
    det_scores, cls_probs, is_defect = [], [], []
    for i in range(n_images):
        for _ in range(int(rng.integers(1, 4))):
            is_def = bool(rng.random() < 0.35)
            score = float(rng.beta(5, 2) if is_def else rng.beta(2, 6))
            prob = float(rng.beta(6, 2) if is_def else rng.beta(2, 5))
            det_scores.append(score)
            cls_probs.append(prob)
            is_defect.append(is_def)

    best, rows = calibrate_joint(det_scores, cls_probs, is_defect, n_gt=n_gt,
                                 n_images=n_images, cost_fn=200.0, cost_fp=2.0)
    det_vals, cls_vals, surface = loss_surface(rows)
    print(f"网格规模: {surface.shape[0]} × {surface.shape[1]} = {len(rows)} 个工作点")
    print(f"最优工作点: τ_det={best.tau_det:.2f} τ_cls={best.tau_cls:.2f} "
          f"召回={best.recall:.3f} 漏检={best.fn} 过杀={best.fp} "
          f"候选/图={best.cand_per_image:.2f} 期望损失={best.loss:.0f}")
    per_det = {}
    for r in rows:
        cur = per_det.get(r.tau_det)
        if cur is None or r.loss < cur.loss:
            per_det[r.tau_det] = r
    print("检测阈值-最小损失曲线（抽样）:")
    for td in det_vals[::4]:
        r = per_det[td]
        print(f"  τ_det={td:.2f} -> 最优 τ_cls={r.tau_cls:.2f} loss={r.loss:.0f} "
              f"召回={r.recall:.3f} 候选/图={r.cand_per_image:.2f}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="qc-cascade 冒烟演示")
    parser.add_argument("--mode", choices=["cascade", "calibrate", "all"], default="all")
    args = parser.parse_args(argv)
    if args.mode in ("cascade", "all"):
        run_cascade_demo()
    if args.mode in ("calibrate", "all"):
        run_calibrate_demo()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
