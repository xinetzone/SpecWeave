---
type: Reference
title: "未验证场景测试计划"
category: tech
status: draft
date: 2026-12-10
source: "本包 references/local-validation.md 的未验证清单与 index.md 局限声明；测试方法参考 bench-claim-discipline"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/references/unverified-scenarios-test-plan.toml"
---
# 未验证场景测试计划

> **执行状态（2026-12-10）**：首轮已按本计划执行并生成[测试执行报告](test-execution-20261210.md)：1 PASS、17 PARTIAL、4 BLOCKED、2 NOT-APPLICABLE（按完整用例子条件严格计数；局部成功不抵销缺失子项，唯一 PASS 为已排除全静态分支的动态 musl+numpy 范围）。本页保留原始计划与通过条件，作为后续复测基线；表格中的步骤和状态建议不代表当前结果，实际结论以执行报告为准。此前已完成的 WSL root Podman/amd64 证据见[本机实测记录](local-validation.md)，不要重复计入。

## 1. 使用方式

本计划共 **24 个用例**：平台与运行时 8 个、应用/兼容性/性能 5 个、Agent/运维/安全/供应链 11 个。先确定发布目标，再选择用例，避免把所有可选平台都变成上线前置条件。

| 级别 | 何时必须执行 | 包含范围 |
|---|---|---|
| A：应用与生产基线 | 任何真实业务、不可信输入或长期运行的 agent | 真实依赖、GIL 回退、并发正确性、资源/信号、卷、网络、隔离、供应链 |
| B：目标平台兼容 | 声明支持 Docker、Windows 原生 Podman、rootless Podman、arm64 或 Compose 时 | 对应运行时/架构的构建、探针、生命周期与文件权限 |
| C：可选专项 | 需要 musl、Windows 容器、GPU、远程多租户控制面或对外性能承诺时 | 专项环境、驱动、授权、压力与计量 |

执行时遵守三条边界：

1. **不把“容器能启动”当成“业务可用”**：必须导入完整应用依赖、运行真实输入并核对结果。
2. **不在生产容器里做破坏性攻击测试**：socket、特权挂载、OOM、PID 耗尽和强制 GIL 关闭只在一次性测试宿主上进行。
3. **不把原始内部日志写进公开知识包**：代理地址、主机名、路径、凭证、业务数据与镜像仓库认证信息应留在受控测试记录中；公开摘要只保留版本、命令类别、退出码和脱敏结果。

## 2. 执行前冻结输入

每轮测试先记录以下信息，避免把不同镜像或依赖的结果放在一起比较：

```bash
# 运行时与宿主机；按实际平台选择 docker 或 podman
docker version
docker info
podman info

# 镜像 ID、digest 与大小；本地 Size 不是 Registry 压缩下载量
docker image inspect localhost/py315t-agent:3.15.3-slim \
  --format 'id={{.Id}} size={{.Size}}'
podman image inspect localhost/py315t-agent:3.15.3-slim \
  --format 'id={{.Id}} size={{.Size}}'

# 容器内运行时证据
docker run --rm localhost/py315t-agent:3.15.3-slim \
  python3.15t /usr/local/bin/verify_runtime.py
```

同时登记：

- Containerfile、入口与管理 CLI 的 Git 提交或文件哈希；
- PBS release、资产 SHA-256、基础镜像 digest；
- Python 依赖锁、wheel 来源与是否编译 C 扩展；
- 宿主机 CPU 型号、可见 CPU、内存、内核、cgroup 版本和存储驱动；
- 网络代理/镜像加速方式，但不记录认证信息；
- 测试日期、执行者、用例版本与原始日志位置。

建议状态值：`PLANNED`、`RUNNING`、`PASS`、`FAIL`、`BLOCKED`、`NOT-APPLICABLE`。`BLOCKED` 必须写明缺少的环境或权限；`NOT-APPLICABLE` 必须写明目标范围为何不包含它，不能用来掩盖失败。

