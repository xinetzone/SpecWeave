---
type: Reference
title: "V 对抗审查记录"
category: tech
status: verified
date: 2026-12-10
source: "本知识包初稿与参考实现的四视角审查"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/references/adversarial-review.toml"
---
# V 对抗审查记录

> 审查对象：本包初稿的事实表、5 个概念页、Containerfile、compose 与管理 CLI。审查采用四个视角；以下意见不是排版客套，每条都指向一个可能导致错误部署或错误结论的点。

## B.1 意见、裁定与回归

| 编号 | 视角 | 攻击点 | 裁定与修正 |
|---|---|---|---|
| V-01 | 魔鬼代言人 | 把 `PYTHON_GIL=0` 写进镜像全局 ENV，可能压过扩展的自动回退保护；“默认无 GIL”不该等于“强制关 GIL” | **采纳**。从 Containerfile 两个运行阶段删除 `PYTHON_GIL=0`；04/05 页明确不建议全局强制，只有调用方理解风险时才显式覆盖；最终镜像重跑探针为 `gil_enabled=false`。关闭位置：`examples/Containerfile`、`concepts/04-security-and-operations.md` §4.5、`concepts/05-selection-and-verification.md` §5.4 |
| V-02 | 魔鬼代言人 | 117/170 MB 是本地未压缩大小，容易被读者当成 Registry 拉取量；基础镜像共享层也会影响记账 | **采纳**。index 事实口径、01 页“最小的四种口径”和实测页均加限定；最终改为精确字节数，声明未测压缩层。关闭位置：`index.md` E-001/E-002、`concepts/01-landscape-and-terms.md` §1.3、`references/local-validation.md` V.2/V.8 |
| V-03 | 魔鬼代言人 | “官方没有 FT 镜像”若不加范围，会被理解成没有任何容器方案；NVIDIA/manylinux/发行版已有不同形态 | **采纳**。改为“未找到官方 `python:3.15t` 标签”，并列 manylinux、Fedora/openSUSE、第三方应用镜像与 PBS；NVIDIA 只记“未证明 FT”，不写“不支持”。关闭位置：`concepts/01-landscape-and-terms.md` §1.2、`concepts/05-selection-and-verification.md` §5.1、信源 S14/S15 |
| V-04 | 新人 | 读者可能直接复制 `python:3.15t`；也可能不知道 `python3.15` 与 `python3.15t`、构建支持与当前 GIL 的区别 | **采纳**。01 页增加四层概念表与三层断言；02 页给出可复制的 Docker/Podman 构建、运行和期望 JSON；管理 CLI 的 `verify` 通过 stdin 执行探针。关闭位置：`concepts/01-landscape-and-terms.md` §1.1、`concepts/02-minimal-image-build.md` §2.4、`examples/verify_runtime.py` |
| V-05 | 新人 | distroless 没有 shell，读者按常规 `docker exec -it ... bash` 排障会失败；pip 还可能报 termcap | **采纳**。导航与故障表明确 slim/distroless 的排障差异；distroless 用 Python exec/cp；记录 termcap 警告不影响安装并设 `TERM=dumb`。关闭位置：`concepts/04-security-and-operations.md` §4.5、`references/local-validation.md` V.4 |
| V-06 | 老板 | “最小、安全、agent 管理”可能被理解为可直接用于不可信多租户生产；没有成本、SLA、漏洞修复与强隔离边界 | **部分采纳**。补充 socket 高权限、非 root、cap-drop、资源限额、网络策略、供应链重建和“容器不是强多租户边界”；明确无 SLA、无远程认证/审计、无生产 benchmark。企业采购与合规承诺不属于本次可取证范围，未编造。关闭位置：03 §3.1、04 §4.1/§4.4/§4.6、05 §5.6、index 局限 |
| V-07 | 未来 | 把 3.15.3、PBS 20261208、amd64 SHA 写死会很快过期；arm64 哈希存在不等于已验证 | **采纳**。构建参数化版本/release/双架构 SHA，文档写升级五步和基础镜像 digest 固定；明确 arm64、Docker、musl、GPU 未测，设置 2027-06-10 stale_after 与官方镜像出现等触发器。关闭位置：`examples/Containerfile`、02 §2.5、index 局限、信源 S02/S04 |
| V-08 | 完整性攻击者 | 只读根 + 非 root + `--read-only` 可能让 pip 用户目录不可写；`sleep infinity` 停止会 SIGKILL；管理 CLI 的 cp 示例可能复制不存在的文件 | **采纳**。增加 `/home/nonroot` 命名卷和 `/tmp` tmpfs；入口处理 SIGTERM/SIGINT，管理命令加 `--init`；实测记录把早期 SIGKILL 与新入口结果分开，cp 验收改为先生成文件。关闭位置：`examples/agent-entrypoint.py`、`examples/agent_container.py` run、`examples/compose.yaml`、实测 V.5/V.7 |
| V-09 | 边界攻击者 | 管理 CLI 若被当远程控制面，或用 shell 拼接用户输入，会产生命令注入/未授权操作；`exec` 的参数转发也可能吞掉 `--` | **采纳**。文档明确它只是宿主机本地适配器，不是认证服务；实现使用 subprocess 参数数组，`exec` 去掉首个 `--`，`logs` 不 follow，`rm` 默认保留卷。仍需在真实 agent 集成时限制容器名、镜像、挂载和网络，已列为部署责任。关闭位置：`examples/agent_container.py`、03 §3.1/§3.4、04 §4.1 |

