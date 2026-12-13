---
id: "native-dev-passthrough-and-combos"
title: "透传、GPU、torch-gpu、GUI、USB 组合指南"
source: "README.md#运行时组合叠加层opt-in正交维度"
---
# 运行时组合：透传、GPU、torch-gpu、GUI、USB

五维能力中 **torch 是构建期维度**（改镜像内容，须 `native.build`），
**GPU / 透传 / GUI / USB / 离线是运行期维度**（只改 compose 文件集，零重建）。
除 torch 外五个运行期维度**全部正交**，可任意组合；组合只叠加覆盖文件，
镜像内容不变（透传形态以 `podman tag` 复制同镜像 ID，零额外空间；
镜像重建后透传 tag 由内核比对 ID 自动重新收敛，见组合 B）。

## 维度速查

| 维度 | 开关 | 叠加文件 | 默认 |
|---|---|---|---|
| GPU | `up --gpu` | [`compose.gpu.yaml`](../compose.gpu.yaml) 或 [`compose.gpu.wsl.yaml`](../compose.gpu.wsl.yaml)（**互斥，内核按形态二选一**） | 关（零设备透传，仅基底 `/dev/fuse`） |
| 透传 | `up --passthrough` | [`compose.passthrough.yaml`](../compose.passthrough.yaml) | 关（bridge 网络 + 端口映射） |
| GUI | `up --gui`（X11/TCP 需 `--passthrough --gui`） | [`compose.passthrough.gui.yaml`](../compose.passthrough.gui.yaml)（Wayland）+ 按探测追加 [`compose.passthrough.gui.x11.yaml`](../compose.passthrough.gui.x11.yaml)（X11 unix）/ [`compose.passthrough.gui.x11.tcp.yaml`](../compose.passthrough.gui.x11.tcp.yaml)（X11/TCP，仅 host 形态） | 关（零显示 socket/cookie 挂载） |
| USB | `up --usb` | [`compose.passthrough.usb.yaml`](../compose.passthrough.usb.yaml) | 关 |
| torch | `build --torch cpu\|cu130` | 镜像内容（build args） | 关（不含 torch） |

## 组合矩阵

`up` 恒 `up -d --no-build`；文件加载顺序固定为 **base → GPU → 透传 → GUI（Wayland → X11）→ USB**
（内核 `compose_config_files_label()` 生成文件集标签，preflight 精确比对）：

| 命令 | 实际文件集 | 网络形态 | 端口 |
|---|---|---|---|
| `invoke native.up` | compose.yaml | bridge | SSH 2223 / Jupyter 8890 |
| `invoke native.up --gpu` | compose + gpu/.gpu.wsl | bridge | 2223 / 8890 |
| `invoke native.up --gui` | compose + gui（+ gui.x11，按探测） | bridge | 2223 / 8890 |
| `invoke native.up --passthrough` | compose + passthrough | **host** | SSH 2223 / **Jupyter 固定 8888** |
| `invoke native.up --usb` | compose + usb | bridge | 2223 / 8890 |
| `invoke native.up --gpu --usb` | compose + gpu/.gpu.wsl + usb | bridge | 2223 / 8890 |
| `invoke native.up --gui --usb` | compose + gui（+x11）+ usb | bridge | 2223 / 8890 |
| `invoke native.up --passthrough --gui` | compose + passthrough + gui（+x11） | host | 2223 / 8888 |
| `invoke native.up --passthrough --usb` | compose + passthrough + usb | host | 2223 / 8888 |
| `invoke native.up --passthrough --gpu` | compose + passthrough + gpu/.gpu.wsl | host | 2223 / 8888 |
| `invoke native.up --passthrough --gpu --gui --usb` | 全家桶 | host | 2223 / 8888 |
| 上述任一 `+ --offline` | 同左 | 同左 | 离线只禁构建，与设备探测零耦合 |

- **透传与 GPU 正交**：passthrough 层写 `network_mode: host` + `ports: !reset []`，
  GPU/USB 层写 `devices`/`volumes` 追加，字段不重叠，合并不冲突。
- **GUI 与网络形态正交**：GUI 层只追加 `volumes` + `environment`，**bridge 形态
  即可用**（Jupyter 仍 8890），不要求 `--passthrough`；与 D-Bus 层共用容器内
  `/tmp/runtime-user` 目录但文件名不冲突（`wayland-0` vs `bus`）。
- **GPU 与 USB 正交**：两者均为 `devices` 追加合并（podman-compose 多文件 list
  语义），不同设备路径互不干扰；基座 `/dev/fuse` 自动保留。
