"""int8 试点测试：导出/量化链路与保真度指标（onnxruntime 缺失时整组跳过）。"""

import numpy as np
import pytest

torch = pytest.importorskip("torch")
ort = pytest.importorskip("onnxruntime")

from qc_cascade.quantize import (  # noqa: E402
    ArrayCalibrationReader,
    export_classifier,
    fidelity_report,
    make_session,
    quantize_dynamic_int8,
    run_onnx,
)


class TinyClassifier(torch.nn.Module):
    """极小的可导出分类器：绕开 torchvision 依赖，保持测试秒级。

    必须是 nn.Module——ONNX 导出器会对模型调用 `modules()` 挂 hook。
    """

    def __init__(self, num_classes=4):
        super().__init__()
        self.net = torch.nn.Sequential(
            torch.nn.Conv2d(3, 8, 3, stride=2, padding=1),
            torch.nn.ReLU(),
            torch.nn.AdaptiveAvgPool2d(1),
            torch.nn.Flatten(),
            torch.nn.Linear(8, num_classes),
        )

    def forward(self, x):
        return self.net(x)


def _crops(n=4, size=32):
    rng = np.random.default_rng(0)
    return rng.standard_normal((n, 3, size, size)).astype(np.float32)


def test_calibration_reader_iterates_once():
    crops = _crops(3, 16)
    reader = ArrayCalibrationReader(crops)
    items = []
    while (batch := reader.get_next()) is not None:
        items.append(batch["crop"].shape)
    assert items == [(1, 3, 16, 16)] * 3
    assert reader.get_next() is None
    reader.rewind()
    assert reader.get_next() is not None


def test_calibration_reader_rejects_bad_shape():
    with pytest.raises(ValueError):
        ArrayCalibrationReader(np.zeros((3, 32, 32), dtype=np.float32))


def test_export_and_quantize_dynamic_roundtrip(tmp_path):
    import torch

    torch.manual_seed(0)
    model = TinyClassifier()
    fp32 = export_classifier(model, crop_size=32, out_path=str(tmp_path / "c.onnx"))
    int8 = quantize_dynamic_int8(fp32, str(tmp_path / "c_int8.onnx"))
    session = make_session(int8, threads=2)
    logits = run_onnx(session, _crops(2, 32))
    assert logits.shape == (2, 4)


def test_fidelity_report_identical_inputs():
    logits = np.array([[1.0, 2.0, 0.5], [0.1, 0.2, 3.0]], dtype=np.float32)
    rep = fidelity_report(logits, logits.copy())
    assert rep["argmax_agreement"] == 1.0
    assert rep["max_logit_abs_diff"] == 0.0
    assert rep["n"] == 2


def test_fidelity_report_detects_disagreement():
    ref = np.array([[1.0, 2.0], [2.0, 1.0]], dtype=np.float32)
    quant = np.array([[2.0, 1.0], [2.0, 1.0]], dtype=np.float32)
    rep = fidelity_report(ref, quant)
    assert rep["argmax_agreement"] == 0.5
    assert rep["max_logit_abs_diff"] == 1.0


def test_fidelity_report_rejects_shape_mismatch():
    with pytest.raises(ValueError):
        fidelity_report(np.zeros((2, 3)), np.zeros((2, 4)))


def test_export_is_dynamic_batch(tmp_path):
    import torch

    torch.manual_seed(0)
    model = TinyClassifier()
    fp32 = export_classifier(model, crop_size=32, out_path=str(tmp_path / "d.onnx"))
    session = make_session(fp32, threads=2)
    for k in (1, 5):
        assert run_onnx(session, _crops(k, 32)).shape == (k, 4)