## B.2 回归确认

- **V-01 关闭**：最终 Containerfile 两个运行 ENV 均无 `PYTHON_GIL`；两版最终 `verify_runtime.py` 输出 `"gil_enabled": false`。
- **V-02 关闭**：index E-001/E-002 与 01 §1.3 使用最终精确字节数；全文搜索“118 MB/117 MB”仅保留约数语境且带“未压缩”限定。
- **V-03 关闭**：01 §1.2 标题与正文限定为“官方 `python` 镜像”，并列出其他容器路径；没有“所有 FT 镜像都不存在”的句子。
- **V-04 关闭**：02 §2.3/§2.4 命令已按实际构建目录和镜像标签核对；最终 amd64 构建与两版探针成功。
- **V-05 关闭**：最终 distroless ENV 含 `TERM=dumb`；故障表保留无 shell 与 termcap 两条。
- **V-06 关闭**：04 已补生产边界；没有声称通过多租户、SLA、SBOM 或漏洞扫描验收。
- **V-07 关闭**：Containerfile 含 `TARGETARCH`、两个 `PBS_SHA256_*` 和基础镜像 ARG；arm64 未验证项在 index、02、实测三处一致。
- **V-08 关闭**：入口文件与 home 卷参数存在；早期停止失败没有被删改，而是作为反例保留；最终 Docker/Windows 宿主链路仍明确列为首次复跑项。
- **V-09 关闭**：代码中所有运行时调用均为 list argv，没有 `shell=True`；`exec` 对 `--` 做一次剥离。远程认证、授权和审计被明确排除。

**V 门裁定**：意见 9 条，覆盖魔鬼代言人（V-01～03）、新人（V-04/05）、老板（V-06）、未来（V-07）与安全/边界攻击（V-08/09）；采纳 8 条、部分采纳 1 条，全部有对应修正或显式未取证边界，**V 门通过**。

## B.4 独立 Review R1 追加（2026-12-10）

全新上下文的只读审查未发现 P0，提出 4 项 P2，均已处理：

| 编号 | 发现 | 回归处置 |
|---|---|---|
| IR1-01 | F-027/F-030 的来源混有实测，“35 条外部事实”表述不准 | 新增 S22（明确标为本次构建日志）与 S23/S24（pip/site 官方文档）；F-029/F-031 的证据编号改为对应实测；index summary 改为“35 条编号事实（外部/上游锚点）” |
| IR1-02 | F-020 的 Fedora 43/openSUSE 结论超出单个 Fedora 44 信源 | 收窄为“RPM Find 的 Fedora 44 aarch64 条目存在”，并明确不代表其他版本/架构/openSUSE |
| IR1-03 | `exec NAME --tty -- ...` 可能被 REMAINDER 吞掉选项 | 在 argparse 前按首个 `--` 分割容器 argv；用 mock 验证 `exec NAME --tty -- python3.15t -VV` 生成 `exec -i -t NAME python3.15t -VV`，且 `--` 不进入容器 argv |
| IR1-04 | “白名单”易被误读为脚本已限制镜像/路径/网络 | 03 §3.1、I-3 行动、05 验收表与模式迁移均改为“子命令适配，不是资源授权边界”；明确任意 `--image`/`--workspace`/`--network`/`cp` 需外层策略 |

**R1 结论**：4 项 P2 全部关闭；无新增 P0/P1。修复后重新运行 Python 语法、CLI 参数 mock、链接、Mermaid 与 Sphinx 检查，结果以 `log.md` 和最终汇报为准。

### Review R2 追加

第二位全新上下文 Reviewer 给出 **PASS（无 P0/P1）**，另指出 4 项 P2 与 1 项 P3：

| 编号 | 发现 | 处置 |
|---|---|---|
| IR2-01 | 01/05 页仍泛称 Fedora/openSUSE | 已改为“本次只核实 Fedora 44 aarch64 的一个 RPM 条目；其他版本/架构/openSUSE 另查” |
| IR2-02 | F-030 的“自动用户安装”超出显式 `--user` 实测 | 已改为“E-005 只测显式 `--user`，未测省略参数的自动选择” |
| IR2-03 | 知识库总入口仍写“35 条外部事实” | 已改为“35 条编号事实” |
| IR2-04 | start/restart 后直接非强制 rm 的示例会失败 | 03 与实测复跑清单均在 `rm` 前补 `stop`；需要强制删除时也可显式 `rm --force` |
| IR2-05 | index G4 仍为待复核 | 最终检查后更新为 PASS，并记录整站既有警告边界 |

## B.3 残留问题（不阻塞文档使用，但不得忽略）

1. 最终 CLI 的 Windows 宿主 → WSL Podman 连接未跑通；这是本机权限/连接问题，不等同于 Docker/Podman 不兼容。
2. `--init`、home 卷和最终镜像组合已于 2026-12-10 在 WSL root Podman 下端到端复跑通过；Docker、Windows 原生 Podman 与 rootless Podman 仍未验证。
3. 未做真实业务并发、第三方 C 扩展、arm64、GPU 与强隔离测试。
4. PBS 与基础镜像的长期 CVE 重建、签名和 SBOM 流程需要部署方建立。
