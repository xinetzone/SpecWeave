"""YOLOX-S 规模的单阶段检测器（手写实现，用于"检测段 ONNX 化"时延试点）。

**这不是官方 YOLOX 权重/代码**：只复刻其**计算规模**（CSPDarknet 骨干 + PAFPN +
解耦头 + anchor-free 三尺度输出），用于回答"检测段换成单阶段 + ORT 后能压到多少 ms"。
参数量与前向量与 YOLOX-S 同量级；精度相关的一切都不适用。

导出约定：forward 返回三个张量 (P3, P4, P5)，形状 (B, 5+num_classes, H, W)，
H×W 分别为 输入/8、/16、/32。解码与 NMS 放在图外（ONNX 里做 NMS 不通用）。
"""

import torch
import torch.nn as nn
import torch.nn.functional as F


class ConvBNSiLU(nn.Module):
    def __init__(self, cin, cout, k=1, s=1, g=1):
        super().__init__()
        self.conv = nn.Conv2d(cin, cout, k, s, k // 2, groups=g, bias=False)
        self.bn = nn.BatchNorm2d(cout)
        self.act = nn.SiLU(inplace=True)

    def forward(self, x):
        return self.act(self.bn(self.conv(x)))


class Bottleneck(nn.Module):
    def __init__(self, channels, shortcut=True):
        super().__init__()
        self.cv1 = ConvBNSiLU(channels, channels, 1)
        self.cv2 = ConvBNSiLU(channels, channels, 3)
        self.shortcut = shortcut

    def forward(self, x):
        return x + self.cv2(self.cv1(x)) if self.shortcut else self.cv2(self.cv1(x))


class CSPLayer(nn.Module):
    """CSP 结构：一路直连 + 一路经过 n 个 Bottleneck，最后拼接再融合。"""

    def __init__(self, cin, cout, n=1, shortcut=True):
        super().__init__()
        mid = cout // 2
        self.cv1 = ConvBNSiLU(cin, mid, 1)
        self.cv2 = ConvBNSiLU(cin, mid, 1)
        self.cv3 = ConvBNSiLU(mid, mid, 1)
        self.blocks = nn.Sequential(*[Bottleneck(mid, shortcut) for _ in range(n)])
        self.cv4 = ConvBNSiLU(2 * mid, cout, 1)

    def forward(self, x):
        y1 = self.blocks(self.cv1(x))
        y2 = self.cv3(self.cv2(x))
        return self.cv4(torch.cat([y1, y2], dim=1))


class SPPB(nn.Module):
    def __init__(self, cin, cout):
        super().__init__()
        mid = cin // 2
        self.cv1 = ConvBNSiLU(cin, mid, 1)
        self.cv2 = ConvBNSiLU(mid * 4, cout, 1)

    def forward(self, x):
        x = self.cv1(x)
        p3 = F.max_pool2d(x, 5, 1, 2)
        p4 = F.max_pool2d(x, 9, 1, 4)
        p5 = F.max_pool2d(x, 13, 1, 6)
        return self.cv2(torch.cat([x, p3, p4, p5], dim=1))


class CSPDarknetS(nn.Module):
    """宽度 ×0.5、深度 ×0.33 的 CSPDarknet，输出 /8、/16、/32 三级特征。"""

    def __init__(self, w=(32, 64, 128, 256, 512)):
        super().__init__()
        c1, c2, c3, c4, c5 = w
        self.stem = nn.Sequential(ConvBNSiLU(3, c1, 3, 2), ConvBNSiLU(c1, c2, 3, 2))
        self.stage2 = nn.Sequential(ConvBNSiLU(c2, c3, 3, 2), CSPLayer(c3, c3, n=1))
        self.stage3 = nn.Sequential(ConvBNSiLU(c3, c4, 3, 2), CSPLayer(c4, c4, n=3))
        self.stage4 = nn.Sequential(ConvBNSiLU(c4, c5, 3, 2), CSPLayer(c5, c5, n=3), SPPB(c5, c5))

    def forward(self, x, with_p2: bool = False):
        x = self.stem(x)
        p3 = self.stage2(x)
        p4 = self.stage3(p3)
        p5 = self.stage4(p4)
        return (x, p3, p4, p5) if with_p2 else (p3, p4, p5)


class PAFPN(nn.Module):
    """自顶向下 + 自底向上的特征融合。"""

    def __init__(self, c3=128, c4=256, c5=512, out=(128, 256, 512)):
        super().__init__()
        o3, o4, o5 = out
        self.lat3 = ConvBNSiLU(c3, o3, 1)
        self.lat4 = ConvBNSiLU(c4, o4, 1)
        self.lat5 = ConvBNSiLU(c5, o5, 1)
        self.td4 = ConvBNSiLU(o5, o4, 1)
        self.td3 = ConvBNSiLU(o4, o3, 1)
        self.out3 = CSPLayer(o3, o3, n=1, shortcut=False)
        self.down4 = ConvBNSiLU(o3, o4, 3, 2)
        self.out4 = CSPLayer(o4, o4, n=1, shortcut=False)
        self.down5 = ConvBNSiLU(o4, o5, 3, 2)
        self.out5 = CSPLayer(o5, o5, n=1, shortcut=False)

    def forward(self, feats):
        f3, f4, f5 = (self.lat3(feats[0]), self.lat4(feats[1]), self.lat5(feats[2]))
        u4 = f4 + F.interpolate(self.td4(f5), size=f4.shape[-2:], mode="nearest")
        u3 = f3 + F.interpolate(self.td3(u4), size=f3.shape[-2:], mode="nearest")
        n3 = self.out3(u3)
        d4 = self.out4(u4 + self.down4(n3))
        d5 = self.out5(f5 + self.down5(d4))
        return n3, d4, d5


class DecoupledHead(nn.Module):
    """解耦头：cls / reg / obj 三条支路，各输出一个通道图。"""

    def __init__(self, cin, num_classes, width=64):
        super().__init__()
        self.stem = ConvBNSiLU(cin, width, 1)
        self.cls = nn.Sequential(ConvBNSiLU(width, width, 3), ConvBNSiLU(width, width, 3),
                                 nn.Conv2d(width, num_classes, 1))
        self.reg = nn.Sequential(ConvBNSiLU(width, width, 3), ConvBNSiLU(width, width, 3),
                                 nn.Conv2d(width, 4, 1))
        self.obj = nn.Sequential(ConvBNSiLU(width, width, 3), ConvBNSiLU(width, width, 3),
                                 nn.Conv2d(width, 1, 1))

    def forward(self, x):
        x = self.stem(x)
        return torch.cat([self.reg(x), self.obj(x), self.cls(x)], dim=1)


class YOLOXS(nn.Module):
    """YOLOX-S 规模的单阶段检测器（无预训练权重，仅供时延/导出试点）。"""

    def __init__(self, num_classes: int = 1, in_channels=(128, 256, 512), head_width: int = 64):
        super().__init__()
        self.num_classes = num_classes
        self.backbone = CSPDarknetS()
        self.neck = PAFPN(c3=in_channels[0], c4=in_channels[1], c5=in_channels[2])
        self.heads = nn.ModuleList([
            DecoupledHead(c, num_classes, head_width) for c in in_channels
        ])

    def forward(self, x):
        feats = self.neck(self.backbone(x))
        return tuple(head(f) for head, f in zip(self.heads, feats))


def count_params(model: nn.Module) -> int:
    return sum(p.numel() for p in model.parameters())

class PAFPNWithP2(nn.Module):
    """在 PAFPN 之上加一条 P2（stride 4）支路：只做单向融合，供延迟/候选数试点。

    刻意保持单向：把 P2 再逐级下采样回 P3 会改变 P3/P4/P5 的输出，导致与基线不可比。
    """

    def __init__(self, c2=64, c3=128, c4=256, c5=512, out=(64, 128, 256, 512)):
        super().__init__()
        o2, o3, o4, o5 = out
        self.pan = PAFPN(c3=c3, c4=c4, c5=c5, out=(o3, o4, o5))
        self.lat2 = ConvBNSiLU(c2, o2, 1)
        self.td2 = ConvBNSiLU(o3, o2, 1)
        self.out2 = CSPLayer(o2, o2, n=1, shortcut=False)

    def forward(self, feats):
        f2, f3, f4, f5 = feats
        n3, n4, n5 = self.pan((f3, f4, f5))
        u2 = self.lat2(f2) + F.interpolate(self.td2(n3), size=f2.shape[-2:], mode="nearest")
        return self.out2(u2), n3, n4, n5


class YOLOXSP2(nn.Module):
    """YOLOX-S + P2 头（stride 4）：用于验证「降 stride 换小目标」的代价。"""

    def __init__(self, num_classes: int = 1, head_width: int = 64):
        super().__init__()
        self.num_classes = num_classes
        self.backbone = CSPDarknetS()
        self.neck = PAFPNWithP2()
        self.heads = nn.ModuleList([
            DecoupledHead(c, num_classes, head_width) for c in (64, 128, 256, 512)
        ])

    def forward(self, x):
        p2, p3, p4, p5 = self.backbone(x, with_p2=True)
        feats = self.neck((p2, p3, p4, p5))
        return tuple(head(f) for head, f in zip(self.heads, feats))


def candidate_count(size: int, strides) -> int:
    """检测头的原始候选数：sum(ceil(size/s)^2)。"""
    return sum(((-size) // s) ** 2 for s in strides)


def min_resolvable_px(camera, imgsz: int, stride: int, factor: float = 1.5) -> float:
    """10 章公式：原图上缺陷最小可表示短边（px）。"""
    long_side = max(camera)
    return round(factor * stride * long_side / imgsz, 1)