**PASS 采用整条用例口径**：只有该行的全部必测步骤、目标平台/依赖与通过条件都有证据，才能记 `PASS`。单个命令成功、某个样本可运行、部分平台通过或只覆盖主要路径，统一记 `PARTIAL`，并在证据列写明已覆盖与未覆盖的子项。计划明确允许排除的可选分支（如全静态 musl）应在结果与支持矩阵中显式排除，排除后不计为缺失；不得临时缩小已承诺的目标来制造 PASS。`FAIL` 用于已执行且断言不满足；缺少环境、工具或前置实现记 `BLOCKED`，不要用 `FAIL` 代替“未执行”，也不要用“样本通过”把其他必测缺项抵销为完整 PASS。

## 3. 平台与运行时用例

| ID | 级别/场景 | 步骤概要 | 通过条件 | 失败时优先记录 |
|---|---|---|---|---|
| RT-DOCKER-01 | B：Docker Engine / Docker Desktop | 在 Linux Docker Engine 与声明支持的 Docker Desktop（Windows/macOS）分别构建 slim 与 distroless；运行探针、pip 显式 `--user`、只读根 + home/workspace 卷；用最终 CLI 跑完整生命周期。Desktop 另记录文件共享与 WSL2/虚拟机后端 | 每个声明支持的环境中两镜像构建成功；FT=true、GIL=false、UID 65532；`run/verify/exec/status/stop/start/stop/rm` 退出 0；卷保留与删除行为符合文档；Engine 与 Desktop 结果分开记录 | 宿主 OS、Engine/Desktop/CLI/API 版本、虚拟机后端、构建日志、容器 inspect、退出码 |
| RT-COMPOSE-01 | B：Docker Compose 或 Podman Compose | 用包内 `compose.yaml` 启动；检查 healthcheck、只读根、init、资源限制与两个卷；`exec` 探针；`down` 后确认卷仍在 | 配置解析无错误；健康状态在支持的 provider 上成立；`down` 默认不删卷；再次 `up` 数据仍在 | Compose provider 与版本、`config` 输出、healthcheck 日志 |
| RT-WINPOD-01 | B：Windows 原生 Podman CLI | 先跑 `podman machine list`、`podman system connection list`、`podman info`；连接恢复后从 PowerShell 调用管理 CLI，验证路径、`cp` 与卷 | Windows 宿主到 Podman 的连接可用；路径参数不被错误转换；生命周期和双向 cp 成功。若仍是用户配置目录 Access denied，记 `BLOCKED`，不要修改全局配置绕过 | CLI 版本、machine 状态、连接名称、脱敏后的错误；区分宿主连接故障与容器故障 |
| RT-ROOTLESS-01 | B：rootless Podman | 以普通用户构建/运行；使用命名卷和受控 bind mount 各测一次；检查 UID 映射、SELinux 标签、home 写入、`--init` 与停止 | 非 root 可管理自己的容器；workspace/home 可写；bind mount 权限符合预期；无 `--privileged`、无宿主 root 依赖 | uidmap/subuid、SELinux 模式、挂载源权限、容器内 UID 与宿主 uid 映射 |
| ARCH-ARM64-01 | B：linux/arm64 | 在真实 arm64 主机或 arm64 原生 CI 构建两档镜像；核对选择 `aarch64` 资产及 SHA；运行探针、SSL/SQLite、pip 与生命周期 | 下载的是 aarch64 资产且哈希通过；`EXT_SUFFIX` 为 `.cpython-315t-aarch64-linux-gnu.so`（以实际 sysconfig 为准）；无 qemu 冒充原生性能 | 主机架构、uname、TARGETARCH、资产名、构建与运行日志 |
| LIB-MUSL-01 | C：Alpine/musl | **另建 musl 衍生 Containerfile**，选择对应 PBS musl 资产，不直接套用 GNU 文件；验证 CA、动态扩展加载、musllinux wheel 与 pip。全静态 musl 需另设子用例：构建样本、加载一个动态 `.so` 扩展并记录失败边界；若本轮不做，就在支持矩阵中排除全静态 musl，而不是写成待支持 | 动态 musl：解释器、CA、pip 与目标扩展可运行，依赖有 musllinux wheel 或可从源码构建。全静态子用例：若声明支持，必须验证目标扩展加载方式；不能加载动态扩展时明确排除该用法 | musl 版本、PBS 资产名、`ldd` 结果、wheel 平台标签、静态/动态类型与扩展加载结果 |
| PLAT-WIN-01 | C：Windows 容器 | 该用例以**单独的 Windows 实现设计**为前置：选定 Windows Server/基础镜像与 Python Windows FT 发行包，定义 Containerfile、非默认高权限运行身份、Job Object 资源限制、停止信号和文件交换方式；不要把 Linux UID/cgroup 脚本直接套用。设计评审通过后再执行构建、探针、依赖、stop/rm 与 cp 测试 | 若声明支持：Windows 容器内 FT/GIL/ABI 与任务依赖通过，进程停止、文件交换和资源限制有独立证据；若尚无该设计或环境，状态记 `NOT-APPLICABLE`（当前 Linux 指南不支持 Windows 容器），不能留“待验证即默认支持”的暗示 | Windows 版本、容器隔离模式、Python 发行包、限制映射、独立设计链接；未开展时记录“范围排除”及批准人/日期 |
| GPU-NVIDIA-01 | C：NVIDIA GPU | 在指定驱动/宿主 toolkit 环境运行；安装与 CUDA 版本匹配的依赖；打印框架、CUDA、设备与 FT 状态；做小规模数值一致性和并发测试 | 容器能看到预期 GPU；框架实际使用 GPU 而非静默回退 CPU；结果与 CPU/普通 GIL 基线一致；显存、驱动和并发行为有记录 | 驱动/toolkit、CUDA wheel 版本、框架构建、`nvidia-smi`、设备枚举与错误栈 |

