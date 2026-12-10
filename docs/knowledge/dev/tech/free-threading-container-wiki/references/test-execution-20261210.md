---
type: Reference
title: "2026-12-10 测试执行报告"
category: tech
status: draft
date: 2026-12-10
source: "按 unverified-scenarios-test-plan.md 执行；证据来自本机 WSL Podman 5.7.1、临时测试脚本与命令退出码"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/references/test-execution-20261210.toml"
---

# 2026-12-10 测试执行报告

> 本报告记录 [24 项测试计划](unverified-scenarios-test-plan.md)的实际执行结果。按原计划的**完整用例子条件**严格计数：**1 PASS、17 PARTIAL、4 BLOCKED、2 NOT-APPLICABLE，0 个已确认产品级 FAIL**。唯一 PASS 是计划允许排除全静态分支后的**动态 musl 运行时 + numpy 目标扩展**范围；其余已执行项目均缺少计划内的应用、负向路径、重启/恢复或平台子项，只能记 PARTIAL。`PARTIAL` 表示已有局部正向或负向证据，但不等于完整通过，也不等于可发布；`BLOCKED` 表示缺少环境、工具或前置实现；`NOT-APPLICABLE` 表示当前支持范围明确排除。

**状态判定规则（本轮收紧）**：只有计划该行的全部必测步骤、目标平台/依赖与通过条件均有证据，状态才能是 `PASS`。“核心命令成功”“样本可运行”“部分平台通过”一律写入证据列并标 `PARTIAL`；不能用一个已成功的主要路径抵销其他必测子项。计划明确允许排除的可选范围（例如不支持全静态 musl）必须在结果中显式声明，排除后不把该分支计为缺失；但不能临时以“不做”掩盖已承诺的目标。`BLOCKED` 与 `PARTIAL` 的区别是：前者基本未能开始或缺少关键前置，后者已经取得部分执行证据。

## 1. 结论摘要

本轮在 **WSL `podman-machine-default` / Fedora 43 / linux-amd64 / Podman 5.7.1** 上执行了主要 Linux 用例，并补充 rootless UID 映射、musl/numpy、GIL 回退、OCI 层计量和 Grype 扫描。Windows 原生 Podman、Docker、arm64、Windows 容器和远程多租户控制面没有完成验证。

最重要的实际发现：

1. **numpy 2.5.5 与 pandas 3.1.2 的 `cp315t` wheel 可在 slim/distroless 安装、导入，且导入后 GIL 保持关闭**；musl 版 numpy 2.5.5 也已通过。该结论只覆盖这些样本，不代表完整业务依赖。
2. **未声明 FT 安全的最小 C 扩展会触发自动 GIL 回退**；`PYTHON_GIL=0` 可在该夹具中强制保持关闭。没有进行强制关闭后的并发崩溃测试，因此不声称它“必然崩溃”。
3. **rootful 资源限制、只读根、cap-drop、非 root、网络隔离、卷重建、cp、SIGTERM 与孤儿回收均获得正向证据**。rootless 的镜像运行和卷写入通过，但当前环境未显示有效的 CPU/内存 cgroup 约束，不能把 rootful 限额结论外推到 rootless。
4. **性能只有弱信号**：同一纯 Python 负载下，2/4 worker 的 **GIL/FT 中位耗时比**约为 1.79×/2.04×（即 FT/GIL 耗时约 0.56/0.49），但各配置离散度为 29%～123%，与差值同量级。该结果不足以给出稳定加速比或容量承诺。
5. **Grype 发现需要处置的漏洞匹配**：slim 221 项（High 78，其中 22 项标记有修复版本），distroless 48 项（High 10，均被标为 wont-fix）。这些是漏洞数据库匹配数，不等于已证实可利用；上线前需按包、修复状态与实际可达性复核并重建。
6. **当前镜像没有全链签名证据**：PBS SHA-256 校验通过，但该 release 未发现签名/证明资产；基础镜像与最终镜像 digest 已记录。没有 cosign 信任身份、有效签名和无效签名拒绝测试，不能声称“验签通过”。

## 2. 被测对象与环境

