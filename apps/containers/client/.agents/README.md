---
id: "jupyter-podman-client-agents-readme"
title: "jupyter-podman-client AI 资产容器"
source: "AGENTS.md#嵌套路由关系"
---
# jupyter-podman-client - .agents 目录

本目录是 `apps/containers/client`（jupyter-podman 镜像消费端）的 AI 协作者资产容器，
存放项目特有的规则、角色、技能、脚本、工作流和模板。

本项目的定位与构建端（`apps/containers/jupyter-podman-rootless`）不同：
- 本项目是 **消费端**：根运行路径没有构建流程、没有 ML 模型管理能力；编排为 SDK→CLI 两层降级
- 本项目的核心差异能力是 **Windows 11 × WSL2 跨平台 SDK 连接** + **rootless 三必需硬编码** + **两层后端自动降级（SDK → CLI fallback）**
- 2026-09-13 起增加第 4 个规则主题：opt-in 的 `quant.*` 工作负载栈（podman-compose 子进程层，Windows 原生门禁）；根运行路径仍不引入 compose
- 2026-09-14 起增加第 5 个规则主题：opt-in 的 `native.*` 开发/打包栈（同族 podman-compose 子进程层；双 ABI + LLVM 22 + Nuitka wheel 打包 + 源码运行时挂载）
- 2026-09-14 起增加第 6 个规则主题：opt-in 的 `monetize.*` tvm-ffi 原生编译栈（apt clang + pip apache-tvm-ffi 轻量工具链、单一 cp314 GIL、agent-monetize 源码挂载、纯 Python wheel）
- 2026-11-30 起增加第 7 个规则主题：opt-in 的 `deploykit.*` xmnn_deploy_kit 交付包运行支撑栈（**FROM client 消费端**的极薄叠加、补装 zstd、交付包整目录运行期 bind 挂载、容器内 podman 经宿主 socket 直通；面向无法 `pip install -e tasks` 装出 xmsdk 的受限服务器）
- 因此本目录下的 `rules/` 保留消费端独有的 7 个主题文件；其余构建端主题（Containerfile/entrypoint/ml-models 等）一律不重复，相关需求回退到父级工作区
- 2026-09-21：原 opt-in 的 wheel 消费运行时栈（曾为 `rules/` 第 7 个主题文件）随客户离线交付链路整体迁出为独立应用 `apps/containers/offline-delivery`，本目录不再保留该主题；2026-11-30 新增的 `deploykit-overlay.md` 复用第 7 个空位，两者无继承关系

## 目录结构

```
.agents/
├── README.md              ← 本文件（资产容器索引）
├── CHANGELOG.md           ← 项目变更日志（原子提交汇总，七概念链路归档）
├── archive/               ← 变更日志历史归档（2026-09-23 原子化，按日期段拆分，条目零改写）
├── rules/                 ← 项目特有规则（单一职责，按主题拆分；7 个实文件 = 消费端独有）
│   ├── invoke-tasks.md    ← invoke 任务开发规范（两层后端架构、命名空间、CLI fallback 承诺）
│   ├── sdk-connection.md  ← podman-py SDK 连接硬约束（6 scheme 白名单、四策略逃生舱、Windows base_url 必显式）
│   ├── windows-wsl.md     ← Windows 11 × WSL2 支持规范（3 级发行版探测、UTF-16 LE、W-I1~W-I3）
│   ├── quant-overlay.md   ← quant.* podman-compose 量化栈规范（双门禁、三必需映射、深合并、镜像守卫契约）
│   ├── native-overlay.md  ← native.* podman-compose 开发/打包栈规范（双 ABI、源码运行时挂载、Nuitka 打包契约）
│   ├── monetize-overlay.md ← monetize.* tvm-ffi 原生编译栈（apt clang、单一 GIL、3 处源码适配）
│   └── deploykit-overlay.md ← deploykit.* xmnn_deploy_kit 交付包运行支撑栈（FROM client 极薄叠加、zstd、交付包整目录运行期挂载）
├── roles/                 ← （预留占位；未定义 → 回退 SpecWeave 根 7 角色）
├── skills/                ← （预留占位；未定义 → 回退 SpecWeave 根 skills/）
├── scripts/               ← （预留占位；未定义 → 回退 SpecWeave 根 .agents/scripts/）
├── workflows/             ← （预留占位；未定义 → 回退 SpecWeave 根 workflows/）
├── templates/             ← （预留占位；未定义 → 回退 SpecWeave 根 templates/）
└── docs/                  ← （预留占位；⚠️ 不写任何产出物；人类文档在 ../docs/，公开知识在根 docs/）
```