## 4. 应用、兼容性与性能用例

| ID | 级别/场景 | 步骤概要 | 通过条件 | 失败时优先记录 |
|---|---|---|---|---|
| APP-DEPS-01 | A：真实依赖 | 在 dev 阶段或临时可写环境按锁文件安装全部依赖；优先 `--only-binary=:all:` 检查 `cp315t`/`abi3t`/纯 Python；需要源码构建时记录编译器与系统库。随后构建仅用于测试的应用镜像（`FROM` 对应 slim/distroless 运行阶段），或将依赖装入持久 home 卷，再执行完整导入；不要假设一次性容器的安装结果会出现在另一个新容器。优先覆盖真实业务的 C 扩展；没有具体应用时可用 numpy/pandas/torch 作兼容样本，但不替代业务验收 | 所有锁定依赖安装成功；两种运行形态按目标分别导入；distroless 不缺共享库；`pip check` 通过；没有因误装普通 ABI 包而在运行时失败 | 包名/版本、wheel 标签、索引来源、编译错误、`ldd` 缺失库、测试应用镜像 tag |
| APP-GIL-01 | A：扩展回退 | 导入完整应用入口和全部关键依赖后打印 `_is_gil_enabled()`；若回退，按上游逐模块导入法定位首个触发包；检查 `PYTHON_GIL` 与 `-X gil` 来源 | 无回退时输出 false；有回退时定位到具体模块并登记为“FT 构建但当前 GIL on”，不得宣称全程无 GIL；不兼容包进入适配/替换决策 | 完整导入顺序、首个回退模块、警告原文、环境变量、启动参数 |
| APP-GIL-FORCE-01 | C：负向实验，仅隔离环境 | 使用上游已知不兼容夹具或本地最小 C 扩展，在一次性容器中比较 `PYTHON_GIL=1`、默认与 `PYTHON_GIL=0`；不把强制关闭用于真实业务 | 记录自动回退与强制关闭的行为差异；若强制关闭导致崩溃，作为风险证据而非“修复”；确认镜像默认没有该覆盖 | 夹具来源、扩展声明、退出信号、faulthandler/崩溃栈；禁止使用生产数据 |
| APP-CORRECT-01 | A：并发正确性 | 用固定随机种子和真实输入，比较串行、多线程、多进程参考结果；覆盖共享计数器、缓存、队列、取消、超时与异常路径；重复压力运行 | 结果逐字段或按预设数值容差一致；无死锁、数据损坏、未捕获异常和无法退出的线程；超时能回收任务 | 输入规模、worker 数、迭代次数、首个差异、线程栈、退出码与资源曲线 |
| PERF-COMPARE-01 | C：性能承诺或容量选型 | 使用同 PBS release 的 GIL/FT 变体、同基础镜像、同输入和尽量同版本/构建的依赖；扫描短/中/长任务与 worker=1/2/4（不超过 quota），保留单线程基线；A/B 交替至少 5 轮，先预热；记录 P50/P95、吞吐、峰值 RSS 和离散度 | 对比轴只有 GIL 模式及相应线程配置；若关键依赖在两种 ABI 下没有等价轮子/构建，报告“无法做公平对比”，不得把依赖差异写成 GIL 收益；报告每个形状的中位数、`(max-min)/median`、quota 与波动；若离散度与差值同量级，结论为“无法区分”，不得写加速承诺 | CPU 型号/频率、quota、线程亲和性、依赖版本与 wheel 构建、输入、是否含 I/O、GC/分配器指标、原始每轮数据 |

