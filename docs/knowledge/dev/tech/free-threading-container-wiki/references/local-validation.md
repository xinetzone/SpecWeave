---
type: Reference
title: "本机实测记录"
category: tech
status: verified
date: 2026-12-10
source: "本机 Podman 5.7.1 / linux-amd64 实测；命令与结果摘要见正文"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/references/local-validation.toml"
---
# 本机实测记录

> 本页区分“实际执行”与“仅据官方资料编写”。所有结果都是 2026-12-10 的一次性环境证据，不是跨机器基准。原始命令输出属于任务中间产物，不写入长寿命文档引用；本页保留可复跑命令与关键结果。

## V.1 环境

| 项 | 值/边界 |
|---|---|
| 宿主 | Windows，SpecWeave 仓库根目录 |
| 引擎 | Windows 侧 Podman CLI 5.7.0-rc3；WSL `podman-machine-default` 内 Podman 5.7.1；以 root 连接执行构建/运行 |
| 架构 | linux/amd64，x86_64 |
| Python | PBS CPython 3.15.3，20261208，Clang 23.1.3，free-threading build |
| 网络 | 构建期可访问 GitHub release、Debian 软件源、Docker Hub 与 gcr.io；未记录代理或凭证 |
| CPU/内存 | 探针看到 16 个 CPU、cgroup `cpu.max=max 100000`、`memory.max=max`；生命周期测试另设 2 CPU / 1 GiB |
| Docker | 本机没有 `docker` 命令，Docker Engine/Compose 未实测 |
| Windows Podman | 原生 CLI 曾报 `%USERPROFILE%\.config\containers: Access is denied`；未通过修改全局配置绕过，Windows 宿主到 WSL 的完整 CLI 链路未验收 |

## V.2 构建与版本证据

### 官方镜像现状查询

- `versions.json`：3.15 → 3.15.3，常规变体，无 FT 变体键。
- Docker Hub `name=3.15t`：`count=0`。
- issue #1082：`open`，11 条评论，最后更新 2026-11-14。
- PBS latest：`20261208`；amd64 资产 SHA-256 与 release API `digest` 一致，构建内 `sha256sum -c` 返回 OK。

### 最终镜像

```bash
# 在 examples/ 目录、WSL Podman 主机内执行
podman build --target runtime-slim \
  -t localhost/py315t-agent:3.15.3-slim .
podman build --target runtime-distroless \
  -t localhost/py315t-agent:3.15.3-distroless .
podman image inspect \
  localhost/py315t-agent:3.15.3-slim \
  localhost/py315t-agent:3.15.3-distroless \
  --format '{{.RepoTags}} {{.Size}}'
```

最终输出：

```text
[localhost/py315t-agent:3.15.3-slim] 169822298
[localhost/py315t-agent:3.15.3-distroless] 117726091
```

早期对照：未裁剪 slim 为 185,449,197 字节；Debian `trixie-slim` 底座为 81,265,866 字节。不同构建层与后续脚本复制会改变最终数字，因此引用最终值。

## V.3 运行时与标准库

两版分别执行：

```bash
podman run --rm <image> python3.15t /usr/local/bin/verify_runtime.py
podman run --rm <image> python3.15t -c \
  'import ssl,sqlite3,ctypes,hashlib,json,asyncio,concurrent.futures; print(ssl.OPENSSL_VERSION, sqlite3.sqlite_version)'
```

结果：

| 检查 | slim | distroless |
|---|---|---|
| `build_supports_ft` | `true` | `true` |
| `gil_enabled` | `false` | `false` |
| `EXT_SUFFIX` | `.cpython-315t-x86_64-linux-gnu.so` | 同左 |
| UID | 65532 | 65532 |
| SSL | OpenSSL 3.5.10 | 同左 |
| SQLite | 3.55.0 | 同左 |
| 其他导入 | ctypes/hashlib/asyncio/concurrent.futures 成功 | 同左 |

这些导入不代表所有第三方包兼容，也不代表 tkinter 可用——后者被有意删除。

## V.4 pip 与可写用户目录

两版均执行：

```bash
python3.15t -m pip install --user --only-binary=:all: packaging==26.4
python3.15t -m pip --version
```

结果：`packaging==26.4` 用户安装成功，pip 26.3 可用。distroless 出现：

```text
Cannot read termcap database;
using dumb terminal settings.
```

随后仍显示 `Successfully installed packaging-26.4`。最终镜像增加 `TERM=dumb`，但没有为了消除该警告恢复完整 terminfo；非交互安装不受影响。

## V.5 隔离、资源、文件与生命周期

早期两版（与最终版仅差入口/probe/默认环境变量等少量内容）在以下参数下完成回归：