**关于 `docs/` 占位目录的特别说明**：`apps/containers/client/.agents/docs/` 是保留的占位目录（gitkeep 空），
遵循 SpecWeave 根 AGENTS 文档边界声明——对外可读文档一律入 `docs/`（本应用 **`../docs/`** 原子文档集）或根 `docs/`，
**禁止** 在本 `.agents/docs/` 下写入任何报告/复盘/Wiki。

## 项目核心资产（AI 协作者必读）

除 `.agents/rules/` 下的 7 个规则文件外，AI 协作者还必须同步了解以下源代码真源，
**文档与代码冲突时一律以源代码为准**：

| 资产 | 路径 | 说明 |
|------|------|------|
| **组内共享包（两端共享）** | [../../shared/src/jpman_common/](../../shared/src/jpman_common/) | `jpman_common` 0.1.0：platform_paths（to_posix_path 等）/ proc（run_cmd/detect_runtime）/ containers（只读探测）/ connection（连接层单一事实源：get_client/sdk_base_url_candidates/host_runtime_uid/podman_sock_path/ensure_host_podman_socket 等 17 个导出，**podman import 只允许在此包**）/ _win32_transcode；测试在 ../../shared/tests/ |
| Invoke 命名空间入口 | [../src/jpman_client/tasks/__init__.py](../src/jpman_client/tasks/__init__.py) | ns configure：根命名空间 + `container.*` 聚合别名 + `env.*` 自举命名空间 + quant/native/monetize/deploykit 四栈命名空间 |
| client 专属工具层 | [../src/jpman_client/tasks/utils.py](../src/jpman_client/tasks/utils.py) | ContainerConfig / 透传 spec / image_load_cli_command / run_in_wsl_bridge（_BRIDGE_COMMON_ENV_KEYS + spec.bridge_env_keys）/ host key / checkpoint；jpman_common 通用能力再导出垫片 |
| 两层后端核心 | [../src/jpman_client/tasks/client_core.py](../src/jpman_client/tasks/client_core.py) | load_image/list_images 等；get_client/APIError/诊断等连接能力自 jpman_common.connection 再导出（垫片，单一事实源在共享包） |
| 数据驱动栈编排内核 | [../src/jpman_client/tasks/overlay_core.py](../src/jpman_client/tasks/overlay_core.py) | frozen StackSpec/SourceMount/SmokeSpec/TaskDocs + gates/prepare_env/compose_argv/run_compose/残留自愈/smoke_stack + make_stack_tasks 六任务工厂；零栈知识、禁 import podman |
| 人类 CLI 入口 + .env 加载 | [../src/jpman_client/tasks/manage.py](../src/jpman_client/tasks/manage.py) | `load/run/stop/status/clean/images` 6 个根任务 + 容器级 `container.*` 命名空间 |
| 容器内自举任务 | [../src/jpman_client/tasks/env_in_container.py](../src/jpman_client/tasks/env_in_container.py) | `env.*` 三任务（build-layer / run-cmd / shell）+ `PODMAN_SERVICE_BOOT`（容器内 podman service 自举） |
| quant 工作负载栈任务 | [../src/jpman_client/tasks/quant.py](../src/jpman_client/tasks/quant.py) | 纯声明模块：`QUANT_SPEC` + `TASKS=make_stack_tasks(...)` + 6 别名（build/up/down/ps/logs/smoke），禁 import podman |
| native 开发/打包栈任务 | [../src/jpman_client/tasks/native.py](../src/jpman_client/tasks/native.py) | `NATIVE_SPEC` 声明 + 6 工厂任务 + build_tvm/wheel 长任务（共 8 任务），双 cp314 ABI，禁 import podman |
| monetize 原生编译栈任务 | [../src/jpman_client/tasks/monetize.py](../src/jpman_client/tasks/monetize.py) | `MONETIZE_SPEC` 声明 + 6 工厂任务 + build_native/wheel 长任务（共 8 任务），单一 cp314 GIL，禁 import podman |
| deploykit 交付包运行栈任务 | [../src/jpman_client/tasks/deploykit.py](../src/jpman_client/tasks/deploykit.py) | `DEPLOYKIT_SPEC` 声明 + 8 工厂任务（`supports_offline=True` 额外生成 save/load 镜像归档），**基底即 client 消费端**（`localhost/jupyter-podman-client:latest`，podman 已在基底就位）；交付包整目录运行期挂载，禁 import podman |
| 量化叠加层资产 | [../overlays/onnx-quantized/](../overlays/onnx-quantized/README.md) | Containerfile.quantized + compose.yaml/compose.gpu.yaml + smoke/（守卫+3 冒烟）+ .env.example + docs/ |
| native-dev 叠加层资产 | [../overlays/native-dev/](../overlays/native-dev/README.md) | Containerfile.native-dev + compose.yaml + builder/（自包含打包内核）+ smoke/ + scripts/ + .env.example |
| agent-monetize-dev 叠加层资产 | [../overlays/agent-monetize-dev/](../overlays/agent-monetize-dev/README.md) | Containerfile.agent-monetize + compose.yaml + builder/（build-native/build-wheel）+ smoke/ + scripts/ + .env.example |
| xmnn-deploy-kit 叠加层资产 | [../overlays/xmnn-deploy-kit/](../overlays/xmnn-deploy-kit/README.md) | Containerfile.xmnn-deploy-kit（极薄：仅补 zstd）+ compose.yaml + smoke/（能力守卫+运行期冒烟）+ .env.example + README.md |
| 四栈 compose 公共基段 | [../overlays/_shared/base-rootless.yaml](../overlays/_shared/base-rootless.yaml) | rootless-base 服务：三必需 + 凭证四变量 + network_mode bridge + logging k8s-file（C24：journald 驱动在本机 WSL 下 `podman logs` 读不到）+ 公共 label/restart（extends 单一事实源，四栈禁止重复声明） |
| invoke 入口转发器 | [../tasks.py](../tasks.py) | 根 `tasks.py` 仅转发至 `jpman_client.tasks`（src 布局下 invoke 的入口发现锚点） |
| Python 依赖声明（client） | [../pyproject.toml](../pyproject.toml) | invoke>=2 / **jpman-common（../shared 须先安装）** / podman>=5 / python-dotenv>=1；scikit-build-core；`[compose]` extra = podman-compose（四栈专用） |
| Python 依赖声明（共享包） | [../../shared/pyproject.toml](../../shared/pyproject.toml) | jpman-common 0.1.0，scikit-build-core 纯 Python；dependencies=invoke>=2.0；optional `[sdk]` extra=podman>=5.0.0 |
| 环境变量模板（多清单） | [../.env.example](../.env.example) | 容器级 9 项 + SDK 级 4 项 + quant/native/monetize/deploykit 四栈插值键完整带注释 |
| 人类可读文档入口 | [../docs/README.md](../docs/README.md) | 文档索引：安装/快速开始/§5 Windows WSL/§8 .env 完整清单（原子化 00-13 + 14 分析报告） |