- **GUI 两通道内部按探测加载**：Wayland 与 X11 socket 各自独立，宿主只具备一个
  时只挂对应一层；由 `resolve_gui` 在 daemon 宿主探测后决定，缺源文件不会下发。
- **GPU 三形态内部互斥**：`compose.gpu.yaml` 与 `compose.gpu.wsl.yaml` 不可同载
  （devices 重复），由 `resolve_gpu_device` 按探测结果单选。详见
  [04 GPU 与 torch](04-gpu-and-torch.md)。

## 组合 A：torch-gpu（cu130 镜像 + GPU 透传）

> torch 装进**镜像**（base env `/opt/conda`），设备透传是**运行期**动作，
> 两步都要做，缺一不可。

```bash
# ① 构建期：cu130 形态镜像（含 torch 2.14.0 + nvcc 13.4.92 工具链）
invoke native.build --torch cu130
# ② 运行期：起栈并透传 GPU（WSL2 自动 compose.gpu.wsl.yaml 三 bind）
invoke native.down && invoke native.up --gpu
# ③ 验证：看设备枚举，而非只看库加载
podman-compose exec native /opt/conda/bin/python -c \
  "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"
# → 2.14.0 13.0 True
```

要点（详见 [04](04-gpu-and-torch.md)）：

- **WSL2 最小充分条件 = 三条 bind 齐备**：`/dev/dxg` + `libcuda.so.1` +
  `libdxcore.so` + `/usr/lib/wsl/drivers` 缺一即 `cuInit=100`
  （CUDA_ERROR_NO_DEVICE）；只验 `CDLL("libcuda.so.1")` 会把 NO_DEVICE 误判为成功。
- **改 flavor 后必须「重建镜像 + 重建容器」两步**：`up` 恒 `--no-build` 且
  podman-compose 配置哈希不含镜像 digest，只跑 `up` 会静默绑定旧镜像。
- **nvcc 与 torch 不同轨**（C25）：编译器 13.4.92 vs torch CUDA 13.0 运行时，
  系 Ubuntu 26.04 基座约束；`-arch` 需按设备指（本机 RTX 5050 Laptop，sm_120）。
- **离线组合**（两阶段）：有网 `native.build --torch cu130 && native.save` →
  无网 `native.load --path <归档>` → `native.up --gpu --offline`。归档名带
  `-torch-cu130-` 形态段（C20），`load` 按形态过滤防导错。

## 组合 B：透传（host 网络 + D-Bus）

```bash
invoke native.up --passthrough        # host 网络 + D-Bus 会话总线（只读）
invoke native.up --passthrough --usb  # 主层 + USB
```

- **端口变化**：host 形态无端口映射——Jupyter **固定 8888**（`ports: !reset []`），
  SSH 经 `HOST_NET_SSHD_PORT`（默认 2223）。
- **镜像切换**：透传栈用 `NATIVE_PASSTHROUGH_IMAGE_TAG`
  （`:passthrough` tag）。内核在每次 up/smoke 时比对透传 tag 与基础 tag 的
  **镜像 ID**：缺失则 `podman tag` 派生，ID 不一致（镜像重建后透传 tag 陈旧）
  则重新打 tag 收敛——保证两 tag 永远指向同一镜像（同 ID 零空间）。
- **门禁**（invoke 已前置为中文 fail-fast）：`test -S` D-Bus socket；
  `ss -lnt` 查 8888/2223 占用；资源缺失即 fail-fast，不会得到启动后诡异的容器。
- **与 GPU 组合**：`--passthrough --gpu` 正交可用；WSL2 下 GPU 仍自动走
  `compose.gpu.wsl.yaml`（host 网络不改设备形态判定）。

## 组合 C：USB

```bash
invoke native.up --usb                # bridge 网络 + USB（USB 可单独用）
invoke native.up --passthrough --usb  # host 网络 + USB
```

- **WSL2 前提**：宿主默认无 `/dev/bus/usb`，先在 Windows 管理员 PowerShell 把设备
  转发进 podman-machine-default。`usbipd list` 若报 `The service is currently not
  running`，先 `sc.exe start usbipd`（依赖内核驱动 VBoxUsbMon 由 usbipd-win
  安装包自带、随服务自动加载；重启亦可恢复）：

  ```powershell
  usbipd list
  usbipd bind --busid <BUSID>       # 一次；需管理员，装有火绒安全时加 --force（未知过滤器 hrdevmon）
  usbipd attach --wsl podman-machine-default --busid <BUSID>   # 每次会话；不需管理员
  ```

