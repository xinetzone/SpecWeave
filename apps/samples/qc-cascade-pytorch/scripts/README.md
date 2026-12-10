# 产线脚本

面向**不写代码的同事**：一条命令出结论，不用装环境、不用训练模型。

## 一条命令：判断「能不能把输入降到 416」

```bash
python scripts/check-resolution.py --labels D:\data\labels --images D:\data\images
```

就这三步：

1. 把 YOLO 标签目录（一堆 `*.txt`）和原图目录换成你的路径；
2. 粘贴执行（用本仓库 `apps/samples/qc-cascade-pytorch/.venv` 的 python 更方便：
   `apps\samples\qc-cascade-pytorch\.venv\Scripts\python.exe scripts\check-resolution.py ...`）；
3. 看终端最后几行，报告默认写到当前目录 `resolution-report.md`。

没有原图、只知道统一尺寸时，用 `--src-size 1280x960` 代替 `--images`。

## 看哪一行

```
## 结论：✅ 可以降到小输入 / ⚠️ 不能降到小输入 / ❌ 两个输入都覆盖不住
```

| 结论 | 含义 | 你该做什么 |
|---|---|---|
| ✅ `adopt_small` | 缺陷够大，416 也看得见 | 可以用 416 + int8（约 15~17 ms），再跑阶段 2 实测召回确认 |
| ⚠️ `keep_large` | 416 丢缺陷，640 还能看见 | 保持 640 + int8（约 25~55 ms），节拍不够就上 GPU |
| ❌ `insufficient_resolution` | 416 和 640 都看不见 | 别在尺寸里选：升到 800、换高分辨率相机、加 P2 头或切片推理 |

报告里还会给缺陷尺寸分布（tiny/small/medium/large）和"最小可表示短边"，可以直接拿去和工艺/品质同事对齐。

## 退出码（给 CI / 交接门禁用）

| 退出码 | 含义 |
|---|---|
| 0 | 小输入可用 |
| 2 | 小输入不可用（含"两个都不够"） |
| 3 | 数据有问题：标签目录不存在、标签为空、标签不是 5 个字段 |

## 常见报错

| 报错 | 原因 | 处理 |
|---|---|---|
| `[错误] 读取标注失败：...` | 路径错 / 目录里没有 `*.txt` | 检查 `--labels` 是否指到 labels 目录（不是 images） |
| `标签行应为 5 个字段` | 标注被 Excalidraw/JSON 等格式污染 | 只放 YOLO 训练用的 `cls cx cy w h`（归一化）标签 |
| `没有读到任何缺陷标注` | 标签文件都是空的（纯背景图） | 确认这批数据里确实有缺陷 |
| 覆盖率算出来 0% | 缺陷极小或 `--src-size` 填错 | 先用 `--theory` 看公式表，核对相机真实分辨率 |

## 只想看公式表（不碰数据）

```bash
python scripts/check-resolution.py --theory 1280x960 640x480
```

## 相关文档

- 方法与判据详解：[10 章 输入分辨率决策](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/10-input-resolution-decision.md)
- 延迟实测数据：[09 章 检测段 ONNX 试点](../../../../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/09-detector-onnx-pilot.md)
