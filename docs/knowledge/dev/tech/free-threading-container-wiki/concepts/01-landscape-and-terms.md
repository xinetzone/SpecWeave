---
type: Concept
title: "现状与术语：版本、ABI、镜像与最小口径"
category: tech
status: verified
date: 2026-12-10
source: "https://docs.python.org/3.15/howto/free-threading-python.html | https://github.com/docker-library/python"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/concepts/01-landscape-and-terms.toml"
---
# 01 现状与术语：先分清版本、ABI、镜像与“最小”

> 读完你会知道：为什么 `python:3.15t` 不能想当然地拉取，`3.15t` 与 `3.15.3` 各指什么，以及本指南所说的“最小化容器”最小在哪里。

## 1.1 四个容易混在一起的概念

| 概念 | 本文含义 | 判定/例子 |
|---|---|---|
| Python 版本 | CPython 的语言与标准库版本 | `3.15.3`（2026-12-08 发布，F-001） |
| free-threading 构建 | 编译时启用 `--disable-gil` 的独立 ABI 构建 | `Py_GIL_DISABLED=1`、可执行文件 `python3.15t`、`cp315t` |
| 当前 GIL 状态 | 这个进程此刻是否仍启用 GIL | `sys._is_gil_enabled()` 为 `False`；导入不兼容扩展后可能变为 `True` |
| 容器镜像 | 包含解释器、标准库、系统库、证书与启动配置的文件系统 | 本文的 slim/distroless 两档，而不是一个 Python 版本号 |

`PYTHON_GIL=0` 只能在 FT 构建中强制关闭 GIL；它不会把普通 CPython 变成 FT，也不会改变扩展 ABI。反过来，`PYTHON_GIL=1` 或扩展自动回退会让一个 FT 构建暂时带着 GIL 运行，但它仍然使用 FT ABI（F-006～F-009）。

因此，验收必须分三层：

```python
import sys, sysconfig
assert sysconfig.get_config_var("Py_GIL_DISABLED") == 1  # 构建能力
assert "free-threading build" in sys.version              # 可读标识
assert sys._is_gil_enabled() is False                     # 当前运行状态
```

若还要验证真实应用，应在**导入全部业务依赖之后**再次检查第三项。只在启动瞬间检查，会漏掉某个 C 扩展触发的回退。

## 1.2 截至调研时点，官方镜像到底缺什么

本次读取的三类证据相互印证：

1. `docker-library/python` 的版本清单有 `3.15.3` 和常规 slim/alpine 变体，没有 `t` 变体（F-002）。
2. Docker Hub 以 `3.15t` 为名的标签查询为 0（F-003）。
3. 需求 issue #1082 仍开放，维护者讨论的是构建矩阵、编译成本和支持范围，而不是已经交付（F-004、F-005）。

所以本文使用“**未找到官方 `python:3.15t` 镜像**”这一限定表述，而不是“全世界没有 no-GIL 容器”。以下路线早已存在：

- `quay.io/pypa/manylinux_*` / `musllinux_*` 提供 FT 构建，主要服务轮子构建（F-018）；
- 部分发行版已提供 FT 包条目：本次只核实了 Fedora 44 aarch64 的一个 RPM 示例，其他版本、架构与 openSUSE 需另行核查（F-020）；
- 任何有构建能力的人都能从源码或 PBS 发行物制作镜像；
- 第三方应用镜像可能已经包含特定 FT 版本，但必须逐个核验，不能把应用镜像当通用官方 Python 镜像。

> **时效边界**：这是 2026-12-10 的快照。若官方 issue 已关闭或 `versions.json` 新增 `3.15t`，应优先改用官方镜像，并重新核对 ABI、基础发行版与更新策略。

## 1.3 “最小”至少有四种口径

| 口径 | 测量方式 | 本文处理 |
|---|---|---|
| 压缩下载量 | Registry manifest 的层大小总和 | 未测量；不能用本地 `docker images` 数字代替 |
| 解压后磁盘占用 | 镜像所有层在本地展开的大小 | 用 `podman image inspect .Size`，slim 为 169,822,298 字节（约 169.8 MB）、distroless 为 117,726,091 字节（约 117.7 MB）（E-001/E-002） |
| 攻击面 | shell、包管理器、编译器、setuid 程序、开放端口等 | 多阶段去掉下载/编译工具；非 root、cap-drop ALL、无新权限、默认不发布端口 |
| 任务所需最小能力 | 能否导入业务依赖、写工作区、排查故障、停止回收 | 保留 SSL/SQLite/ctypes 等常用运行时；slim 保留 shell，distroless 不保证可进 shell |

本文不会声称“这是全网最小的 no-GIL 镜像”。例如，针对单一应用还可以继续删除用不到的标准库扩展、使用全静态 musl 或合并层；但这些裁剪会牺牲动态扩展加载、调试能力或通用性。

## 1.4 与已读 free-threading 知识包的分工

上游包已经覆盖 GIL 机制、引用计数、mimalloc/QSBR、容器锁、GC、线程安全、运行时开关、性能账单、C 扩展迁移与 abi3t。本包不复制这些内容，只把它们用于容器决策：

- **选型**：CPU 密集且数据可分片才可能从 FT 获益；I/O 密集服务不必为了“no-GIL”换 ABI（上游 `10-decision-guide.md`）。
- **兼容性**：有 `cp315t`/`abi3t` 轮子、导入后不回退、真实负载能扩展，是三个不同层次（上游 `references/ecosystem-status.md`）。
- **资源**：FT 的内存与对象头开销要计入容器 memory limit，不能照搬普通 Python 的 128 MB 小限额（上游 `03-memory-management.md`、`09-costs-limits.md`）。
- **调试**：跨线程访问执行中 frame 的 `f_locals` 可能崩溃；容器里的 profiler/debugger 不能沿用“进进程随便看”的假设。

返回 [知识包总览](../index.md)｜下一篇 [最小镜像构建](02-minimal-image-build.md)
