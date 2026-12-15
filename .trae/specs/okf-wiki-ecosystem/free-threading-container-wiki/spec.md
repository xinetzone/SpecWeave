---
title: "Python 3.15t no-GIL 最小容器与 Agent 管理 OKF 指南"
status: "completed"
methodology: "seven-concepts R-I-E-V + knowledge-pack-builder + Spec Mode lightweight evidence"
content-sensitivity: "public"
---

# Python 3.15t no-GIL 最小容器与 Agent 管理指南 — Spec

## Overview

- **Summary**：通读只读 free-threading 知识包，核验 Python 3.15t 容器现状，构建并实测最小 Linux 镜像，产出 OKF Wiki 与 agent 管理参考资产。
- **Purpose**：避免把不存在的 `python:3.15t` 官方镜像、未验证的最小化数字或不安全的 socket 管理方式写成可直接执行的结论。
- **Target Users**：需要在 Docker/Podman 中运行 Python 3.15t 任务的 agent/开发者，以及负责镜像与沙箱边界的运维者。

## Goals

- 学习并引用上游 17 个内容文档，不修改 awesome-okf-xs 子模块。
- 给出有来源的版本/镜像生态现状和可复现的 PBS 多阶段构建。
- 提供 Docker/Podman 双入口的宿主机侧 agent 生命周期适配器。
- 对 GIL、ABI、pip、常用标准库、非 root、只读根、资源限制、卷和停止进行可复跑验证。
- 按 OKF v0.2 落盘并登记最近一级 toctree 与知识库入口。

## Non-Goals

- 不发布官方/第三方公共镜像，不推送 registry。
- 不实现带认证、多租户授权、审计和排队的远程控制面。
- 不验证或承诺 arm64、Docker Engine、Windows 容器、GPU、真实 C 扩展或业务性能。
- 不修改上游知识包计数、索引或既有 Python 3.14 遗留链接。
- 不执行 git commit/push，除非用户另行明确授权。

## Background & Context

- 上游包记录截至 2026-12-05 的 3.15 形态；本次核验到 python.org 3.15.3 于 2026-12-08 发布。
- 官方 docker-library/python 版本清单与 Hub 查询未显示 `3.15t`；issue #1082 仍 open。
- PBS 20261208 提供 amd64/arm64 FT `install_only_stripped` 资产与 SHA-256。
- 本机有 Podman 5.7.x，无 docker 命令；Windows 宿主 Podman 连接受配置目录权限影响，实际构建在 WSL root 连接完成。

## Functional Requirements

- **FR-1**：指南区分构建能力、版本标识与当前 GIL 状态，并说明 ABI 与扩展回退。
- **FR-2**：Containerfile 固定 Python/PBS 版本与架构哈希，支持 amd64/arm64 参数，提供 slim 与 distroless 目标。
- **FR-3**：管理 CLI 支持 build/run/exec/cp/status/verify/logs/start/stop/restart/rm/ps，使用 argv 数组，不使用 shell 拼接。
- **FR-4**：运行示例默认非 root、只读根、cap-drop ALL、no-new-privileges、资源限制、tmpfs 与独立 workspace/home 卷。
- **FR-5**：事实、实测、洞察、模式、V 审查、信源与未验证边界分别可审计。
- **FR-6**：为全部已披露的未验证场景提供分级测试计划，明确环境、步骤、通过条件、证据、阻塞状态与发布门槛；计划不得冒充已执行结果。

## Non-Functional Requirements

- **NFR-1**：所有 Markdown 为 UTF-8，非保留文件含非空 `type`，相对链接与 frontmatter 路径有效。
- **NFR-2**：新页面均从属于包内 toctree，新包登记到 `docs/knowledge/dev/tech/index.md`；知识库总入口有可达链接。
- **NFR-3**：版本、哈希、体积与计数以本次实际查询/构建为准，不用旧日志数字。
- **NFR-4**：安全表述不把本地 CLI 等同于多租户授权；不鼓励 socket、privileged 或强制 `PYTHON_GIL=0`。

## Constraints

- awesome-okf-xs 是只读子项目；产出落主仓 `docs/knowledge/dev/tech/free-threading-container-wiki/`。
- Python 管理 CLI 可在宿主机 Python 3.10+ 运行；容器内为 3.15t。
- 不修改全局 Podman 配置、不安装 Docker、不启动新的系统服务。
- 临时构建/测试输出放 `.temp/experiments/20261210-free-threading-containers/`，不作为长寿命引用。

