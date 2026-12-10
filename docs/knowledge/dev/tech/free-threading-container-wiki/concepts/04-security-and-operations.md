---
type: Concept
title: "安全边界与容器运维"
category: tech
status: verified
date: 2026-12-10
source: "https://docs.docker.com/engine/security/ | https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/concepts/04-security-and-operations.toml"
---
# 04 安全边界与运维：隔离、资源、网络和故障排查

> 读完你会知道：哪些默认参数只是起点，哪些风险不会因为“跑在容器里”自动消失，以及常见失败如何定位。

## 4.1 不建议挂载容器 socket

Docker 官方与 OWASP 都把 daemon socket 视为高权限入口：能控制它的主体可以启动挂载宿主机根目录的容器，从而绕过文件系统隔离（F-024、F-025）。Podman rootful socket 与具有等价能力的 API 也应按高权限控制面对待。

因此本方案：

- **不**把 `/var/run/docker.sock`、`/run/podman/podman.sock` 或 Windows named pipe 挂进任务容器；
- **不**在容器内安装 Docker/Podman CLI 来“自管理兄弟容器”；
- **不**使用 `--privileged`、宿主机 PID/网络命名空间或根目录 bind mount；
- 由宿主机 agent/编排器持有 CLI 调用权，并限制可执行的操作与容器名。

如果业务确实需要在容器内构建镜像，应把它拆成独立的、短时的 CI 任务，使用专用构建器、最小凭证和缓存；不要把该权限交给处理不可信输入的常驻 agent。

## 4.2 文件权限与持久化

镜像内使用 UID/GID `65532`，与 distroless `nonroot` 约定对齐。`/workspace` 与 `/home/nonroot` 在构建阶段已设为该 UID，命名卷首次挂载时会复制目录所有权；本次 Docker 语义下的命名卷与 Podman root 连接实测可写（E-006、E-007），rootless Podman 仍需在目标机器复验。

| 挂载类型 | 优点 | 注意事项 |
|---|---|---|
| 命名卷 | 引擎管理，首次复制镜像目录权限，适合 agent 任务 | 删除容器不会自动删卷；需单独制定保留/清理策略 |
| bind mount | 宿主项目目录直接可见，适合开发 | UID 映射、SELinux labels、Windows/WSL 权限与性能因平台而异 |
| tmpfs `/tmp` | 临时文件不落容器可写层，重启消失 | 容量 64 MiB，大临时文件需调大或改用工作区卷 |
| 只读根 | 防止任务修改 `/opt/python`、系统配置和容器内应用 | 必须给 `/tmp`、home、workspace 单独可写挂载 |

不要把整个宿主机 home、SSH 目录、云凭证目录或项目父目录挂入 `/workspace`。只挂任务所需的最小子目录，并优先把密钥通过短期、最小范围的机制注入，而不是写进镜像或 compose 文件。

## 4.3 资源限额要按任务调整

默认 `--cpus 2 --memory 1g --pids-limit 256` 只是保守示例，不是 Python 3.15t 的官方推荐值。

- **内存**：FT 相对 GIL 构建有额外对象头、延迟回收和分配器碎片开销；上游记录的约 +15～20% 是特定基准均值。给真实任务留峰值余量，并观察 OOM 与 RSS。
- **CPU**：`os.cpu_count()` 可能返回宿主机/虚拟机的 16，而容器 quota 只有 2。不要直接把它作为线程池大小。读取 cgroup v2 的 `/sys/fs/cgroup/cpu.max`（本次探针可见），或由编排器显式传入 `WORKERS`。
- **PID**：Linux 的 PID limit 也约束线程数。创建大量线程、子进程或线程池时，256 可能不足；应提高到与任务模型匹配的值，而不是直接取消限制。
- **停止宽限**：`--time 10` 后运行时会 SIGKILL。任务需要落盘/清理时，应捕获 SIGTERM、停止接收新任务、关闭线程池并设置更长超时；入口本身只负责等待信号，不知道业务清理逻辑。

一个简单的 quota 读取示例（仅 cgroup v2）：

```python
from pathlib import Path

def cpu_quota(default=1):
    try:
        quota, period = Path("/sys/fs/cgroup/cpu.max").read_text().split()
        return default if quota == "max" else max(1, int(quota) // int(period))
    except (OSError, ValueError):
        return default
```

这只是下限近似：配额可能非整数，实际并行度还要受 CPU 亲和性、I/O 与 GIL 回退影响。

## 4.4 网络与供应链

| 场景 | 建议 |
|---|---|
| 纯离线计算 | `--network none`，依赖在构建阶段装入或使用本地 wheelhouse |
| 需要访问包索引/API | 默认 bridge，配合企业代理、域名策略和短期凭证；不要默认开放宿主网络 |
| 提供 HTTP 服务 | 不直接发布到 `0.0.0.0`；绑定 `127.0.0.1` 或置于受控反向代理后，补认证、TLS、超时与请求体限制 |
| 处理不可信代码 | 容器不是强多租户边界；需要更强隔离时使用 microVM、专用沙箱节点、seccomp/AppArmor/SELinux 策略与独立凭证域 |

