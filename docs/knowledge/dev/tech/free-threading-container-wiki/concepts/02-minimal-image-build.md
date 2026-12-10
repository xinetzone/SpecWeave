---
type: Example
title: "最小镜像构建：PBS 预编译与两档运行层"
category: tech
status: verified
date: 2026-12-10
source: "https://github.com/astral-sh/python-build-standalone/releases/tag/20261208"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/concepts/02-minimal-image-build.toml"
---
# 02 最小镜像构建：PBS 预编译 + 两档运行层

> 读完你会得到：一个固定 Python 3.15.3 FT 版本与 SHA-256 的多阶段镜像，能在 Docker 或 Podman 中构建，并按需要选择可排障的 slim 或无 shell 的 distroless。

## 2.1 为什么选 `install_only_stripped`

Astral `python-build-standalone`（PBS）不是 python.org 的官方 Linux 二进制，但它是 uv 管理 Python 时使用的发行物来源（F-011～F-016）。本方案使用它的理由很具体：

1. **省去编译工具链**：下载解压即可得到 `/opt/python/bin/python3.15t`。
2. **有 FT 与多架构资产**：本次固定 x86_64 与 aarch64 GNU 版本及各自 SHA-256。
3. **`stripped` 更小**：去掉调试符号，适合运行层；需要调试符号时改用未 strip 的 `install_only`。
4. **保留动态扩展能力**：选择 GNU 动态链接版本，而不是不能加载 `.so` 的全静态 musl。

PBS 的 glibc 兼容性较宽（大多数目标最低 2.17），但本方案仍选择 Debian 13 trixie，以便与 CA 证书、系统库和后续 `apt` 排障保持一致（F-015）。

## 2.2 构建文件与上下文

进入本包的 `examples/` 目录，确保以下三个文件位于同一目录：

- `Containerfile`
- `agent-entrypoint.py`
- `verify_runtime.py`

Containerfile 的结构：

```text
debian:trixie-slim AS python-builder
  ├─ 安装 curl/ca-certificates/tar/gzip（只存在于构建阶段）
  ├─ 按 TARGETARCH 选择 PBS 资产
  ├─ 校验 SHA-256 后解压到 /opt/python
  └─ 删除 idlelib/tkinter/turtledemo/Tcl/Tk/terminfo 等非通用组件

gcr.io/distroless/cc-debian13:nonroot AS runtime-distroless
  └─ 只复制 /opt/python、CA 证书、入口与工作区目录

debian:trixie-slim AS runtime-slim
  └─ 复制同样的运行时，另建 UID/GID 65532
```

**不要把构建阶段的 `curl`、编译器、头文件包或 `/tmp/python.tar.gz` 复制到最终阶段。** 当前仍保留 `/opt/python/include` 与 `python3.15t-config`，便于后续独立编译任务使用；若追求更小且从不编译扩展，可在自己的衍生文件中删除，但要先验证所用包的安装流程。

## 2.3 构建命令

以下命令在 `examples/` 目录执行；`IMAGE` 只是变量示意，PowerShell 与 bash 的变量语法不同，也可以直接写完整镜像名。

### Docker

```bash
docker build --target runtime-slim \
  -t localhost/py315t-agent:3.15.3-slim .

docker build --target runtime-distroless \
  -t localhost/py315t-agent:3.15.3-distroless .
```

### Podman

```bash
podman build --target runtime-slim \
  -t localhost/py315t-agent:3.15.3-slim .

podman build --target runtime-distroless \
  -t localhost/py315t-agent:3.15.3-distroless .
```

PowerShell 可将行尾 `\` 换成反引号，或写成一行：

```powershell
podman build --target runtime-slim -t localhost/py315t-agent:3.15.3-slim .
```

首次构建需要访问 GitHub release、Debian 与 gcr.io。网络受限时，应在受控构建环境预置基础镜像和 PBS 资产，或通过企业制品库代理；不要为绕过网络校验关闭 SHA-256 校验。

## 2.4 第一次运行与三层验收

```bash
# 直接执行一次性命令；入口会 exec 后面的 argv
docker run --rm localhost/py315t-agent:3.15.3-slim \
  python3.15t -VV

# 运行镜像内探针
docker run --rm localhost/py315t-agent:3.15.3-slim \
  python3.15t /usr/local/bin/verify_runtime.py

# distroless 同样可以直接执行 Python，但没有 bash/sh
docker run --rm localhost/py315t-agent:3.15.3-distroless \
  python3.15t /usr/local/bin/verify_runtime.py