| 项 | 值 |
|---|---|
| Python | PBS CPython 3.15.3 free-threading，release `20261208` |
| slim 镜像 ID | `9a0e57c9d92cf35461f3d7354fa6409beec7fefa6c00fd02d1d1f0d883a178c0` |
| distroless 镜像 ID | `5060f500ca75c7d8144b7d0c16b9a9e91b090c2d93e9091333fbffceabc59dff` |
| 本地未压缩大小 | slim 169,822,298 B；distroless 117,726,091 B |
| OCI 压缩层合计 | slim 61,884,495 B / 5 层；distroless 41,420,889 B / 24 层 |
| 基础镜像本地 digest | Debian trixie-slim `sha256:ab3b3c8c5159eebfca4376430132d53c4d425f869c765ecbe47177a030da575d`；distroless cc-debian13:nonroot `sha256:c1d567fe26771fdc8e105374fd74518b8c0b0835854e50002155f8bf0c5b3136` |
| 宿主 | Windows + WSL2；WSL 可见 16 CPU、约 15 GiB 内存，cgroup v2 |
| rootful | `podman-machine-default`，root 连接；seccomp 启用，AppArmor/SELinux 未启用 |
| rootless | WSL UID 1000，subuid 起点 524288、范围 65536；容器 UID 65532 在宿主映射为 589819 |
| Windows 原生 | Podman CLI 5.7.0-rc3；`%USERPROFILE%\.config\containers` Access denied，无可用连接/socket |
| GPU | NVIDIA RTX 5050 Laptop，宿主驱动 581.57；`/dev/dxg` 与 `/usr/lib/wsl/lib/libcuda.so` 可见 |
| 漏洞库 | Grype，DB built `2026-12-09T06:24:53Z`；发行包版本字段未提供 |
| 执行日期 | 2026-12-10（Asia/Shanghai） |

测试脚本与原始 JSON 放在当次 `.temp/experiments/20261210-test-execution/`。这些是临时证据，不作为长期文档链接；本页保留可公开的命令类别、退出码与脱敏数值。

## 3. 逐用例结果

### 3.1 平台与运行时

| ID | 状态 | 实测证据与未覆盖部分 |
|---|---|---|
| RT-DOCKER-01 | BLOCKED | Windows 标准路径未发现 Docker CLI/Desktop，无法验证 Docker Engine/Desktop、Docker 专属卷语义与 Compose。没有用 Podman 结果代替。 |
| RT-COMPOSE-01 | PARTIAL | 临时 venv 中 podman-compose 1.6.0 可解析并启动；`ftcompose3` 探针通过，只读根、init、1 GiB、256 PID 生效，`down` 后 workspace/home 卷保留。首次 `ftcompose` 容器曾以 0 退出，后续未复现；另一组运行 38 秒后健康状态仍为 `starting` 且 `Log=null`，健康检查未获通过证据。 |
| RT-WINPOD-01 | BLOCKED | `podman info` 无法连接，且配置目录 Access denied；未修改全局配置。WSL 内直接 Podman 结果不能记为 Windows 原生 CLI 通过。 |
| RT-ROOTLESS-01 | PARTIAL | 普通用户运行镜像与探针通过；命名卷可写；0777 隔离 bind 目录可写，宿主文件 owner 为 589819。普通 0755 目录曾因权限拒绝，属部署 UID/目录权限问题。rootless 下 `cpu.max=max`、`memory.max` 为空，资源限制未通过。 |
| ARCH-ARM64-01 | BLOCKED | 宿主和可用 WSL 发行版均 x86_64；未做 qemu 冒充原生运行，也未取得 arm64 证据。 |
| LIB-MUSL-01 | PASS（仅动态 musl + numpy 范围） | Alpine 3.23 + PBS musl FT 资产 SHA-256 通过；Python 3.15.3、GIL off、`EXT_SUFFIX=.cpython-315t-x86_64-linux-musl.so`、SSL/SQLite 正常；通过 HTTPS/pip 安装 numpy 2.5.5 musllinux wheel，导入与求和通过。按计划允许的范围排除，**全静态 musl 不在支持承诺内**；该 PASS 不外推到其他依赖或完整业务栈。 |
| PLAT-WIN-01 | NOT-APPLICABLE | 当前指南只覆盖 Linux 容器；没有独立 Windows Containerfile、运行身份、Job Object 或环境。该项是范围排除，不是验证失败。 |
| GPU-NVIDIA-01 | PARTIAL（框架未验证） | `/dev/dxg` 挂载和容器内 `nvidia-smi -L` 成功识别 RTX 5050，WSL `libcuda.so` 可见。torch 2.15.0 `cp315t` wheel（538,397,035 B）与 typing_extensions 可安装；导入在加载 CUDA 全局依赖时失败，缺 `libcudart.so.13`/`libcublasLt`。因此仅设备透传通过，torch 导入、`torch.cuda.is_available()`、数值一致性与显存压力均未通过/未覆盖。 |

### 3.2 应用、GIL 与性能