GPU-NVIDIA-01 只覆盖 NVIDIA/CUDA；AMD ROCm、Intel GPU 或其他加速器需要独立的设备、驱动与数值一致性用例，不能由该用例推定。

性能报告必须使用条件式表述，例如：

> 在某 CPU、2 CPU quota、某依赖版本、某输入规模与 4 worker 下，FT 相对同版本 GIL 基线的吞吐中位数变化为 X%；5 轮离散度为 Y%。该结论不外推到其他形状、依赖或硬件。

至少扫描两个任务规模和两种共享状态（线程局部结果、共享合并状态），并报告收益翻转点。几十毫秒的单次脚本只能做冒烟，不能用于容量规划。

## 5. Agent、运维与安全用例

| ID | 级别/场景 | 步骤概要 | 通过条件 | 失败时优先记录 |
|---|---|---|---|---|
| AGENT-TASK-01 | A：真实 agent 任务 | 由 agent 通过受控入口完成“接收输入 → 执行 → 写结果 → cp 取回 → 状态查询 → 停止/删除”；在文件名、代码和参数中放入 shell 元字符与路径穿越测试样本 | 任务结果可解析；参数数组未把样本解释为宿主机 shell；日志无凭证；失败时能取得退出码与日志。若已部署外层策略，越界 cp 必须被拒绝；**裸 CLI 不限制 cp 路径，路径授权由 AGENT-POLICY-01 单独验收** | agent 实际调用的 argv、是否经过策略层、策略决策、容器退出码、文件落点；脱敏保存样本 |
| AGENT-POLICY-01 | A：不可信 agent/多租户 | 在管理 CLI 前实现并测试外层策略：固定允许的镜像、容器名、挂载根、网络、CPU/内存/PID、命令与 cp 路径；尝试指定其他镜像、宿主 `/`、敏感目录、`--network host` 和额外运行时参数 | 所有越权请求在启动容器前被拒绝；策略默认拒绝；审计记录能关联 agent、容器、操作与结果。**直接调用当前裸 CLI 不构成此测试通过** | 策略实现版本、允许/拒绝矩阵、绕过尝试结果、审计字段 |
| OPS-RESOURCES-01 | A：CPU/内存/PID/磁盘 | 在一次性宿主分别施加 CPU 满载、超过内存上限的分配、大量线程/进程和大量临时文件；观察 quota、OOM、PID limit、临时盘与恢复行为。磁盘部分只写 `/tmp` 的 64 MiB tmpfs 或单独设置容量上限的测试卷，禁止写满宿主根盘 | CPU quota 生效；超内存任务被终止且不拖垮宿主；PID/磁盘错误以可诊断方式返回；停止后资源释放，重启不会重复创建同名容器 | `cpu.max`、`memory.max`、inspect、OOM 事件、宿主 dmesg（如可得）、退出码、测试卷容量 |
| OPS-SIGNAL-01 | A：停止与僵尸进程 | 启动会注册 SIGTERM 并清理临时结果的测试进程；再启动不处理信号的子进程/孤儿进程；测量 stop 耗时、退出码、文件落盘与 PID 1 回收 | 可清理任务在宽限期内正常退出；未处理信号的任务按预期被 SIGKILL；`--init` 下无持续累积僵尸进程；更长清理时间可配置 | PID 1 命令、信号处理日志、stop 耗时、退出码、僵尸进程计数 |
| OPS-PIP-HOME-01 | A：只读根下依赖安装 | 在最终 home 卷上分别测试显式 `--user`、省略 `--user` 的自动选择、`pip install --target /workspace/...` 与用户脚本 PATH；不要以 root 改全局 site-packages | 安装位置可写且符合 pip 实际选择；用户脚本可从 `~/.local/bin` 调用；容器重建后命名卷中的包按需保留；不写入只读 `/opt/python` | `pip -v` 安装位置、`site.USER_BASE`、PATH、卷挂载与文件 UID |
| OPS-NETWORK-01 | A：网络策略 | 分别测试 `--network none`、默认 bridge、受控代理与 DNS；如提供服务，仅绑定本地/受控反代。出网拒绝测试只访问**预先书面授权的测试域名和隔离测试网段**；元数据服务用测试环境中的模拟端点，不访问真实云元数据地址，不扫描宿主局域网 | 离线任务无隐式外网依赖；允许/拒绝策略与设计一致；无意外发布端口；代理凭证不出现在镜像层或普通日志中；未对未授权目标发起探测 | 网络模式、DNS、代理类别、授权目标清单、模拟元数据端点、脱敏连接结果、端口绑定 |
| VOLUMES-01 | A：数据保留与回收 | 写入 workspace/home，停止、重启、删除容器但保留卷，再用同名新容器挂载；最后显式删除测试卷；测试 cp 不存在文件和覆盖同名文件 | 数据在容器重建后按卷保留；`rm` 不自动删卷；cp 失败有非零退出码；覆盖行为已告知；卷删除需单独授权 | 卷名、挂载点、UID、数据校验哈希、CLI 退出码 |
| SEC-ISOLATION-01 | A：沙箱基线 | 检查容器内是否存在 runtime socket、sudo/setuid、宿主 PID/网络命名空间和敏感挂载；核对 cap-drop、no-new-privileges、只读根、seccomp/AppArmor/SELinux；在测试宿主尝试已知越权路径 | socket 与宿主根挂载不存在；非 root 不能提权；额外 LSM 策略按发行版生效；若需更强多租户隔离，明确改用 microVM/独立节点而非宣称容器足够 | 挂载表、capabilities、LSM 配置、策略拒绝日志；不执行真实逃逸 exploit |
| SEC-REMOTE-01 | C：远程控制面 | 仅在计划把管理接口暴露到网络时执行：验证认证、授权、租户隔离、TLS、请求大小/超时、限流、审计与吊销；做未认证和跨租户访问测试 | 未认证/跨租户请求默认拒绝；每个操作可审计；凭证可吊销；无直接 argparse/调试端口暴露；通过部署方安全评审 | 威胁模型、接口清单、测试身份、状态码与审计关联 ID；不记录真实 token |
| SUPPLY-01 | A：生产供应链 | 解析并固定 Debian/distroless 等基础镜像 digest；对基础镜像、PBS 发行物和最终镜像分别核查来源：PBS 校验 SHA-256，并检查是否有可验证的发布签名/证明；镜像按 digest 验签并校验签名身份、issuer/证书链与策略，再生成/保存 SBOM；用选定扫描器检查 OS/Python 依赖；从锁文件重建。另用测试 registry 中的无效签名或错误身份样本验证拒绝路径，不使用生产凭证 | 能追溯基础镜像、PBS 哈希、依赖锁、最终镜像 digest 和构建时间；有效签名通过且身份符合策略，无效签名/错误身份被拒绝；高危项有处置结论；若 PBS 或基础镜像无可用签名/证明，登记具体缺口，不得声称全链已验签；重建差异有解释 | 扫描器/规则库版本、CVE 处置、SBOM 格式、签名/证明工具与信任策略、验签成功/拒绝结果、重建差异 |
| SIZE-REGISTRY-01 | C：体积与分发成本 | 将两档镜像推送到临时测试 registry；读取 manifest/config 与各层压缩大小；在无本地缓存的宿主拉取并记录耗时；比较相同基础镜像层共享场景 | 报告的是压缩层总和、解压后大小或本地 inspect 中的哪一种；数值与测量命令对应；不把 169.8/117.7 MB 直接写成网络下载量 | registry、manifest digest、层大小、是否已有基础层缓存、网络条件 |

