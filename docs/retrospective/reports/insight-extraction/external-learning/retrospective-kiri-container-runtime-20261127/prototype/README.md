# pyctr prototype

一个"教学尺寸"的容器运行时骨架，用来验证 [04-python-blueprint.md](../04-python-blueprint.md) 里哪些部分 Python 真能做。

## 已验证

- 全部模块语法编译通过（Python 3.11）。
- 9 项单测：8 通过，1 项在 Windows 跳过（创建符号链接需要开发者模式）。
- `registry.py` 的镜像引用解析、token 认证流程、manifest 平台选择已按 Docker Registry v2 规范实现，但未对真实 registry 跑通。
- `layers.py` 的 whiteout / opaque / 路径逃逸逻辑有单测覆盖。

## 未验证

- `linux.py` 的 clone3 / mount / pivot_root / seccomp 路径未在 Linux 实机执行。
- `runtime.py` 的 overlay 组装、cgroup 限额、日志转发未在 Linux 实机执行。
- `api.py` 未与官方 `docker` CLI 对接过。

> 这不是"能用的容器运行时"，是"可以照着改的原型"。生产请使用 runc / youki / crun。

## 在 Linux 上运行

前置：Linux 内核 ≥5.7（`CLONE_INTO_CGROUP`），root，cgroup v2，overlayfs。

```bash
cd prototype
sudo python3 -m pyctr --data-dir /var/lib/pyctr pull alpine:3.20
sudo python3 -m pyctr --data-dir /var/lib/pyctr run alpine:3.20 /bin/sh -c 'echo ok'
```

起 API 并用官方 CLI：

```bash
sudo python3 -m pyctr --data-dir /var/lib/pyctr daemon --socket /run/pyctr/docker.sock
docker -H unix:///run/pyctr/docker.sock create --name demo alpine:3.20 /bin/echo hi
docker -H unix:///run/pyctr/docker.sock start demo
docker -H unix:///run/pyctr/docker.sock wait demo
docker -H unix:///run/pyctr/docker.sock logs demo
docker -H unix:///run/pyctr/docker.sock rm demo
```

`docker run` 需要 `attach`（M3 未实现），请先用 create/start 组合。

## 单元测试（任意 OS）

```bash
cd prototype
python -m unittest discover -s tests -v
```

## 目录

| 文件 | 作用 |
|---|---|
| `pyctr/registry.py` | OCI Registry v2 客户端、摘要校验 |
| `pyctr/layers.py` | 层解包、whiteout、逃逸审计 |
| `pyctr/linux.py` | ctypes 系统调用封装 |
| `pyctr/cgroup.py` | cgroup v2 限额 |
| `pyctr/runtime.py` | 容器生命周期（无 shim） |
| `pyctr/api.py` | Docker Engine API 子集 |
| `pyctr/cli.py` | 命令行入口 |

## 已知简化

1. 网络为独立 netns（无 veth，等同 --network none），未实现 bridge/端口映射。
2. seccomp 是黑名单，不是安全边界。
3. `/images/create` 在拉取完成后一次性输出 JSON 行，不是真实进度流。
4. `attach` / `exec` 未实现。
5. 状态存 JSON 文件，未做并发压测。
