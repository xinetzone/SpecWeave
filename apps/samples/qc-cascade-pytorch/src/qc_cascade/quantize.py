"""分类段 int8 试点：ONNX 导出 → 动态/静态量化 → 数值保真度对照。

设计约束（来自 07 章实测）：分类段不是端到端瓶颈，但它是**唯一能靠软件手段
大幅压缩的一段**，所以先量化它，把"分类段还剩多少成本"这件事测实。

依赖：onnx、onnxruntime（`pip install onnxruntime onnx`），torch 用于导出。
"""

import numpy as np
import torch


def export_classifier(model, *, crop_size: int = 128, out_path: str = "classifier_fp32.onnx",
                      opset: int = 17) -> str:
    """导出分类段为 ONNX（动态 batch，便于 k 变化时复用同一模型）。"""
    model.eval()
    dummy = torch.randn(1, 3, crop_size, crop_size)
    with torch.no_grad():
        torch.onnx.export(
            model, dummy, out_path, opset_version=opset,
            input_names=["crop"], output_names=["logits"],
            dynamic_axes={"crop": {0: "batch"}, "logits": {0: "batch"}},
            # 强制走 TorchScript 导出器：dynamo 导出器需要额外依赖 onnxscript，
            # 而量化链路只关心图结构与算子，不需要它。
            dynamo=False,
        )
    return out_path


def preprocess_for_quant(fp32_path: str, preprocessed_path: str) -> str:
    """shape inference + BN 折叠：静态量化前必做，否则 Conv+BN 会卡在量化器里。"""
    from onnxruntime.quantization.shape_inference import quant_pre_process

    quant_pre_process(fp32_path, preprocessed_path, skip_symbolic_shape=False)
    return preprocessed_path


def quantize_dynamic_int8(fp32_path: str, int8_path: str) -> str:
    """动态量化（仅权重 int8，激活运行时量化）：无需校准集，最省事。"""
    from onnxruntime.quantization import QuantType, quantize_dynamic

    quantize_dynamic(fp32_path, int8_path, weight_type=QuantType.QInt8)
    return int8_path


class ArrayCalibrationReader:
    """把一批裁剪块喂给静态量化器（需与 onnxruntime 的接口对齐）。"""

    def __init__(self, crops: np.ndarray, input_name: str = "crop"):
        if crops.ndim != 4:
            raise ValueError("crops 必须是 (N,3,H,W)")
        self.crops = crops.astype(np.float32)
        self.input_name = input_name
        self._pos = 0

    def get_next(self):
        if self._pos >= len(self.crops):
            return None
        batch = self.crops[self._pos:self._pos + 1]
        self._pos += 1
        return {self.input_name: batch}

    def rewind(self):
        self._pos = 0


def _first_input_name(onnx_path: str) -> str:
    """读图拿第一个输入名：分类段是 crop，检测段是 image，别硬编码。"""
    import onnx

    model = onnx.load(onnx_path)
    initializers = {init.name for init in model.graph.initializer}
    for inp in model.graph.input:
        if inp.name not in initializers:
            return inp.name
    raise ValueError(f"{onnx_path} 没有可用的图输入")


def quantize_static_int8(fp32_path: str, int8_path: str, calibration_crops: np.ndarray,
                         input_name: str | None = None) -> str:
    """静态量化（权重 + 激活都 int8）：需要校准集，通常比动态量化更快。"""
    from onnxruntime.quantization import (
        CalibrationDataReader,
        CalibrationMethod,
        QuantFormat,
        QuantType,
        quantize_static,
    )

    resolved_name = input_name or _first_input_name(fp32_path)

    class _Reader(CalibrationDataReader):
        def __init__(self, crops):
            self._inner = ArrayCalibrationReader(crops, resolved_name)

        def get_next(self):
            return self._inner.get_next()

    reader = _Reader(calibration_crops)
    quantize_static(
        fp32_path, int8_path, reader,
        quant_format=QuantFormat.QDQ, per_channel=True,
        weight_type=QuantType.QInt8, activation_type=QuantType.QUInt8,
        calibrate_method=CalibrationMethod.MinMax,
    )
    return int8_path


def make_session(onnx_path: str, threads: int = 4, providers=None):
    """构建 ORT 会话。

    `providers` 默认 `["CPUExecutionProvider"]`（与 07 章压测可比）；传
    `["CUDAExecutionProvider", "CPUExecutionProvider"]` 可走 GPU。只传 CUDA 而不带
    CPU 兜底时，若 EP 加载失败会直接抛异常——这是有意的，避免"以为在跑 GPU"。
    """
    import onnxruntime as ort

    opts = ort.SessionOptions()
    opts.intra_op_num_threads = threads
    opts.inter_op_num_threads = 1
    opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
    return ort.InferenceSession(onnx_path, opts,
                                providers=providers or ["CPUExecutionProvider"])


def active_providers(session) -> list:
    """本次会话实际注册的 EP 顺序（用于自证是否真的在跑 GPU）。"""
    return list(session.get_providers())


def run_onnx_all(session, inputs: np.ndarray):
    """多输出模型（检测器有 p3/p4/p5 三路）：返回全部输出。"""
    input_name = session.get_inputs()[0].name
    return session.run(None, {input_name: np.asarray(inputs, dtype=np.float32)})


def run_onnx(session, inputs: np.ndarray):
    """单输出模型（分类段）便捷封装。"""
    return run_onnx_all(session, inputs)[0]


def fidelity_report(logits_ref: np.ndarray, logits_int8: np.ndarray) -> dict:
    """量化保真度：argmax 一致率 + logits 偏移量（作为精度回归的代理指标）。"""
    ref = np.asarray(logits_ref, dtype=np.float64)
    quant = np.asarray(logits_int8, dtype=np.float64)
    if ref.shape != quant.shape:
        raise ValueError(f"形状不一致：{ref.shape} vs {quant.shape}")
    if ref.ndim != 2:
        raise ValueError("logits 必须是 (N, C)")

    def _softmax(x):
        e = np.exp(x - x.max(axis=1, keepdims=True))
        return e / e.sum(axis=1, keepdims=True)

    ref_top = ref.argmax(axis=1)
    quant_top = quant.argmax(axis=1)
    diff = np.abs(ref - quant)
    p_ref = _softmax(ref)
    p_quant = _softmax(quant)
    return {
        "n": int(len(ref)),
        "argmax_agreement": round(float((ref_top == quant_top).mean()), 4),
        "max_logit_abs_diff": round(float(diff.max()), 4),
        "mean_logit_abs_diff": round(float(diff.mean()), 4),
        "max_prob_abs_diff": round(float(np.abs(p_ref - p_quant).max()), 4),
        "mean_prob_abs_diff": round(float(np.abs(p_ref - p_quant).mean()), 4),
    }