```

期望关键字段：

```json
{
  "python": "3.15.3",
  "build_supports_ft": true,
  "gil_enabled": false,
  "abi_suffix": ".cpython-315t-x86_64-linux-gnu.so",
  "uid": 65532
}
```

arm64 上的 `abi_suffix` 平台段会是 `aarch64-linux-gnu`，不要拿 x86_64 字符串做全平台相等断言。

接着验证真实依赖：

```bash
docker run --rm localhost/py315t-agent:3.15.3-slim \
  python3.15t -c "import your_package, sys; print(sys._is_gil_enabled())"
```

若输出 `True`，按上游包的逐模块导入法定位第一个触发回退的扩展；不要把它简单归因于镜像。

## 2.5 构建多架构与更新版本

### 架构选择

Containerfile 使用 `TARGETARCH`，无法取得时回退到 `uname -m`：

| `TARGETARCH` | PBS 架构段 | 已固定 SHA-256 |
|---|---|---|
| `amd64` / `x86_64` | `x86_64` | `PBS_SHA256_AMD64` |
| `arm64` / `aarch64` | `aarch64` | `PBS_SHA256_ARM64` |

amd64 已在本机实测；arm64 只有官方资产与哈希证据，**没有在 arm64 机器上构建或运行**。Cross-build 只验证 Dockerfile 语法并不等于目标机运行通过，发布前应在 arm64 上执行同一探针和依赖测试。

### 升级 Python/PBS

1. 在 PBS releases 找到目标版本与 release tag。
2. 下载或通过 GitHub API 读取目标架构资产的 `digest`/SHA-256。
3. 同时修改 `PYTHON_VERSION`、`PBS_RELEASE` 和两个架构哈希；不要只改版本号，让旧哈希校验新文件。
4. 重新构建并跑运行时、pip、SSL、SQLite、业务依赖和停止测试。
5. 在知识包 log 中记录新版本与实测环境。

### 固定基础镜像 digest

默认的 `debian:trixie-slim` 与 `gcr.io/distroless/cc-debian13:nonroot` 是可变标签。生产构建应解析并固定为 digest，例如：

```bash
docker build \
  --build-arg DEBIAN_IMAGE=docker.io/library/debian@sha256:<实际digest> \
  --target runtime-slim \
  -t localhost/py315t-agent:3.15.3-slim .

docker build \
  --build-arg DISTROLESS_IMAGE=gcr.io/distroless/cc-debian13@sha256:<实际digest> \
  --target runtime-distroless \
  -t localhost/py315t-agent:3.15.3-distroless .
```

`<实际digest>` 必须由 `docker buildx imagetools inspect`、`podman manifest inspect` 或制品库在发布时解析，不能照抄本文占位符。

## 2.6 裁剪影响与可选恢复

本次删除：

- `idlelib`、`turtledemo`；
- `tkinter` 与 Tcl/Tk 运行库；
- `share/terminfo`、部分 Tcl/Tk 数据；
- 构建阶段的下载归档和 apt 缓存。

因此：

| 需求 | 处理 |
|---|---|
| tkinter/GUI、turtle、IDLE | 恢复对应目录与系统图形库；通常还需要额外的 X11/Wayland 运行依赖 |
| 完整交互式 REPL 体验 | 保留 `_pyrepl`（未删除），但 termcap/terminfo 被裁剪后体验可能受限；可恢复 `share/terminfo` |
| 从源码编译 C 扩展 | 另建 dev 阶段，安装 compiler、Python 头文件与库依赖；不要把整条工具链带入运行层 |
| 更小的固定应用镜像 | 在应用依赖验证后继续裁剪未用标准库，或使用应用专用 distroless 静态语言方案 |

## 2.7 已测与未测

已测：amd64 两档构建、SHA-256、FT/GIL/ABI、pip 用户安装、SSL/SQLite/ctypes、非 root 运行与基础生命周期。

默认 GNU 镜像未测：arm64、Docker Engine、Windows 容器、完整 GPU/CUDA 与真实业务依赖。动态 musl/Alpine 测试衍生镜像已完成 Python、pip、SSL/SQLite 与 numpy 样本验证，但不属于本节的默认 GNU Containerfile；全静态 musl 已明确排除。当前范围以[首页支持矩阵](../index.md#support-matrix)和[执行报告](../references/test-execution-20261210.md)为准。镜像大小与早期测试日期见 [本机实测记录](../references/local-validation.md)。

---

- 上一篇 [现状与术语](01-landscape-and-terms.md)｜下一篇 [Agent 管理接口](03-agent-container-management.md)
- 返回 [知识包总览](../index.md)
