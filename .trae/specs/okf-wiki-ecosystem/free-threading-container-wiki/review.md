# Independent Review

## CP-R1：事实、来源与计数
- [x] **Type**: `rule`
- **Covers**: AC-1、TR-1.1、TR-1.2
- **Evidence**: 独立 Review R1 确认 F-001～035、E-001～012、V-01～09 连续无重号；IR1-01/02 已补 S22～S24 并收窄 F-020，关闭。

## CP-R2：镜像构建与运行时实测
- [x] **Type**: `rule`
- **Covers**: AC-2、TR-3.1、TR-3.2
- **Evidence**: 2026-12-10 最终 amd64 两档构建成功；verify 均为 `build_supports_ft=true`、`gil_enabled=false`、UID 65532；pip/SSL/SQLite 与生命周期记录见 `references/local-validation.md`。Docker/arm64 不作为已验证项。

## CP-R3：管理 CLI 参数与默认边界
- [x] **Type**: `rule`
- **Covers**: AC-3、TR-4.1
- **Evidence**: mock 断言覆盖 `exec NAME --tty -- ...`、`exec --tty NAME -- ...`、无 TTY exec 与 run；输出 argv 不含 `--`，包含 `-t`/`--init`/只读/资源/home/workspace 卷。真实引擎最终新增参数仍需目标环境复跑。

## CP-U1：OKF 可读性与决策质量
- [x] **Type**: `rubric`
- **Covers**: AC-5、TR-3.3
- **Scale**: 1-5
- **Anchors**: 1 = 无法选型或误述安全边界；3 = 信息齐全但权衡分散；5 = 读者可按场景选择路线、复制最小闭环并清楚未验证边界
- **Pass Threshold**: >= 4
- **Score**: 4
- **Evidence**: 5 个按问题组织的概念页、两档镜像、agent 闭环、故障表与选型树；IR1-04 明确 CLI 不是授权边界。扣分点：Docker/rootless/arm64 尚未第二环境复现，模式仍为 L1-draft。

## CP-R4：结构与质量门
- [x] **Type**: `rule`
- **Covers**: AC-4、TR-5.1～5.3
- **Evidence**: 包内链接/frontmatter、Mermaid、UTF-8、文件名、F/E/V/S/K 与 TOML 日期检查通过；Sphinx dummy 退出 0，`WARNING` 行无本包路径；整站 1682 条警告均在他处/既有目录，未宣称零警告。最终 CLI 真实生命周期通过。其他会话改动未触碰。

## CP-R5：未验证场景测试计划
- [x] **Type**: `rule`
- **Covers**: AC-6、TR-7.1、TR-7.2
- **Evidence**: 新增 24 个唯一 ID，覆盖平台/运行时 8、应用/性能 5、Agent/运维/安全/供应链 11；全文声明 PLANNED。补充 Docker Desktop 与 Engine 分测、真实依赖安装持久性、磁盘测试限额、GIL/FT 公平对比、裸 CLI 不限制 cp 路径、GPU 厂商边界。链接/Mermaid/UTF-8/TOML 与 Sphinx 结果见最终验证。

## CP-R6：首轮测试执行真实性与覆盖声明
- [x] **Type**: `rule`
- **Covers**: AC-2、AC-3、AC-5、AC-6 的实测边界
- **Evidence**: 24 个用例均有最终状态：严格按完整子条件为 1 PASS、17 PARTIAL、4 BLOCKED、2 NOT-APPLICABLE；无已确认产品级 FAIL。独立 Review R4 曾指出首轮 8 PASS 口径过宽，7 个缺子项用例降为 PARTIAL；R5 复核确认 musl 的全静态分支属于计划允许的显式范围排除，因此保留动态 musl+numpy 的限定 PASS，同时新增“必测缺项不得抵销、允许排除必须显式声明”的判定规则。性能比方向已修正。关键数值包括 numpy/pandas/musl 导入、GIL 回退、并发结果、性能离散度、rootless subuid/cgroup、OOM/PID/tmpfs、SIGTERM/僵尸、OCI 层大小和 Grype 严重度。
- **Limitation**: 这是首轮受限环境报告，不是全平台/真实业务验收。Docker、arm64、Windows 原生 Podman、AGENT-POLICY、完整 CUDA、真实应用、完整 SBOM/验签与 Registry 拉取计时仍未关闭。报告已明确区分测试夹具修正与产品缺陷。
- **Review R4**: 独立 Reviewer 首轮指出 7 个用例 PASS 口径过宽（P1）及性能比方向/GPU 状态不一致（P2）。实施者将 7 项降为 PARTIAL、同步计数为 1/17/4/2、修正为 GIL/FT 耗时比 1.79/2.04 并统一 GPU 状态；复审结论 **PASS**，无新 P0/P1。此 PASS 仅指报告状态映射，不是运行时全量验收。该计数是 R4 时点的历史口径，已被 R5 取代。
- **Review R5（本次口径修复）**: 对 R4 后的状态逐行回读计划，确认 `LIB-MUSL-01` 的全静态分支允许通过支持矩阵排除，动态 musl 的解释器、CA/pip 与 numpy 扩展证据齐备，故保留限定范围 PASS；未把“完整业务依赖栈”这一计划外条件强加给它。其余 7 项维持 R4 的 PARTIAL。当前计数为 1/17/4/2，计划已明确“必测缺项”与“允许排除”的边界。

## Review History

### Review R1
- **Result**: `fail`（仅 P2 可行动项；无 P0/P1）
- **Reviewer**: 全新上下文 general-purpose 只读 agent
- **Evidence**: 4 项 P2：F/E 来源混编、Fedora 结论超范围、exec 选项解析、白名单表述过强。
- **Remediation**: 4 项均已修改；exec mock 首次失败后继续修正并复跑通过；详见知识包 `references/adversarial-review.md` B.4。

### Review R2
- **Result**: `pass`
- **Reviewer**: 第二位全新上下文 general-purpose 只读 agent
- **Evidence**: 结论 PASS，无 P0/P1；另列 4 项 P2 + 1 项 P3（Fedora 泛称、自动用户安装证据、总入口计数、rm 前停止、G4 待更新）。实施者已逐项修正，并在 WSL root Podman 完成最终 CLI 端到端回归。
- **Residual**: Docker、Windows 原生/rootless Podman、arm64、真实 C 扩展与业务负载未验证；这些是环境覆盖缺口，不冒充已通过。

### Review R3（测试计划专项）
- **Result**: `pass`（计划文档审查，不是运行时测试执行）
- **Reviewer**: 独立 general-purpose 只读 agent
- **Evidence**: 首轮无 P0，提出 SUPPLY-01 验签范围不足（P1）、musl/Windows 可执行性与网络探测授权边界（P2）。实施者分别补基础镜像/PBS/最终镜像验签与无效签名拒绝、前置设计/范围排除、授权目标与模拟元数据；复审确认 3 项关闭，24 个 ID 与 PLANNED 口径未变。
- **Verification**: 链接/frontmatter、Mermaid、UTF-8、文件名（含未跟踪工作树）、24 用例与 11/11 TOML 对账通过；隔离 Sphinx 成功读取 11 个源文件且新增页无警告，8 条包外 xref 警告仅由隔离复制造成；整站构建成功，警告净变化归属其他会话文件。