供应链方面：

- PBS 资产已固定 release 与 SHA-256；基础镜像标签仍应在生产中固定 digest。
- `pip install` 默认会解析依赖与执行构建逻辑；优先使用 wheel、锁文件、私有索引与 `--require-hashes`（适用时）。
- 定期重建以获得 Debian、Python 与依赖的安全修复；不可变版本标签不等于永久安全。
- 记录镜像 digest、PBS release、依赖锁和构建时间，便于复现与撤回。

## 4.5 常见故障速查

| 现象 | 优先检查 | 处置 |
|---|---|---|
| `docker pull python:3.15t` / `python:3.15t-slim` 不存在 | 误把需求 issue 当官方已发布标签 | 用本包 PBS 镜像，或先查官方 `versions.json` 是否已新增 |
| `Py_GIL_DISABLED` 为 `None`/0 | 用了常规 Python 或错误的 `python` 可执行文件 | 检查 `which python3.15t`、`sys.executable`、PATH 与基础镜像 |
| 构建支持 FT，但 `_is_gil_enabled()` 为 True | 显式 `PYTHON_GIL=1`、`-X gil=1`，或导入未声明支持的扩展 | 检查环境与启动参数；逐模块导入定位第一个回退包；不要盲目强制 `PYTHON_GIL=0` |
| 强制 `PYTHON_GIL=0` 后扩展崩溃 | 绕过了扩展的自动安全回退 | 取消强制覆盖，换用已适配版本或隔离该依赖；由扩展作者修复线程安全 |
| 找不到 `cp315t`/`abi3t` wheel | 依赖尚未发布 FT wheel，或架构/平台不匹配 | `pip download --only-binary=:all:` 核查；源码构建需编译工具；必要时留在 GIL/多进程方案 |
| 非 root 下 pip 装到意外位置或只读报错 | HOME/PYTHONUSERBASE 不可写，或 PATH 未含用户 bin | 使用本镜像的 home 卷；确认 `HOME=<非 root 用户 home>`、`PYTHONUSERBASE=<对应用户 home>/.local`，并与 Containerfile 实际配置一致 |
| distroless 没有 `sh`/`bash` | 该变体刻意不含 shell | 用 `docker/podman cp` 与 `exec python3.15t ...`；需要 shell 时改用 slim |
| distroless pip 提示 termcap 无法读取 | 缺少终端数据库 | 非交互场景可忽略；镜像已设 `TERM=dumb`，仍需要时恢复 terminfo 或关闭进度输出 |
| `podman build` 忽略 HEALTHCHECK | OCI 镜像格式不支持该内嵌字段 | 在 compose/编排层定义健康检查，或外部定期执行 `verify_runtime.py`（E-012） |
| `stop` 等待 10 秒后 SIGKILL | PID 1 不处理 SIGTERM，或业务清理未完成 | 使用本包信号入口与 `--init`；为业务注册清理并增加停止超时 |
| bind mount 内无法写 | 宿主 UID/权限、SELinux 标签或 Windows 共享权限 | 先最小化挂载目录，核对 UID 映射与宿主权限；不要简单改为 `--privileged` 或 chmod 777 |
| Windows 上 Podman 无法连接 | machine 未启动、用户配置目录权限或 WSL 后端异常 | 先在宿主修复 `podman info`/`podman machine list`；不要把 CLI 失败误判为镜像问题 |
| 4 线程没有加速 | GIL 回退、CPU quota、共享热点、任务过短或 I/O 瓶颈 | 先验证 GIL 与 quota，再用足够长且可分片的负载测；参考上游性能章节 |

## 4.6 上线前检查清单

- [ ] 镜像来源、PBS SHA-256、基础镜像 digest 与依赖锁已记录；
- [ ] 容器以非 root 运行，UID 不是 0；
- [ ] 未挂载容器 socket、宿主根目录、敏感凭证或宿主 PID/网络命名空间；
- [ ] 只读根、`cap-drop ALL`、`no-new-privileges`、临时目录与资源限制已启用；
- [ ] `/workspace` 与 home 的写权限符合预期，数据卷有备份/保留/删除策略；
- [ ] 以真实依赖导入后验证 GIL 状态，并记录任何回退；
- [ ] 以真实业务负载验证结果正确性、峰值内存、CPU quota 与停止清理；
- [ ] 日志不含密钥、个人数据或不受控的大段对象内容；
- [ ] 镜像更新、漏洞响应与容器重建流程已有负责人。

---

- 上一篇 [Agent 管理接口](03-agent-container-management.md)｜下一篇 [选型与验收](05-selection-and-verification.md)
- 返回 [知识包总览](../index.md)
