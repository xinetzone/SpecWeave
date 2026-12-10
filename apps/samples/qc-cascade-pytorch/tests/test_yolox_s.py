"""YOLOX-S 规模单阶段检测器测试：结构、输出尺度、导出与 ORT 一致性。"""

import numpy as np
import pytest

torch = pytest.importorskip("torch")

from qc_cascade.yolox_s import CSPLayer, DecoupledHead, YOLOXS, count_params  # noqa: E402


def test_csp_layer_preserves_shape():
    layer = CSPLayer(16, 32, n=1).eval()
    out = layer(torch.randn(2, 16, 20, 20))
    assert out.shape == (2, 32, 20, 20)


def test_decoupled_head_channel_count():
    head = DecoupledHead(32, num_classes=1, width=16).eval()
    out = head(torch.randn(1, 32, 10, 10))
    assert out.shape == (1, 5 + 1, 10, 10)   # reg(4) + obj(1) + cls


def test_yolox_s_outputs_three_scales():
    model = YOLOXS(num_classes=1).eval()
    with torch.no_grad():
        outs = model(torch.randn(1, 3, 256, 256))
    assert [tuple(o.shape) for o in outs] == [
        (1, 6, 32, 32), (1, 6, 16, 16), (1, 6, 8, 8)]


def test_yolox_s_param_scale():
    """YOLOX-S 官方约 8.9M 参数；手写规模实现应落在同量级（5~12M）。"""
    params = count_params(YOLOXS(num_classes=1))
    assert 5e6 <= params <= 12e6, params


def test_yolox_s_export_roundtrip_matches_torch(tmp_path):
    ort = pytest.importorskip("onnxruntime")
    from qc_cascade.bench_det import export_detector
    from qc_cascade.quantize import make_session, run_onnx_all

    torch.manual_seed(0)
    model = YOLOXS(num_classes=1).eval()
    path = export_detector(model, 128, str(tmp_path / "det.onnx"))
    image = np.random.default_rng(0).standard_normal((1, 3, 128, 128)).astype(np.float32)
    with torch.no_grad():
        ref = model(torch.from_numpy(image))
    got = run_onnx_all(make_session(path, threads=2), image)
    assert len(got) == 3
    for a, b in zip(ref, got):
        assert a.shape == b.shape
        assert np.allclose(a.numpy(), b, atol=1e-3)


def test_export_is_dynamic_batch(tmp_path):
    pytest.importorskip("onnxruntime")
    from qc_cascade.bench_det import export_detector
    from qc_cascade.quantize import make_session, run_onnx_all

    model = YOLOXS(num_classes=1).eval()
    path = export_detector(model, 128, str(tmp_path / "det2.onnx"))
    session = make_session(path, threads=2)
    image = np.random.default_rng(1).standard_normal((2, 3, 128, 128)).astype(np.float32)
    got = run_onnx_all(session, image)
    assert [g.shape[0] for g in got] == [2, 2, 2]