- **门禁**：`test -e /dev/bus/usb`；可用 `USB_DEVICE=/dev/bus/usb/001/002`
  收敛到单设备。与 GPU 叠加时 USB 与 GPU 设备互不冲突。

## 组合 D：GUI（Wayland/X11 显示转发）

```bash
invoke native.up --gui                 # bridge 形态 + GUI（Wayland/X11 unix，Jupyter 仍 8890）
invoke native.up --gui --passthrough   # host 形态 + GUI（Jupyter 8888；SSH 远程 X11/TCP 需此组合）
invoke native.up --gui --gpu           # GUI + GPU（容器内 GL/CUDA 与显示同栈）
```

`--gui` 在 **daemon 宿主**（podman machine / WSL2 发行版）探测两条显示通道，
命中几层挂几层，**任一命中即放行**：

| 通道 | 宿主探测序（前者命中即停） | 容器内落点 / 环境变量 |
|---|---|---|
| Wayland | 显式 `$HOST_XDG_RUNTIME_DIR/$HOST_WAYLAND_DISPLAY` → **会话动态目录** `$XDG_RUNTIME_DIR/<display>`（或 `/run/user/$(id -u)`，UID 不写死）→ `/mnt/wslg/runtime-dir/wayland-0` → `/run/user/1000/wayland-0`（历史兜底） | socket → `/tmp/runtime-user/<display>`；`XDG_RUNTIME_DIR=/tmp/runtime-user`、`WAYLAND_DISPLAY` |
| X11 unix（XWayland） | 显式 `$GUI_X11_SOCKETDIR` → 会话动态目录/.X11-unix → `/mnt/wslg/.X11-unix` → `/tmp/.X11-unix`（目录内须有 `X<n>`） | 目录 → `/tmp/.X11-unix`；`DISPLAY=:n`（`GUI_DISPLAY` 可改） |
| X11/TCP（`ssh -X` 转发） | 会话 `$DISPLAY` 或 `$GUI_X11_TCP_DISPLAY`（只接受 `localhost/127.0.0.1/::1`，显示号 0–99）→ 探活 `127.0.0.1:60<n>`；**unix 命中则跳过** | 不挂 socket；cookie 文件 → `/tmp/runtime-user/gui-xauthority`；`DISPLAY=127.0.0.1:n`、`XAUTHORITY=...`。**仅 host 形态** |

WSL2（Windows 11）下两通道由 WSLg 恒定提供（2026-09-23 真机实证
`/mnt/wslg/runtime-dir/wayland-0` 与 `/mnt/wslg/.X11-unix/X0` 均为 0777 socket），
无需任何手动配置；**Windows 10 不含 WSLg**。物理 Linux：Wayland 设
`HOST_XDG_RUNTIME_DIR=$XDG_RUNTIME_DIR`；X11 另需在宿主 `xhost local:root`
放行（WSLg 的 X server 默认免认证）。

**SSH 远程（`ssh -X`/`ssh -Y`，无本地桌面）**：daemon 宿主没有
`.X11-unix` socket，sshd 把 X11 转发到宿主 loopback 的 `127.0.0.1:60<n>`
（n 为显示号）。该端口 bridge 容器不可路由，**必须用 host 形态**：

```bash
ssh -X user@host                      # 先以 X11 转发登录（sshd 写 cookie 到 ~/.Xauthority）
invoke native.up --passthrough --gui  # 内核自动探测 $DISPLAY 并注入 xauth cookie
# 或显式指定：
GUI_X11_TCP_DISPLAY=127.0.0.1:11 GUI_XAUTHORITY_FILE=/path/xauth \
  invoke native.up --passthrough --gui
```

内核从本机 `~/.Xauthority` 抽取该显示号条目，重编码为只含单条 FamilyWild 记录
的最小授权文件（不转发完整 `.Xauthority`），落 `$XDG_RUNTIME_DIR/gui-xauthority-<n>`。
注意 **TCP 可连不等于 X 可用**——SSH 会话退出后转发 proxy 可能残留 LISTEN 但
握手被重置；此时门禁按「失效会话」处理并列出当前活跃的 `60xx`，重新 `ssh -X`
登录即可（自检：`ss -lnt | grep 60`）。

容器内三行验证（免额外装包，AF_UNIX 能连上即转发到位）：

```bash
podman-compose exec native bash -lc 'printenv WAYLAND_DISPLAY DISPLAY XDG_RUNTIME_DIR'
podman-compose exec native python3 -c "import socket; s=socket.socket(socket.AF_UNIX); s.connect(\"/tmp/runtime-user/wayland-0\"); print(\"wayland OK\")"
podman-compose exec native python3 -c "import socket; s=socket(socket.AF_UNIX); s.connect(\"/tmp/.X11-unix/X0\"); print(\"x11 OK\")"
```

