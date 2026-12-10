# Tasks

## Task 1：R 阶段事实采集与上游学习
- **Status**: `completed`
- **Priority**: high
- **Depends On**: None
- **Description**: 通读 free-threading 上游包，核验 3.15.3、官方镜像、PBS 资产、uv/manylinux、Podman/Docker 安全文档。
- **Acceptance Criteria Addressed**: AC-1
- **Test Requirements**:
  - `rule` TR-1.1：17 个上游内容文档全部读取，F-001～F-035 有来源键或 K 锚点。
  - `rule` TR-1.2：PBS amd64/arm64 资产名、大小与 SHA-256 来自 GitHub release API。
- **Completion Evidence**: `index.md` 事实表；`references/source-inventory.md` S01～S24、K-001～K-007。

## Task 2：I/E 阶段洞察与模式
- **Status**: `completed`
- **Priority**: high
- **Depends On**: Task 1
- **Description**: 形成镜像路线、体积/可运维性、控制面边界三条洞察，以及“运行时与控制面分离”模式。
- **Acceptance Criteria Addressed**: AC-1、AC-5
- **Test Requirements**:
  - `rule` TR-2.1：I-1～I-3 均含陈述/证据/反常识/行动。
  - `rule` TR-2.2：模式含适用/不适用、6 步、检验、6 反模式、跨域迁移、L1-draft 升级条件。
- **Completion Evidence**: `index.md` §2/§3；03/04/05 概念页。

## Task 3：构建与实测最小镜像
- **Status**: `completed`
- **Priority**: high
- **Depends On**: Task 1
- **Description**: 编写多阶段 Containerfile、入口与探针；在 WSL Podman 构建 slim/distroless 并验证运行时与生命周期。
- **Acceptance Criteria Addressed**: AC-2、AC-3
- **Test Requirements**:
  - `rule` TR-3.1：两档最终镜像构建成功，verify 输出 FT=true、GIL=false、UID=65532。
  - `rule` TR-3.2：pip/SSL/SQLite、只读根、资源限制、卷写入、exec/cp、重启与停止有记录。
  - `rubric` TR-3.3：最小化与可运维性权衡；scale 1-5；anchors 1 = 只给单一大镜像，3 = 有两档但无裁剪说明，5 = 两档+裁剪影响+体积口径+未测项；threshold >= 4。
- **Completion Evidence**: `references/local-validation.md` V.2～V.6；最终 inspect 169822298/117726091 字节；早期 sleep SIGKILL 与新入口停止结果均保留。

## Task 4：agent 管理 CLI 与独立审查修复
- **Status**: `completed`
- **Priority**: high
- **Depends On**: Task 2、Task 3
- **Description**: 提供 Docker/Podman argv 适配器，完成四视角 V 与独立 Review R1，修复来源和 exec 参数问题。
- **Acceptance Criteria Addressed**: AC-3、AC-5
- **Test Requirements**:
  - `rule` TR-4.1：三种 exec 形式与 run 参数 mock 断言通过。
  - `rule` TR-4.2：9 条 V 意见与 4 条 IR1 P2 均有裁定/回归位置。
- **Completion Evidence**: CLI mock 输出 `CLI mock assertions passed: exec x3, run x1`；`references/adversarial-review.md` B.4。

## Task 5：OKF 落盘、索引与质量门
- **Status**: `completed`
- **Priority**: high
- **Depends On**: Task 4
- **Description**: 写入 10 个 Markdown、10 个 TOML 镜像与 examples；登记 tech toctree 和知识库总入口；运行最终检查。
- **Acceptance Criteria Addressed**: AC-4
- **Test Requirements**:
  - `rule` TR-5.1：文件名、UTF-8、链接/frontmatter、Mermaid、TOML 日期和 Python 语法检查通过。
  - `rule` TR-5.2：Sphinx dummy 构建成功，本包无新增警告，整站既有警告不被冒充为零。
  - `rule` TR-5.3：本任务路径只包含本包、对应 TOML、两处索引和本 spec 三件套；其他会话改动保持原状且不进入本任务暂存/提交集合。
- **Completion Evidence**: 链接/frontmatter、UTF-8、Mermaid、文件名、编号/TOML 对账与 CLI mock 均退出 0；Sphinx dummy 成功且无本包 WARNING；`git status --short` 显示其他会话的 Skill/orca/task-report 改动仍在，未被本任务修改或暂存。

## Task 6：交付与提交边界
- **Status**: `completed`
- **Priority**: medium
- **Depends On**: Task 5
- **Description**: 向用户汇报产物、实测与未验证项；只提出提交建议，不自行 commit/push。
- **Acceptance Criteria Addressed**: AC-1～AC-5
- **Test Requirements**:
  - `rule` TR-6.1：最终回复包含可点击指南入口、验证结论、未测平台和未提交状态。
- **Notes**: 用户明确要求提交后才进入 C；awesome-okf-xs 子模块不直接修改。

## Task 7：未验证场景测试计划增量
- **Status**: `completed`
- **Priority**: high
- **Depends On**: Task 6
- **Description**: 将上一轮披露的未验证项整理为 24 个 PLANNED 用例，增加 A/B/C 适用级别、冻结输入、发布门槛与结果记录格式，并接入包内导航、toctree、README 和 TOML。
- **Acceptance Criteria Addressed**: AC-6
- **Test Requirements**:
  - `rule` TR-7.1：24 个用例 ID 唯一，覆盖全部已披露未验证场景；未执行项不写成 PASS。
  - `rule` TR-7.2：新增页链接/frontmatter、Mermaid、UTF-8、文件名与 TOML 检查通过，Sphinx 无本页警告。
- **Completion Evidence**: `references/unverified-scenarios-test-plan.md`；最终一致性与 Sphinx 输出。

## Task 8：执行24项计划并生成首轮报告
- **Status**: `completed`
- **Priority**: high
- **Depends On**: Task 7
- **Description**: 在可用 WSL amd64 Podman 环境执行平台、依赖、GIL、并发、性能、agent、运维、安全、供应链与分发用例；缺失平台/实现记 BLOCKED，部分覆盖记 PARTIAL，生成公开脱敏报告。
- **Acceptance Criteria Addressed**: AC-1～AC-6 的证据更新；不把未测场景写成 PASS。
- **Test Requirements**:
  - `rule` TR-8.1：24 个 ID 均有唯一最终状态和证据，计数与报告一致。
  - `rule` TR-8.2：实际执行命令、退出码、关键数值和失败边界可追溯；测试夹具错误与产品缺陷分开。
  - `rule` TR-8.3：报告接入 index/toctree/README/TOML，链接/UTF-8/Sphinx 通过。
- **Completion Evidence**: 1 PASS、17 PARTIAL、4 BLOCKED、2 NOT-APPLICABLE、0 个已确认产品级 FAIL（严格完整用例口径；唯一 PASS 为按计划排除全静态分支的动态 musl+numpy 范围，其余局部成功不抵销缺失子项）；报告 `references/test-execution-20261210.md`。Docker/arm64/Windows 原生/策略授权/完整 CUDA/真实业务仍未完成，发布限制已保留。