## 人类文档 ↔ AI 规则对应关系表

`docs/`（人类用户视角）与 `.agents/rules/`（AI 协作者硬约束）双向锚定，
修改一方必须同步更新另一方：

| 人类文档章节 | 对应 AI 规则文件 | 同步锚点（修改时必须一一核对） |
|------------|----------------|------------------------------|
| [docs/03 Windows 11 × WSL2 支持](../docs/03-windows-wsl.md) | [windows-wsl.md](rules/windows-wsl.md) | 三落地路径、四级优先级、四策略值、A/B 维度分离（速查表 W-I1~W-I19 + C-I1~C-I10 见 [docs/04-troubleshooting-guide.md](../docs/04-troubleshooting-guide.md)） |
| [docs/06 内置纪律 rootless 三必需](../docs/06-run-discipline.md) | [invoke-tasks.md](rules/invoke-tasks.md) §3 + AGENTS §约束速览 C3 | 三必需参数值、禁止 --privileged |
| [docs/07 .env 完整清单](../docs/07-environment-variables.md) | [sdk-connection.md](rules/sdk-connection.md) §3 | 容器级 9 项 + SDK 级 4 项变量名、默认值、优先级顺序 |
| [docs/05 作为 SDK 使用](../docs/05-sdk-usage.md) | [invoke-tasks.md](rules/invoke-tasks.md) §4 | load_image / run_container / stop_container 三个 API 签名与 ContainerConfig 字段 |
| [docs/00 与 jpman 分工表](../docs/00-overview.md) | （无对应 AI 规则；仅属于人类产品定位说明） | 不一致时以本项目 `pyproject.toml` 实际依赖 + `src/jpman_client/tasks/` 实际实现为准 |
| [overlays/onnx-quantized/README.md](../overlays/onnx-quantized/README.md)（量化工作负载栈） | [quant-overlay.md](rules/quant-overlay.md) | quant.* 六任务、双门禁、三必需 compose 映射、GPU 覆盖 list 追加、镜像守卫五包版本、smoke 双路径 |
| [overlays/native-dev/README.md](../overlays/native-dev/README.md)（开发/打包栈） | [native-overlay.md](rules/native-overlay.md) | native.* 十任务（含离线 save/load）、双 ABI 工具链、四源码 bind、build-tvm/wheel 长任务、源码树只读、SONAME 守卫、双冒烟、§10 离线契约 |
| [overlays/agent-monetize-dev/README.md](../overlays/agent-monetize-dev/README.md)（tvm-ffi 原生栈） | [monetize-overlay.md](rules/monetize-overlay.md) | monetize.* 八任务、apt clang+apache-tvm-ffi、build-native/wheel、单一 GIL、3 处源码适配 |
| [docs/13 xmnn-deploy-kit 交付包运行支撑栈](../docs/13-xmnn-deploy-kit-overlay.md) | [deploykit-overlay.md](rules/deploykit-overlay.md) | deploykit.* 八任务（含离线 save/load 镜像归档）、**基底即 client 消费端**、两条硬约束（宿主路径非 UNC + 需 zstd）、交付包两必选 bind + 可选 socket opt-in、B-scheme 宿主 socket 复用（默认关闭，`HOST_PODMAN_SOCK` 显式开启）、双 ABI 冒烟 |

