---
type: Log
title: "free-threading-container-wiki 生成日志"
category: tech
status: verified
date: 2026-12-10
source: "session sc-20261210-free-threading-containers"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/log.toml"
---
# 生成日志

## 2026-12-10 — 初始版本

- 用户要求：用七概念方法论全面学习 `projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading`，调研 Python 3.15t/no-GIL 的 Docker/Podman 最小容器与 agent 管理，生成 OKF Wiki 指南。
- 公开性判定：输入为公开开源知识、官方文档与公开注册表；产出落主仓 `docs/knowledge/dev/tech/`。未修改 awesome-okf-xs 子模块。
- R：通读上游 17 个内容文档；核验 Python 3.15.3、docker-library versions.json、Docker Hub 标签、issue #1082、PBS 20261208 资产与 SHA-256、uv/Podman/Docker/OWASP 等来源；形成 F-001～F-035。
- 实测：在 WSL Podman 5.7.1/amd64 构建 slim 与 distroless；验证 FT/GIL/ABI、pip、SSL、SQLite、非 root、只读根、资源限制、卷、exec/cp 与 SIGTERM；形成 E-001～E-012。
- I/E：形成 3 条四元组洞察与“运行时与控制面分离”模式（L1-draft）。
- V：9 条意见，覆盖四视角与安全边界；修正强制 `PYTHON_GIL=0`、体积口径、home 卷、PID 1 停止、arm64/Docker 未验证表述等。
- 配套资产：`examples/Containerfile`、`compose.yaml`、`agent_container.py`、`agent-entrypoint.py`、`verify_runtime.py`。
- 独立审查：V 记录 9 条；Review R1 提出 4 项 P2 并修复；Review R2 结论 PASS（无 P0/P1），另提出 4 项 P2 + 1 项 P3，均已修正或更新 G4。
- 最终 CLI：在 WSL root Podman 5.7.1 实跑 `run/verify/exec/status/stop/start/stop/rm`，`--init`、home/workspace 卷、资源限制与只读根生效，测试容器和卷已清理。
- 质量门：文件名规范、UTF-8（10 个 Markdown）、链接/frontmatter（最终 33 个本地引用）、Mermaid（0 错误）、F/E/V/IR/S/K 编号对账、10 个 TOML 与 Python AST/mock 均通过；Sphinx dummy 构建成功，本包无 WARNING，整站有 1682 条既有/他处警告，不宣称零警告。
- 增量：新增 `references/unverified-scenarios-test-plan.md`，将未验证范围拆为 24 个 PLANNED 用例（平台 8、应用/性能 5、Agent/运维/安全/供应链 11），含 A/B/C 适用级别、冻结输入、通过条件、发布门槛与脱敏记录格式；未执行这些用例。包内 Markdown/TOML 计数由 10 调整为 11，README 参考数由 3 调整为 4。
- 测试计划审查：独立只读审查提出 1 项 P1（验签范围）与 2 项 P2（musl/Windows 可执行性、网络探测授权），修正后复审 PASS；该 PASS 仅指计划文档，不代表任何 PLANNED 运行时用例已执行。
- 测试计划构建验证：隔离 Sphinx 成功读取 11 个源文件，新增页无 WARNING；8 条 `myst.xref_missing` 仅因隔离副本未包含包外 awesome-okf-xs 上游文档，完整仓库链接/frontmatter 检查已通过。整站 dummy 构建成功并报告 1683 条他处警告；警告集合净变化来自其他会话的未挂载文档与既有断链变化，本包无新增警告。
- 测试执行：按 24 项计划完成首轮可执行范围，按完整用例子条件严格计数为 1 PASS、17 PARTIAL、4 BLOCKED、2 NOT-APPLICABLE、0 个已确认产品级 FAIL（首轮宽口径曾记 8/10，R4 将 7 个缺子项用例收紧为 PARTIAL；R5 复核确认 musl 的全静态分支可按计划排除，保留其动态运行时+numpy 的限定 PASS，并补充“允许排除”与“必测缺失”的判定边界）；新增 `references/test-execution-20261210.md`。覆盖 Compose、rootless、musl+numpy、numpy/pandas、GIL 回退、并发正确性、性能 A/B、agent 任务、资源/信号/pip/网络/卷/隔离、Grype 与 OCI 计量；Docker、arm64、Windows 原生 Podman、远程策略、完整 CUDA 与真实业务仍未完成。
- 未执行：git commit、git push、awesome-okf-xs 索引/计数修改；测试报告中标记 BLOCKED/PARTIAL 的平台与业务覆盖。

## 复跑与增量规则

1. 先读 `index.md` 事实表、信源台账与本日志，避免重复编号。
2. 版本变化时更新对应 F/E 记录与 Containerfile 参数；不要只改正文版本而遗漏哈希、镜像标签与体积。
3. 新增事实从 F-036 起编号；新增实测从 E-013 起编号，不重排既有编号。
4. 若官方开始提供 `python:3.15t`，先核验变体、ABI 与维护状态，再修改推荐路线，并保留 PBS 方案作为可复现替代。
5. 若在 Docker、rootless Podman 或 arm64 完成验证，把结果追加到 `references/local-validation.md`，同步收紧 index 的“未验证”声明。
