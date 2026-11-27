# pyctr-podman prototype (delta)

这是 Podman 形状的增量原型：**无全局 daemon**，每次 CLI 调用即进程；detach 后每个容器留一个 monitor（conmon 形状）。

## 与 Kiri 原型的关系

本目录不是独立包，只包含两个增量文件：

- `pyctr/daemonless.py`：状态目录、flock、detach 启动、ps/logs/stop/rm。
- `pyctr/monitor.py`：conmon 形状的 Python monitor（cgroup + clone3 + 日志 + 退出码）。

其余模块（`registry.py`、`layers.py`、`linux.py`、`cgroup.py`、`runtime.py`、`api.py`）复用 Kiri 报告的原型：

```bash
cp -r ../../retrospective-kiri-container-runtime-20261127/prototype/pyctr ./pyctr-base
cp pyctr/daemonless.py pyctr/monitor.py ./pyctr-base/pyctr/
```

## 已验证

- 两个模块语法编译通过（Python 3.11）。
- 4 项单测通过：状态创建/列表、原子更新、删除、空日志。
- 单测会自动组装"Kiri 原型 + 增量文件"的临时包，验证合并后的导入路径。

## 未验证

- monitor 的真实 clone3/overlay/cgroup 路径未在 Linux 执行。
- 未接入系统 conmon（方案默认路径）。
- 未与 docker CLI / DOCKER_HOST 对接。

## 单元测试（任意 OS）

```bash
cd prototype
python -m unittest discover -s tests -v
```

## Linux 上运行（完成 M1 后）

```bash
# 需要先有 Kiri 原型的完整包
python -m pyctr.cli run -d alpine:3.20 sleep 100
python -m pyctr.cli ps
python -m pyctr.cli logs <id>
python -m pyctr.cli rm <id>
```

## 设计约束

1. 默认 monitor 应为系统 `conmon`；`pyctr.monitor` 只是无 conmon 环境的兜底，每容器约 20–30 MB。
2. 状态写入必须持锁并原子替换；读操作容忍旧版本。
3. 空闲时不应存在任何 pyctr 全局进程。