> 原 wheel 消费运行时栈（人类文档与 AI 规则各一份，曾为本表第 4 行）已于
> 2026-09-21 随客户离线交付链路迁出为独立应用
> `apps/containers/offline-delivery`，本对应表不再收录；其双向锚点见该应用的
> `.agents/rules/delivery-pipeline.md`。

## 父级继承（所有未定义一律回退）

所有未在本目录定义的规则、角色、技能、脚本、工作流、模板，
**一律逐级回退**，不做任何本地重写：

| 层级 | 入口路径 | 提供的资产 |
|------|---------|-----------|
| L1 apps 容器组 | [../../.agents/](../../.agents/README.md) | apps/containers 组级资产容器：shared-package 组级规则（G1/G2）+ G3/G4 契约索引 + 回退路由（2026-09-15 起落地） |
| L2 apps 应用区 | [../../../AGENTS.md](../../../AGENTS.md) | apps 总入口、应用路由表 |
| L3 SpecWeave 根（最上层） | [../../../../AGENTS.md](../../../../AGENTS.md) | 全局启动协议、沟通语言、提交规范、修复闭环三阶段、路径引用规则 |
| （根规则） | [../../../../.agents/global-core-rules.md](../../../../.agents/global-core-rules.md) | 全局核心规则（内容敏感度预检、嵌套路由回退链） |
| （根 Skill） | [../../../../.agents/skills/](../../../../.agents/skills/) | seven-concepts-cmd / jpman-podman-ops / atomic-commit-cmd / check-duplication-cmd / ci-check-cmd 等 L1 门面 |
| （根命令） | [../../../../.agents/commands/](../../../../.agents/standards/commands/) | seven-concepts / retrospective / insight / extraction / first-principles / adversarial-review / atomic-commit / atomization |
| （根脚本共享库） | [../../../../.agents/scripts/lib/](../../../../.agents/scripts/lib/) | Python 共享函数（禁止重复实现，新增脚本前必先 lib/README.md 查重） |

## 新增规则的标准流程