| ID | 状态 | 实测证据与未覆盖部分 |
|---|---|---|
| APP-DEPS-01 | PARTIAL | numpy 2.5.5、pandas 3.1.2 使用 `cp315-cp315t` manylinux wheel，在 slim/distroless 的只读根 + home 卷中安装成功；`pip check` 未单独执行，完整应用锁与全部依赖未覆盖。torch 另见 GPU 行。 |
| APP-GIL-01 | PARTIAL | 导入 numpy/pandas 前后及求和后 `_is_gil_enabled()` 均为 false；未发现这些样本触发回退。完整应用入口、全部模块与首个回退模块定位流程未验收。 |
| APP-GIL-FORCE-01 | PARTIAL | 最小 C 扩展未声明 FT 安全：默认导入后 GIL 从 false 变 true，并输出 RuntimeWarning；`PYTHON_GIL=0` 时导入后仍 false。`PYTHON_GIL=1` 对照、并发压力与崩溃行为未测。 |
| APP-CORRECT-01 | PARTIAL | 确定性整数负载在 1/2/4 worker 下逐 seed 与串行参考一致；加锁计数器最终 80,000；未覆盖队列、取消、超时、死锁压力与真实业务输入。 |
| PERF-COMPARE-01 | PARTIAL | 同 PBS/Python 版本的 GIL/FT 镜像、同 Debian 底座、同纯 Python 负载、2 CPU/1 GiB、5 轮 ABBA。w1 中位 0.0924 s vs 0.0937 s；w2 0.1563 s vs 0.0872 s；w4 0.3288 s vs 0.1614 s。离散度分别约 GIL 75%/41%/29%，FT 123%/78%/81%。差异与噪声同量级，不能宣称稳定加速；只有一种负载和短任务，无 P95/P99 或长跑承诺。 |

### 3.3 Agent、运维与安全

| ID | 状态 | 实测证据与未覆盖部分 |
|---|---|---|
| AGENT-TASK-01 | PARTIAL | 最终 CLI 完成 run/cp/exec/verify/status/logs/stop/rm；任务返回 `sum=10, gil=false`；含 `$(...)` 的文件名未创建宿主机标记文件。路径穿越/越界 cp、多 agent 并发与失败取证未覆盖。 |
| AGENT-POLICY-01 | BLOCKED | 未实现外层授权策略。当前 CLI 仍接受任意 `--image`、`--workspace`、`--network` 与 cp 路径，不能通过“固定子命令”验收资源授权或多租户隔离。 |
| OPS-RESOURCES-01 | PARTIAL（rootful 局部通过） | `cpu.max=200000 100000`；128 MiB 容器分配 512 MiB 后 `OOMKilled=true`、exit 137；PID limit 32 下线程创建抛 `RuntimeError: can't start new thread`；16 MiB `/tmp` 写入返回 `ENOSPC`。磁盘卷容量、宿主恢复与同名重启未覆盖。 |
| OPS-SIGNAL-01 | PARTIAL | 修正测试夹具后，SIGTERM 清理进程约 1.583 s 退出 0，写入标记；`--init` 下孤儿孙进程被回收，最终 `/proc` 扫描僵尸为 0。SIGKILL/超时与应用长清理未覆盖；直接子进程仍需应用自行 `waitpid`。 |
| OPS-PIP-HOME-01 | PARTIAL | 省略 `--user` 时 pip 输出 `Defaulting to user installation because normal site-packages is not writeable`；home 卷中的 dateutil 可导入，`f2py` 可从 `~/.local/bin` 经 PATH 启动；slim/distroless 均完成显式用户安装。`--target /workspace` 与 home 卷跨容器重建未单独覆盖。 |
| OPS-NETWORK-01 | PARTIAL | `--network none` 下外部连接返回 `ENETUNREACH`；bridge 访问 `https://pypi.org` 成功。未验证企业代理、DNS 策略、元数据模拟端点、局域网拒绝和端口发布。 |
| VOLUMES-01 | PARTIAL | workspace 数据在 rm/同名新容器挂载后保留；cp 覆盖后内容为 v2；不存在源文件使 cp 以 125 失败；rm 后两个卷仍存在，最后测试卷已删除。stop/start 循环、home 数据重建与更多 cp 失败路径未穷举。 |
| SEC-ISOLATION-01 | PARTIAL | 主容器 `CapEff=0`、`NoNewPrivs=1`、只读根、资源限制，未观察到 socket 或宿主根挂载；seccomp 启用。AppArmor/SELinux 在该 WSL 环境未启用，未做真实逃逸 exploit、完整策略或多租户认证。 |
| SEC-REMOTE-01 | NOT-APPLICABLE | 没有远程控制面或监听服务；未暴露 argparse/HTTP API，因此不执行远程认证、租户隔离与吊销测试。 |
| SUPPLY-01 | PARTIAL | PBS 与镜像 ID/digest、依赖 wheel 版本可追溯；PBS SHA-256 通过。release 991 个资产中未见签名/证明文件；未生成完整 SBOM，未做有效/无效镜像验签；Grype 已扫描，高危项需人工复核与重建。 |
| SIZE-REGISTRY-01 | PARTIAL | OCI manifest 层大小已测得：slim 61,884,495 B/5 层，distroless 41,420,889 B/24 层。临时 registry 未稳定运行，推送与无缓存宿主拉取耗时未完成；OCI 层字节不等于所有 Registry 场景的实际传输量。 |