## 6. 推荐执行顺序

```mermaid
flowchart TD
    Freeze["冻结镜像 digest、依赖锁与宿主信息"] --> Smoke["目标平台探针与生命周期"]
    Smoke --> Deps["真实依赖安装与完整导入"]
    Deps --> GIL["GIL 回退定位与并发正确性"]
    GIL --> Ops["资源、信号、卷、网络与恢复"]
    Ops --> Agent["真实 agent 任务与外层授权策略"]
    Agent --> Supply["SBOM、漏洞、重建与分发计量"]
    Supply --> Perf["需要性能主张时执行对照基准"]
    Perf --> Report["汇总 PASS/FAIL/BLOCKED 与发布结论"]
```

平台 B 组应先于该平台上的应用测试，否则应用失败无法区分是运行时连接、架构、文件权限还是业务依赖问题。GPU、musl、Windows 容器与远程控制面是独立分支，不应阻塞不属于这些目标的发布。

## 7. 发布判据

一个目标平台可以标记“已验证”，至少需要：

1. 该平台对应的 B 组用例通过；
2. A 组中与部署方式相关的用例通过，没有未处置的 FAIL；
3. 所有 `BLOCKED` 都明确限制了对外承诺，例如“支持 WSL root Podman/amd64，但不支持 rootless”；
4. 镜像 digest、依赖锁、测试报告日期与用例版本可追溯；
5. 性能结论只覆盖实际扫描的输入、quota、依赖和硬件；
6. 安全边界与目标租户匹配。裸管理 CLI 未实现资源授权，不能作为不可信多租户控制面验收。