真正弹窗体需镜像内有 GUI 客户端——**native-dev 已内置 tkinter**（base env
Tk 8.6 运行时 + X11 客户端库，Layer 4.5 从基底深度清理中恢复），可直接弹窗：

```bash
podman-compose exec native /opt/conda/bin/python -c \
  "import tkinter as tk; r=tk.Tk(); r.title('native-dev GUI'); tk.Label(r, text='GUI OK').pack(); r.mainloop()"
```

其余 GUI 客户端（如 `xeyes`）仍可自行 `apt install x11-apps`；
JupyterLab 交互绘图（matplotlib 等）不受影响、无需 `--gui`。

- **安全边界**：两个 socket 都允许容器进程接入宿主桌面会话（截屏、输入注入面），
  X11/TCP 的 cookie 是进入宿主 X 会话的凭据——内核只接受 loopback 目标、只下发
  单显示号的 FamilyWild 最小 cookie，与 USB/D-Bus 同级——**仅用于可信镜像**，默认全关。
- **与根 `invoke run --wayland` 的关系**：根路径只挂 Wayland 单通道
  （`--wayland`）；栈侧 `--gui` 是其超集（Wayland + X11 按探测双通道），
  文件名对齐构建端 `compose.passthrough.gui.yaml`，语义对照见 client
  [09 运行时透传](../../../docs/09-passthrough.md)。

## 组合 E：全家桶

```bash
invoke native.up --passthrough --gpu --gui --usb
```

host 网络 + D-Bus + GPU（WSL2 三 bind）+ GUI（WSLg 双通道）+ USB 一次到位；
镜像仍是同一个（透传 tag 由 `podman tag` 派生）。`--offline` 可与上述任意组合叠加。

## 组合排障

