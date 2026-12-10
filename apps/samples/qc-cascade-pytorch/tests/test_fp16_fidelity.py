"""fp16 真实权重保真度模块的测试：路径解析、JS 散度、判定逻辑、无 CUDA 降级。"""

import pytest
import torch

from qc_cascade.fp16_fidelity import (
    _js_divergence,
    list_images,
    run,
    to_markdown,
    verdict,
)

HAS_CUDA = torch.cuda.is_available()


def _png(path, size=(32, 32)):
    from PIL import Image

    Image.new("RGB", size, (120, 130, 140)).save(path)
    return path


def test_list_images_accepts_dir_and_files(tmp_path):
    a = _png(tmp_path / "a.png")
    b = _png(tmp_path / "b.png")
    assert len(list_images([tmp_path])) == 2
    assert list_images([str(a)]) == [a]
    assert len(list_images([tmp_path, str(a)])) == 2  # 自动去重不保证，但不应报错


def test_list_images_rejects_unknown(tmp_path):
    f = tmp_path / "x.txt"
    f.write_text("not an image", encoding="utf-8")
    with pytest.raises(FileNotFoundError):
        list_images([f])
    with pytest.raises(FileNotFoundError):
        list_images([tmp_path / "empty_dir"])


def test_js_divergence_identity_and_bounds():
    p = torch.tensor([[0.7, 0.2, 0.1], [0.4, 0.4, 0.2]])
    assert _js_divergence(p, p) == pytest.approx(0.0, abs=1e-9)
    q = torch.tensor([[0.1, 0.2, 0.7], [0.2, 0.4, 0.4]])
    d = _js_divergence(p, q)
    assert 0.0 < d < 0.6932  # JS 上界 ln2


def _cls(**kw):
    base = {"top1_agreement": 1.0, "logits_relative_error": 1e-3}
    base.update(kw)
    return base


def _det(**kw):
    base = {"count_delta_max": 0}
    base.update(kw)
    return base


def test_verdict_safe_requires_all_three():
    assert verdict(_cls(), _det())["level"] == "safe"
    # logits 误差超标 → 不再 safe
    assert verdict(_cls(logits_relative_error=2e-2), _det())["level"] == "conditional"
    # 检出数变化 → 不再 safe
    assert verdict(_cls(), _det(count_delta_max=1))["level"] == "conditional"


def test_verdict_conditional_and_unsafe_bands():
    assert verdict(_cls(top1_agreement=0.97), _det())["level"] == "conditional"
    assert verdict(_cls(top1_agreement=0.90), _det())["level"] == "unsafe"


def test_run_degrades_without_cuda(tmp_path):
    if HAS_CUDA:
        pytest.skip("本机有 CUDA，走真实测量路径")
    img = _png(tmp_path / "a.png")
    payload = run([img])
    assert payload["error"]
    assert "CUDA 不可用" in to_markdown(payload)


def test_markdown_reports_flip_and_fragility():
    payload = {
        "generated_at": "2026-12-10T00:00:00+00:00",
        "machine": {"gpu": "RTX Test", "capability": "12.0", "torch": "2.15.0+cu134",
                    "cuda": "13.4"},
        "images_used": ["a.png"],
        "classifier": {"model": "m", "images": 32, "top1_agreement": 0.9688,
                       "top5_overlap": 0.975, "logits_relative_error": 0.010856,
                       "js_divergence": 0.00017, "max_prob_delta": 0.025153,
                       "confident_samples": "27/32", "top1_fp32": [1], "top1_fp16": [2],
                       "flipped_indices": [11], "flipped_margins": [0.0538],
                       "margin_p50": 0.8663},
        "detector": {"model": "d", "images": 32, "score_threshold": 0.5,
                     "detections_fp32": [19], "detections_fp16": [18],
                     "count_delta_max": 1, "count_delta_total": 1, "matched_pairs": 53,
                     "mean_iou_of_matched": 0.995, "label_agreement": 1.0,
                     "max_score_delta": 0.030708, "fragile_boxes_at_threshold": 4,
                     "fragile_band": 0.030708},
        "verdict": verdict(_cls(top1_agreement=0.9688, logits_relative_error=0.010856),
                           _det(count_delta_max=1)),
        "criteria": {},
    }
    text = to_markdown(payload)
    assert "96.88%" in text
    assert "[11]" in text
    assert "0.030708" in text
    assert "conditional" in text
    assert "易翻转框数" in text