## 4. 漏洞扫描摘要

| 镜像 | 总匹配 | Critical/High | Medium | Low | Negligible | High 修复状态 |
|---|---:|---:|---:|---:|---:|---|
| slim | 221 | High 78；Critical 0 | 73 | 16 | 54 | High 中 22 项 `fixed`，56 项 `wont-fix` |
| distroless | 48 | High 10；Critical 0 | 19 | 7 | 12 | High 中 10 项 `wont-fix` |

这些数字包含同一 CVE 在多个包/层中的匹配，不能按条目数理解为独立可利用漏洞。示例：slim 的 `libssl3t64 3.5.9` 匹配到已有 `3.5.10` 修复版本；而当前运行时探针报告的 OpenSSL 为 3.5.10，说明**扫描的 OS 包版本与 PBS 自带/链接的 OpenSSL 不能混为一谈**，需按 SBOM 中的实际组件路径逐项确认。distroless 的 `wont-fix` 也需核对是发行版状态、误报还是暂无修复，不能简单忽略。

建议处置顺序：

1. 用固定 digest 重建 Debian/distroless 底座并重新扫描，确认 `fixed` 项是否消失。
2. 对 High 项生成“CVE → 包路径/版本 → 是否在最终运行层 → 是否可达 → 修复状态”的复核表。
3. 将 PBS Python 自身及其静态/动态依赖与 Debian 包分开登记，避免把系统 `libssl` 与 PBS 的 OpenSSL 混算。
4. 对暂无修复的项记录接受、缓解（限制网络/能力）或替换基础镜像的决定，而不是把扫描器输出直接作为发布结论。

## 5. 执行中发现的测试夹具问题

以下问题导致过失败或误判，但修正后才取得上述证据，**不计为镜像产品缺陷**：

- Windows 9p 工作区挂载上 pip 复制 wheel 时 `chmod` 被拒绝；改用 WSL 原生目录。
- rootless 的 `/run/user/1000` 跨 WSL 命令被清理；在同一会话重建后执行，并对关键命令使用严格退出码。
- 并发脚本最初比较不同 worker 数量的结果列表哈希；改为逐 seed 对照串行值。
- 信号脚本的 `if/else` 导致 clean 分支后继续无限循环，且脚本路径未放进挂载目录；修正后通过。
- 僵尸检查最初把“父进程未 wait 的直接子进程”当成 init 应回收的孤儿；增加父进程 `waitpid` 后，孤儿孙进程由 init 回收。
- torch 安装曾因宿主机路径未挂载进容器、通配符未展开而失败；最后改为确切文件与相同容器路径，结果以最终执行记录为准。
- Compose 容器名使用下划线而非连字符，PowerShell 内联 `$variant` 被提前展开；改为独立 bash/Python 脚本。
- `ps`、`openssl` 等工具不在最小镜像/WSL 环境中；僵尸检查改用 `/proc`，没有为此扩大运行镜像。

这些问题说明：跨 PowerShell、WSL、Podman 与最小镜像执行测试时，脚本应使用参数数组、绝对路径和显式退出码；不要用未经验证的 shell 变量或 `cmd | tee` 的末位退出码判断成功。

## 6. 发布建议

完整支持边界以[首页支持矩阵](../index.md#support-matrix)为准。当前可谨慎声明的范围是：**WSL amd64 上的 rootful Podman 5.7.1 局部验证、rootless Podman 运行/命名卷样本，以及动态 musl + numpy 的限定测试配置**；全静态 musl 明确不支持。Docker、arm64、Windows 原生 Podman、完整 rootless 资源限制与真实业务生产验收仍不能承诺。

生产或不可信多租户使用前，至少还需：

1. 用真实应用锁文件完成 APP-DEPS/GIL/CORRECT，而不是仅 numpy/pandas 样本；
2. 实现并验收 AGENT-POLICY 的镜像、挂载、网络、命令与 cp 路径授权；
3. 复核漏洞、固定基础镜像 digest、生成 SBOM，并建立重建节奏；
4. 在目标运行时完成 Docker 或 rootless cgroup 的对应 B 组用例；
5. 若需要性能或 GPU 结论，增加真实负载、长跑与 CUDA 数值一致性测试。

## 7. 关联文档

- [测试计划](unverified-scenarios-test-plan.md)
- [此前本机实测](local-validation.md)
- [信源台账](source-inventory.md)
- [指南总览](../index.md)