```bash
podman run -d --name <name> \
  --cpus=2 --memory=1g --pids-limit=256 \
  --cap-drop ALL --security-opt no-new-privileges \
  --read-only --tmpfs /tmp:rw,size=64m,mode=1777 \
  -v <workspace-volume>:/workspace \
  <image>
```

验证结果：

- inspect：`NanoCpus=2000000000`、`Memory=1073741824`、`PidsLimit=256`；
- UID 65532 可写 `/workspace`；
- `podman cp` 宿主→容器与容器→宿主均成功；
- `podman stop`、`podman start`、再次 exec 与写入成功；
- 新入口下一次 stop：slim 约 1.867 秒，distroless 约 3.185 秒，无 SIGKILL 警告；
- 早期 `sleep infinity` 入口曾在 10 秒后 SIGKILL，故不采用。

最终管理 CLI 另加 `--init` 与 `/home/nonroot` 命名卷，并已在 WSL root Podman 5.7.1 下完成一次真实端到端回归：`run → verify → exec → status → stop → start → stop → rm` 全部退出 0；status 显示 2 CPU、1 GiB、256 PID、只读根，verify 显示 `cpu.max=200000 100000`、`memory.max=1073741824`、GIL=false、UID 65532。测试容器与 `py315t-cli-check-workspace`、`py315t-cli-check-home` 两个卷均已删除。Windows 原生 Podman、Docker 与 rootless Podman 仍需在各自目标环境复跑 V.7。

## V.6 不作为性能结论的一次探针

一次短任务的结果：

```json
{"base_1_thread_s": 0.058, "workers": 4, "elapsed_s": 0.048, "naive_speedup": 1.21}
```

该结果只说明脚本能运行。任务仅数十毫秒，未控制 CPU 频率、宿主机负载、线程启动与调度，也未验证 GIL 回退之外的争用；因此不用于比较镜像、推荐 worker 数或宣称 no-GIL 加速。

## V.7 目标环境首次复跑清单

在 Docker 或 Podman 的实际宿主中，从 `examples/` 执行：

```bash
python agent_container.py --runtime <docker|podman> build --variant slim
python agent_container.py --runtime <docker|podman> run --name py315t-first-check
python agent_container.py --runtime <docker|podman> verify py315t-first-check
python agent_container.py --runtime <docker|podman> status py315t-first-check
python agent_container.py --runtime <docker|podman> exec py315t-first-check -- \
  python3.15t -c "import ssl, sqlite3; print('deps-ok')"
python agent_container.py --runtime <docker|podman> cp \
  py315t-first-check:/workspace/<existing-file> ./  # 先在容器内生成文件再 cp
python agent_container.py --runtime <docker|podman> stop py315t-first-check --time 10
python agent_container.py --runtime <docker|podman> start py315t-first-check
python agent_container.py --runtime <docker|podman> stop py315t-first-check --time 10
python agent_container.py --runtime <docker|podman> rm py315t-first-check
```

还应：

1. 在只读根下重建容器并测试 pip 用户安装到 home 卷；
2. 用真实应用入口导入全部依赖后检查 GIL；
3. 对 `/workspace` 做一次双向 cp（不要复制不存在的文件）；
4. 用 `--network none` 跑离线任务，确认没有隐式网络依赖；
5. 在 arm64 上重跑构建与 `verify_runtime.py`；
6. 若使用 rootless Podman，核对 UID 映射、SELinux 标签和 bind mount 权限。

## V.8 未验证项与范围排除

下列项目的执行步骤、通过条件与证据格式见[未验证场景测试计划](unverified-scenarios-test-plan.md)。首轮执行后的实际状态以[测试执行报告](test-execution-20261210.md)和[首页支持矩阵](../index.md#support-matrix)为准；本页保留早期未验证清单的历史边界：

- Docker Engine、Docker Compose、Docker Desktop 与 Windows 原生 Podman 尚未验证；
- rootless Podman 已完成运行/命名卷样本，但资源限制与完整部署未验证；
- arm64/aarch64 尚未实际运行；
- 动态 musl/Alpine 的 Python、pip、SSL/SQLite 与 numpy 已在首轮执行报告中验证，完整业务依赖仍未验证；**全静态 musl 已明确列为不支持/范围排除，不再是“待测后默认支持”**；
- Windows 容器属于范围外；GPU 仅验证设备透传，完整 CUDA/torch 尚未验证；
- numpy/pandas 仅覆盖样本，torch 与具体业务负载未完成；
- 并发正确性、资源耗尽、信号清理与 Registry 分发只覆盖报告所列子项；
- 多租户强隔离、远程控制面、认证授权与审计未完成；
- Registry 压缩层大小与 Grype 扫描已有结果，签名验证、完整 SBOM、漏洞处置和无缓存拉取计时未完成。
