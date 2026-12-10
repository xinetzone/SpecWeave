---
type: Reference
title: "信源台账"
category: tech
status: verified
date: 2026-12-10
source: "https://docs.python.org/3.15/ | https://github.com/astral-sh/python-build-standalone"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/references/source-inventory.toml"
---
# 信源台账

> 采集时点：2026-12-10（Asia/Shanghai）。级别：**P0** 官方规范、官方仓库/注册表与可复核结构化数据；**P1** 项目方文档与 issue 中的维护者陈述；**K** 本地只读知识包锚点。第三方发行物的“存在与哈希”属于 P0 注册表事实，其安全与性能主张仍按项目方材料看待。

## S01～S24

| 键 | 级别 | 信源 | URL / 本地位置 | 支撑事实与备注 |
|---|---|---|---|---|
| S01 | P0 | python.org FTP：3.15.3 发布目录 | <https://www.python.org/ftp/python/3.15.3/> | F-001；页面显示 2026-12-08 与源码包大小 |
| S02 | P0 | docker-library/python `versions.json` | <https://raw.githubusercontent.com/docker-library/python/master/versions.json> | F-002；读取时 3.15 = 3.15.3，变体无 t；动态文件，后续会变化 |
| S03 | P0 | Docker Hub API：library/python 标签查询 | <https://hub.docker.com/v2/repositories/library/python/tags?name=3.15t&page_size=100> | F-003；返回 count=0；只覆盖该名称查询 |
| S04 | P0/P1 | docker-library/python issue #1082 | <https://github.com/docker-library/python/issues/1082> 与 GitHub REST API | F-004、F-005；open、11 评论、最后更新 2026-11-14；维护者意见不是交付承诺 |
| S05 | P0 | Python 3.15 HOWTO：Python support for free threading | <https://docs.python.org/3.15/howto/free-threading-python.html> | F-006、F-007；构建识别、GIL 自动启用、线程安全与限制 |
| S06 | P0 | Python 3.15 命令行与环境变量 | <https://docs.python.org/3.15/using/cmdline.html#envvar-PYTHON_GIL> | F-008；`PYTHON_GIL=0/1` 与 `-X gil` 优先级 |
| S07 | P0 | Astral PBS 最新 release | <https://github.com/astral-sh/python-build-standalone/releases/latest> | F-011；20261208 release notes，CPython 3.15.2 → 3.15.3 |
| S08 | P0 | GitHub API：PBS 最新 release 资产 | <https://api.github.com/repos/astral-sh/python-build-standalone/releases/latest> | F-012、F-013；资产名、字节数、`digest=sha256:...`；查询时 tag=20261208 |
| S09 | P0/P1 | PBS 运行发行物文档 | <https://github.com/astral-sh/python-build-standalone/blob/main/docs/running.md> | F-014、F-015、F-016 相关；install_only_stripped、glibc/musl 与静态扩展限制 |
| S10 | P0 | uv：Python versions / Free-threaded Python | <https://docs.astral.sh/uv/concepts/python-versions/#free-threaded-python> | F-016；3.14+ 发现规则、显式 `t`/`+freethreaded`、`+gil` |
| S11 | P1 | uv：Docker 集成 | <https://docs.astral.sh/uv/guides/integration/docker/> | F-017；列出 uv + 常规 Python 镜像，未据此推断 FT 镜像 |
| S12 | P1 | Python Free-Threading Guide：Installing CPython / Use containers | <https://py-free-threading.github.io/installing-cpython/> | F-018、F-019、F-022 相关；manylinux/musllinux 与源码构建 |
| S13 | P0 | pypa/manylinux | <https://github.com/pypa/manylinux> | F-019；轮子构建镜像定位；具体标签与 Python 版本需查目标 release |
| S14 | P0 | Fedora/openSUSE 包索引示例 | <https://rpmfind.net/linux/RPM/fedora/updates/44/aarch64/Packages/p/python3.15-freethreading-libs-3.15.2-1.fc44.aarch64.html> | F-020；仅证明发行版存在相关包，不代表所有版本/架构 |
| S15 | P1 | NVIDIA NGC distroless Python 3.15 页面 | <https://catalog.ngc.nvidia.com/orgs/nvidia/distroless/containers/python/3.15-v4.0.1> | F-021；搜索摘要显示 3.15 常规镜像，未取得 FT 证据，故不推荐 |
| S16 | P0 | Distroless `cc-debian13:nonroot` manifest | <https://gcr.io/distroless/cc-debian13:nonroot> | F-023；OCI index 含 amd64/arm64 等；实际构建成功拉取 |
| S17 | P0 | Docker Engine security | <https://docs.docker.com/engine/security/> | F-024；daemon 攻击面与目录共享风险 |
| S18 | P1 | OWASP Docker Security Cheat Sheet | <https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html> | F-025；不要暴露 Docker socket |
| S19 | P0 | Podman `podman-run` 手册 | <https://docs.podman.io/en/latest/markdown/podman-run.1.html> | F-026、F-031；隔离模型与 run 选项 |
| S20 | P0 | Docker Engine CLI 参考 | <https://docs.docker.com/reference/cli/docker/> | F-028；与 Podman 相近的生命周期命令；具体版本以本机为准 |
| S21 | K | SpecWeave `projects/AGENTS.md` | `projects/AGENTS.md` | F-035；awesome-okf-xs 为子项目，主仓不直接修改 |
| S22 | E | 本次 Podman 5.7.1 构建日志（WSL，OCI 格式） | 命令 `podman build ...`；关键输出已摘录于 F-027/E-012 | F-027；只证明该次构建出现 `HEALTHCHECK` 忽略警告，不是官方版本对比结论。原始日志为临时产物，不作为长寿命链接 |
| S23 | P0 | pip install 文档：`--user` | <https://pip.pypa.io/en/stable/cli/pip_install/#cmdoption-user> | F-030；用户安装目录通常为 `~/.local/`，详见 `site.USER_BASE` |
| S24 | P0 | Python 3.15 `site` 模块：`USER_BASE` / `USER_SITE` | <https://docs.python.org/3.15/library/site.html#site.USER_BASE> | F-030；用户站点路径与启用状态 |