出现以下任一情况，应停止发布并回到修复或缩小支持范围：

- 完整应用导入后 GIL 状态与声明不符且未登记；
- 并发结果与串行参考不一致、出现死锁或随机崩溃；
- 需要挂载 runtime socket、`--privileged` 或宿主根目录才能完成主流程；
- 非 root 无法写预期卷，或为绕过权限改用 root/`chmod 777`；
- 资源限制会拖垮宿主，或停止任务必然超时 SIGKILL 且业务无法接受；
- 镜像来源、依赖版本或 digest 无法追溯；
- 测试仅覆盖 hello-world，却要宣称真实业务、arm64、Docker 或生产安全已验证。

## 8. 每轮结果的记录格式

执行后，在受控原始日志之外维护一份脱敏摘要：

| 字段 | 内容 |
|---|---|
| 用例 ID | 例如 `RT-DOCKER-01` |
| 状态 | PASS / FAIL / BLOCKED / NOT-APPLICABLE |
| 目标平台 | OS、架构、运行时与版本、root/rootless |
| 被测对象 | 镜像 ID/digest、PBS release、依赖锁哈希 |
| 实际步骤 | 与计划的差异及原因 |
| 关键证据 | 退出码、探针 JSON、资源数值、结果哈希、停止耗时；不要只写“正常” |
| 缺陷与处置 | 问题单、修复提交、复测结果或支持范围收缩 |
| 未覆盖部分 | 本轮仍未测的依赖、架构、配置或攻击面 |

摘要达到可公开程度后，再更新[本机实测记录](local-validation.md)和指南的“未验证”声明；原始日志放入当次任务的受控实验目录，不在长期文档中引用具体临时路径。全部用例完成前，包首页的 `status: verified` 只表示已有事实与已测范围经过审查，不表示本计划中的场景全部通过。

---

- 上一篇 [V 对抗审查记录](adversarial-review.md)｜返回 [知识包总览](../index.md)