需要在 `.agents/rules/` 下**新增**主题文件时（不允许修改现有 7 文件的职责边界；
新增只能加，不能把现有文件中的规则抽出来拆分）：

1. 走七概念方法论（至少 I→F→V→C）：
   - **I（洞察）**：明确现有 7 文件为什么覆盖不了，给出具体反例（如"X 场景下改了 Y 文件但规则都没提"）
   - **F（第一性原理）**：单文件 = 单一职责；新文件标题必须能被一句话概括（如"镜像缓存策略规范"）
   - **V（对抗审查）**：回退到父级是否已有同名规则？会不会和 README 某章产生双写漂移？
2. 在本文件 `rules/` 目录结构段与上方「人类文档 ↔ AI 规则对应关系表」同步新增条目
3. 在 AGENTS.md「上下文路由表」+「核心规范入口」+「项目约束速览 C#」三处同步新增索引
4. 在 README.md 对应章节的末尾加一句「对应 AI 硬约束详见 .agents/rules/xxx.md」双向锚点

## 变更日志

完整条目见 [CHANGELOG.md](CHANGELOG.md)。

- 2026-11-30 | feat | 新增第 7 个规则文件 deploykit-overlay.md（deploykit.* xmnn_deploy_kit 交付包运行支撑栈；**基底即 client 消费端** + 补装 zstd + 交付包整目录运行期挂载 + 容器内 podman 经宿主 socket 直通）；overlays/xmnn-deploy-kit 落盘（Containerfile + compose.yaml + smoke/ + .env.example）；docs/13-xmnn-deploy-kit-overlay.md 与命名空间注册（tasks/deploykit.py + __init__.py 四栈）同步；面向无法 `pip install -e tasks/pyproject.toml` 装出 xmsdk 的受限服务器
- 2026-09-21 | refactor | 移除已迁出栈的规则主题与资产索引条目（该栈随客户离线交付链路整体迁出为独立应用 apps/containers/offline-delivery）；规则文件由 7 个减为 6 个，`rules/` 目录结构与本文档对应表同步收敛
- 2026-09-14 | feat | 新增第 6 个规则文件 monetize-overlay.md（monetize.* tvm-ffi 原生编译栈，C13）；overlays/agent-monetize-dev 落盘（apt clang + apache-tvm-ffi 轻量工具链、单一 cp314 GIL、纯 Python wheel + 8 任务），规格见 .trae/specs/infra-env/agent-monetize-dev-overlay/
- 2026-09-14 | feat | 新增第 5 个规则文件 native-overlay.md（native.* 开发/打包栈，C12）；overlays/native-dev 落盘（双 ABI 工具链镜像 + 自包含打包内核 + 8 任务），规格见 .trae/specs/infra-env/xmnn-dev-overlay/
- 2026-09-13 | feat/refactor | 新增第 4 个规则文件 quant-overlay.md（quant.* podman-compose 工作负载栈，C11）；onnx-quantized 完整迁移至 overlays/onnx-quantized（薄叠加镜像+compose 栈+6 任务），machine E2E 全通过
- 2026-09-10 | fix | 补全容器内 EACCES（C-I2）诊断与修复闭环（socket 属组自适应）；`inv load` / `inv run` 增加 podman 就绪预检与中文提示
- 2026-09-09 | fix | B-scheme 宿主 socket 直通端到端连通；`inv load` 镜像缓存完整性校验；`ensure_known_hosts` / `refresh_host_keys` 修复
- 2026-09-08 | feat/fix | 默认目标镜像泛化为 `jupyter-podman-client` 管理枢纽（2.82 GB → 1.80 GB）；修复非 root entrypoint 致 `chpasswd` 失败退出；修复容器内 SDK socket ENOENT（C-I1）
- 2026-09-07 | feat | 初始化 client 端 AI 资产容器：AGENTS.md + .agents/README + 3 rules（invoke-tasks / sdk-connection / windows-wsl）+ CHANGELOG；对齐 README.md §5 WSL 支持与 .env.example 双文档；同时完成 `tasks/` → `src/jpman_client/tasks/` 布局迁移与 `env.*` 自举命名空间新增
- 2026-08-31 | init | 消费端首次拆分；目录结构预留（本 changelog 条目倒推补录）
