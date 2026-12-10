---
type: Reference
title: "技术类文档（Tech）"
---

# 技术类文档（Tech）

本目录收录面向开发者的技术教程、API指南、源码解析等实战类技术文档。

<!-- nav-start -->
- [caffe-ffi Conv v4 OpenMP 并行优化技术总结](experiments/caffe-ffi-conv-v4-optimization-summary.md)
- [Python 3.14 Free-Threading 适用场景分析](python-314/python-314-free-threading-scenario-analysis.md)
<!-- nav-end -->

## 技术总结

| 文档 | 简介 | 入口 |
|------|------|------|
| caffe-ffi Conv v4 OpenMP 并行优化技术总结 | caffe-ffi Conv 层 OpenMP 并行优化（v4）的策略、实验结果、抖动诊断与生产部署配置 | [caffe-ffi-conv-v4-optimization-summary.md](experiments/caffe-ffi-conv-v4-optimization-summary.md) |
| Python 3.14 Free-Threading 适用场景分析 | 基于 no-GIL vs GIL 实测基准分析 free-threading 适用/不适用场景，含判定矩阵与选型建议 | [python-314-free-threading-scenario-analysis.md](python-314/python-314-free-threading-scenario-analysis.md) |

## Wiki 教程系列

| 教程 | 章节数 | 简介 | 入口 |
|------|--------|------|------|
| TVM FFI 中文 Wiki 教程 | 14章 | Apache TVM FFI 跨语言互操作库的完整中文教程，覆盖类型系统、对象系统、容器、反射、模块系统、C++/Python开发指南、实战案例、FAQ与源码解析 | [00-overview.md](tvm-ffi-wiki/00-overview.md) |
| PhonePal（xiaoman）源码学习 Wiki | 11章 | 开源 Android 助手 PhonePal 的源码教程：双模型分工、模型外安全闸门、纯 JVM 内核、技能与记忆的可读文件契约、无障碍手眼；82 条编号事实 + 3 个示例 | [00-overview.md](phonepal-wiki/concepts/00-overview.md) |
| Python 与 Rust 技术对比分析 Wiki | 5章 | 基于最新标准（Python 3.14 / Rust 1.97）从零创作的 Python 与 Rust 技术对比分析，覆盖语言运行时、性能工程化、生态应用场景、代码示例、决策矩阵与迁移路径 | [00-overview.md](python-rust-comparison/00-overview.md) |
| Python 3.15t no-GIL 容器与 Agent 管理指南 | 5章 + 5份参考 | 核验官方镜像缺口，给出 PBS 3.15.3 多阶段 slim/distroless 构建、非 root 只读沙箱、Docker/Podman 管理 CLI、24 项测试计划与首轮执行报告 | [指南总览](free-threading-container-wiki/index.md) · [测试报告](free-threading-container-wiki/references/test-execution-20261210.md) |

## 文档分类

- **Wiki教程**：系统性的技术教程，按章节组织，包含从入门到进阶的完整内容
- **API指南**：特定库或框架的API使用指南
- **源码解析**：对开源项目源码的深度分析
- **实战案例**：可运行的代码示例和项目案例