## K：本地只读知识包锚点

根目录：`projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/`。该包生成于 2026-12-05，共 17 个内容文档（F-032），本任务已全部通读。

| 锚点 | 本地文件（相对本页） | 采用内容 |
|---|---|---|
| K-001 | [01-pep703-design.md](../../../../../../projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/concepts/01-pep703-design.md) | 双构建、`Py_GIL_DISABLED`、`cp315t`、`Py_mod_gil` 与 ABI 背景 |
| K-002 | [abi3t-wheels.md](../../../../../../projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/examples/abi3t-wheels.md) | `abi3t`/`abi3.abi3t`、FT 不加载普通 `abi3.so`、wheel 标签 |
| K-003 | [09-costs-limits.md](../../../../../../projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/concepts/09-costs-limits.md) | 单线程 1%～8%、内存 +15～20% 的来源与边界 |
| K-004 | [install-and-verify.md](../../../../../../projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/examples/install-and-verify.md) | 源码 `--disable-gil`、三层验证与 GIL 回退排查 |
| K-005 | [index.md](../../../../../../projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/index.md) 与 [log.md](../../../../../../projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/log.md) | 17 个内容文档、初始日期 2026-12-05 |
| K-006 | [ecosystem-status.md](../../../../../../projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/references/ecosystem-status.md) | L1 轮子/L2 导入/L3 并行三层，纯 Python 与 C 扩展差异 |
| K-007 | [07-runtime-switch.md](../../../../../../projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/concepts/07-runtime-switch.md) | `PYTHON_GIL`、运行时识别与逐模块排查 |

> 上述 K 链接从 `references/` 出发需要回退六层到 SpecWeave 根：`references → free-threading-container-wiki → tech → dev → knowledge → docs → SpecWeave`。若链接检查器对子模块路径有特殊规则，以实际校验结果为准；不在本包复制上游全文。

## 未取证与不使用的材料

1. 未取得任何企业内部镜像、私有 registry 或生产部署数据。
2. 未实测 NVIDIA distroless 是否提供 FT，故只记录“未证明”，不写“不支持”。
3. 未使用第三方性能文章作为容器性能依据。
4. 未把 Docker Hub 搜索结果扩展为“所有第三方注册表都没有 FT 镜像”。
5. 未记录任何凭证、代理地址、内部主机名或个人路径。