| 现象 | 处理 |
|---|---|
| `--passthrough` 后浏览器连 8890 无响应 | host 形态 Jupyter **固定 8888**，8890 不发布 |
| `--passthrough` 起栈报端口占用（exit 125） | `ss -lnt` 查 8888/2223；invoke 门禁已前置，裸 compose 需自查 |
| 已重建镜像（修复已入 `:latest`）但透传栈行为仍旧（如仍报 `libtk8.6.so` 缺失） | 透传 tag 是独立指针，旧版内核「tag 存在即沿用」导致其停留在重建前镜像。现版 `ensure_passthrough_tag` 每次比对两 tag 镜像 ID、不一致自动重打，up 检测到陈旧收敛后以 `--force-recreate` 重建容器（重打 tag 不触容器，普通 up 不比对镜像 ID；重建仅丢容器层状态，bind 挂载不受影响）；手动收敛：`podman tag localhost/native-dev:latest localhost/native-dev:passthrough && invoke native.down && invoke native.up --passthrough ...` |
| 重复 `up --passthrough` 报「端口已被占用：8888, 2223」 | **不是冲突**——占用者就是本栈正在运行的 host 形态容器。invoke 门禁（`resolve_passthrough`）识别此幂等场景后放行，交 podman-compose 处理（文件集无变化=no-op，组合旗标变化=自动 recreate）；强制重建用 `invoke native.down && invoke native.up --passthrough ...`。若仍被拦说明占用者是其他进程，按上一行处理 |
| D-Bus 挂载报源不存在 / 门禁报「未探测到会话总线 socket」 | invoke 已按 `$DBUS_SESSION_BUS_ADDRESS`(unix:path=) → `$XDG_RUNTIME_DIR/bus` → `/run/user/$(id -u)/bus` 自动探测（**UID 随宿主而变，未必是 1000**）；仍失败时把宿主会话总线实际路径写 `DBUS_SESSION_BUS_PATH`，或改用系统总线 `/run/dbus/system_bus_socket`（socket 类源**绝不自动创建**，`create_host_path: false`） |
| 容器内 `PodmanClient.from_env()` 报 `FileNotFoundError`（uds.py connect）/ 日志见 `newuidmap: write to uid_map failed` | C-I5：宿主 rootless podman socket 直通**默认关闭**（B-scheme，与 `--passthrough` 无关）——容器内默认无宿主 socket、会回退自建 daemon，嵌套 userns 下必然出现上述错误。需要复用宿主 daemon 时显式开启：`.env` 设 `HOST_PODMAN_SOCK=auto`（invoke 按 `PODMAN_RUNTIME_UID` → `$XDG_RUNTIME_DIR` → `id -u` 推导并追加 `compose.host-sock.yaml`）或绝对路径。开启后 invoke up 执行**三级自愈**：① WSL 裸启动发行版先拉起嵌套 systemd 用户会话（`ensure_wsl_user_session`，以 **bus** 为唯一判据——socket 亦可由③独立产出，旧「bus OR socket」判据曾造成半会话死锁：③产 socket 后会话自愈被跳过、bus 永久缺失，2026-09-28 修）；② 免提权 `systemctl --user start podman.socket`；③ 兜底 `podman system service` 常驻拉起（socket 补 0660 对齐单元 SocketMode）。仍失败按三步：① `systemctl --user status podman.socket`（未运行则 `systemctl --user start podman.socket`）；② 路径核对——物理机 UID 随宿主而变（本机 1006，缺省值 1000 只对应 WSL2 惯例），在 `.env` 写 `HOST_PODMAN_SOCK=/run/user/$(id -u)/podman/podman.sock`；③ 重启后失效：`sudo loginctl enable-linger "$USER"`。裸 podman-compose 须手动 `-f compose.host-sock.yaml`，路径错误会在挂载期硬失败（`create_host_path: false`，有意保护，勿改成自动建路径）。容器内实测：`python3 -c "from podman import PodmanClient; print(len(PodmanClient.from_env().containers.list(all=True)))"`；开启后启动日志应见 `[B-scheme][AUDIT]` 高风险告警、`[B-scheme] Host podman socket linked` 与 `[OK] devuser can read/write host podman socket`，且无 DinP 回退行 |
| `--usb` 报 `/dev/bus/usb` 不存在 | WSL2 先 usbipd-win attach（见组合 C）；物理机 `lsusb` 核对 |
| `--gui` 报「未探测到 Wayland/X11 任一通道」 | WSL2：`wsl -d podman-machine-default -- ls /mnt/wslg/runtime-dir/wayland-0 /mnt/wslg/.X11-unix/X0` 核对；两者皆无说明 WSLg 未运行（Windows 10 不支持；Win11 被禁用时在 `.wslconfig` 开 GUI 支持后 `wsl --shutdown` 重进）。物理 Linux：`HOST_XDG_RUNTIME_DIR=$XDG_RUNTIME_DIR` |
| 容器内 GUI 客户端报 `cannot open display` / `Connection refused` | socket 已挂但宿主 X server 拒绝连接：物理 Linux 需宿主 `xhost local:root`（WSLg 免认证、不应出现）；`printenv DISPLAY` 与 socket 编号核对（`X1` 对应 `:1`，用 `GUI_DISPLAY=:1`） |
| `podman-compose` 裸跑 GUI 层报挂载源不存在（exit 125） | 裸 compose 不做探测，缺省走 WSLg 路径；非 WSLg 宿主须显式 `GUI_WAYLAND_SOCKET`/`GUI_X11_SOCKETDIR`，或直接用 `invoke native.up --gui`（自动探测 + fail-fast） |
| `usbipd list` 报 `service not running` + `Unknown USB filter 'hrdevmon'` | 两个独立根因：**服务未启动**——管理员 PowerShell 执行 `sc.exe start usbipd`（依赖驱动 VBoxUsbMon 由 usbipd-win 自带、随服务自动加载，重启亦可恢复；无需装 VirtualBox）；**hrdevmon**——火绒安全（Huorong）设备监控过滤器挂在 USB 设备类，对 list 无害，`usbipd bind --busid <BUSID> --force` 即可绕过 |
| `--gpu` 容器内 `torch.cuda.is_available()` 恒 False | 先跑 04 文档的设备枚举验证（`cuInit`/`cuDeviceGetCount`）区分库缺失与 NO_DEVICE；WSL2 核对三条 bind 是否齐备 |
| 镜像装过 torch 但容器内 `import torch` 失败 | 改 flavor 后只跑了 `up` 没重建镜像/容器，见组合 A「两步」 |
| 多平面交替后端口冲突 | 见 [06 排障速查](06-troubleshooting.md) W-I10 行；日常纪律：同一栈固定单一控制平面 |

## 相关文档

- [04 GPU 与 torch](04-gpu-and-torch.md)：GPU 三形态细节、torch 形态与 nvcc 工具链
- [05 参数与栈关系](05-params-and-relations.md)：全部 compose 插值/.env 键定义
- [06 排障速查](06-troubleshooting.md)：单维能力排障总表
- [03 离线交付](03-offline-delivery.md)：`--offline` 语义与两阶段归档流程