## Acceptance Criteria

### AC-1：事实与边界可追溯
- **Type**: `rule`
- **Given**: 指南的 F/E 编号与信源表
- **When**: 检查版本、官方镜像、PBS 资产、实测体积和未验证项
- **Then**: 35 条 F 与 12 条 E 连续且各有来源/实测记录；外部事实与本机证据分开；未测平台明确标注
- **Pass Condition**: 独立 Reviewer 的编号/计数检查通过，P2 来源问题关闭
- **Evidence**: `index.md`、`docs/knowledge/dev/tech/free-threading-container-wiki/references/source-inventory.md`、`docs/knowledge/dev/tech/free-threading-container-wiki/references/local-validation.md`、`docs/knowledge/dev/tech/free-threading-container-wiki/references/adversarial-review.md`

### AC-2：镜像与运行时可复现
- **Type**: `rule`
- **Given**: `examples/` 中的 Containerfile、入口和探针
- **When**: 在 linux/amd64 Podman 构建并运行两档镜像
- **Then**: 构建成功、SHA 校验通过、`Py_GIL_DISABLED=1`、`_is_gil_enabled()=False`、UID 65532，常用标准库与 pip 可用
- **Pass Condition**: 最终镜像构建与探针退出码 0；体积记录与 inspect 一致
- **Evidence**: 本机实测 V.2～V.4；arm64/Docker 明确未验证

### AC-3：agent 管理闭环与参数安全
- **Type**: `rule`
- **Given**: 管理 CLI
- **When**: 用 mock 检查 exec 选项与 run 参数，并在真实引擎执行生命周期
- **Then**: `exec NAME --tty -- argv` 不吞选项、不把 `--` 传入容器；run 含 init/read-only/cap-drop/资源限制与 home/workspace 卷；rm 默认保留卷
- **Pass Condition**: CLI mock 断言通过；真实引擎已验证主要生命周期，最终新增参数的目标环境复跑项明确
- **Evidence**: 临时 CLI 测试输出、`docs/knowledge/dev/tech/free-threading-container-wiki/references/local-validation.md` V.5/V.7

### AC-4：OKF 结构与质量门
- **Type**: `rule`
- **Given**: 新包与上层索引
- **When**: 运行文件名、链接/frontmatter、UTF-8、Mermaid、TOML 与 Sphinx 检查
- **Then**: 本包相关检查退出 0；无新增 Sphinx 警告；既有整站警告单独归属
- **Pass Condition**: 所有本包页面可达，链接 0 断链，Mermaid 0 错误，Sphinx dummy 构建成功
- **Evidence**: 最终验证命令输出与 `log.md`

### AC-5：安全与适用性表述
- **Type**: `rubric`
- **Dimension**: 读者能否正确判断授权、隔离、性能与适用边界
- **Scale**: 1-5
- **Anchors**: 1 = 把本地 CLI/容器当完整安全边界或承诺性能；3 = 有警告但分散；5 = 明确控制面/执行面、资源授权、socket 风险、强隔离与性能前提，且未测项一致可见
- **Pass Threshold**: >= 4
- **Evidence**: 独立 Review R1 四项 P2 已修复，03 §3.1、04、05 与 index 局限

### AC-6：未验证场景测试计划完整且保持计划身份
- **Type**: `rule`
- **Given**: 指南的未验证清单与测试计划
- **When**: 按平台、应用、Agent/安全/供应链逐项映射并核对状态措辞
- **Then**: Docker Engine/Desktop、Compose、Windows 原生/rootless Podman、arm64、musl、Windows 容器、GPU、真实依赖/GIL/并发/性能、资源/信号/网络/卷/策略/供应链/Registry 均有用例；24 个 ID 唯一；全文明确 PLANNED，无虚构执行结果
- **Pass Condition**: 用例计数与覆盖映射通过，链接/Mermaid/UTF-8/Sphinx 无本页新增问题
- **Evidence**: `docs/knowledge/dev/tech/free-threading-container-wiki/references/unverified-scenarios-test-plan.md` 与最终质量门输出

## Open Questions

- 无阻塞性需求问题。是否将本包并入 awesome-okf-xs 子模块、是否构建并发布公共镜像、是否提交/推送，均留给用户另行决定。
