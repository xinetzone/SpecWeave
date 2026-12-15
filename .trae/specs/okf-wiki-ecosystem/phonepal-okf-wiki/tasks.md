# Tasks

> **补写说明**：本文件于 2026-12-15 从既有过程件（[facts.md](facts.md)、[insights.md](insights.md)）
> 与已交付 wiki（[phonepal-wiki](../../../../docs/knowledge/dev/tech/phonepal-wiki/index.md)）反向还原，
> 不是实时执行记录。每条 Task 的 Completion Evidence 只引用实际存在的文件与已记录的数字；
> 本次未重跑的验证，均标注其来源。

## Task 1: 信源基线与公开性预检

- **Priority**: high
- **Status**: completed
- **Depends On**: None
- **Description**: 确认上游仓库版本锚点（无 tag 时以 commit + 日期锚定）；判定信源公开性；确认只读边界。
- **Test Requirements**:
  - **TR-1.1 (rule)**：版本锚点在 `facts.md` 与 wiki 信源登记两处一致。
  - **TR-1.2 (rule)**：公开性结论可复核（公开仓库、无访问控制、无付费墙）。
  - **TR-1.3 (rule)**：不修改上游仓库，不在 `external/` 留构建产物。
- **Completion Evidence**: `facts.md` 首段登记 `git@github.com:aduoge/xiaoman.git`、
  HEAD `580fdf750f946a6e411c3f54a86443c66aa46652`（2026-11-01，仓库无 tag，工作树干净）；
  wiki `references/00-source-inventory.md` 同口径。

## Task 2: R 阶段——事实采集与编号登记

- **Priority**: high
- **Status**: completed
- **Depends On**: Task 1
- **Description**: 逐文件通读 `main` 源码，按「代码里有什么」登记编号事实，每条带源码路径与 1-based 行号；因果与设计意图不写入事实层。
- **Test Requirements**:
  - **TR-2.1 (rule)**：F 编号从 F-001 起连续，无跳号。
  - **TR-2.2 (rule)**：每条事实带文件路径与行号，可逐条回查。
  - **TR-2.3 (rule)**：`facts.md` 不出现因果词与设计意图判断。
- **Completion Evidence**: `facts.md` 共 82 条（F-001～F-082），按 `^F-\d{3}:` 计数复核为 82；
  覆盖 8 个 Gradle 模块（`core-api`、`core-llm`、`core-memory`、`core-skills`、`core-sentinel`、
  `core-agent`、`hands`、`app`）。

## Task 3: I 阶段——四元组洞察与知识地图

- **Priority**: high
- **Status**: completed
- **Depends On**: Task 2
- **Description**: 冻结 4 条四元组洞察（陈述/证据/反常识/行动）；设计四层知识地图（入门 → 运行主链路 → 数据与扩展 → 迁移）；建立概念页与 F 编号的覆盖映射。
- **Test Requirements**:
  - **TR-3.1 (rule)**：每条洞察四元组完整，证据只引 F 编号。
  - **TR-3.2 (rule)**：洞察之间不重叠，且不混入事实层。
  - **TR-3.3 (rule)**：映射表列出的每个文档都必须真实存在。
- **Completion Evidence**: `insights.md` 含 4 条洞察与四层知识地图；文末映射表覆盖
  `concepts/00`～`10` 与 `examples/01`～`03`，共 14 个文档，均已在 wiki 中落地。

## Task 4: E 阶段——概念页、示例与 references 落盘

- **Priority**: high
- **Status**: completed
- **Depends On**: Task 3
- **Description**: 按「references → concepts → examples → 各级 index」顺序生成 wiki；每篇单一职责、可独立阅读并回指 F 编号。
- **Test Requirements**:
  - **TR-4.1 (rule)**：每篇有 frontmatter（title/status/stale_after/sources 等）。
  - **TR-4.2 (rule)**：不整段抄录源码，只保留解释所需的短片段与方法签名。
  - **TR-4.3 (rule)**：三级 toctree 可达（concepts / examples / references）。
- **Completion Evidence**: 产出 11 篇 concepts、3 篇 examples、3 篇 references
  （`00-source-inventory`、`01-api-map`、`02-adversarial-review`），加 `index.md`、`log.md` 与各级 README，
  与 wiki 目录实测一致。

## Task 5: V 阶段——机械核验与四视角审查

- **Priority**: high
- **Status**: completed
- **Depends On**: Task 4
- **Description**: API 符号存在性扫描、计数断言复核、链接与 frontmatter 检查、四视角对抗审查，并修复审查发现的问题。
- **Test Requirements**:
  - **TR-5.1 (rule)**：每个结论有可复核证据；未执行的验证必须写明「未执行」。
  - **TR-5.2 (rule)**：计数断言由独立脚本重算，与正文逐项比对。
  - **TR-5.3 (rule)**：审查发现的问题逐条记录处理方式。
- **Completion Evidence**: wiki `references/02-adversarial-review.md` 记录：141/141 API 符号存在、
  22/22 计数断言一致、首轮 8 处断链（创建该文件后复跑通过：22 个文件 / 129 条本地引用）、
  修复 5 处表述问题 + 1 处结构问题；四视角结论见该文件 §2，未执行项见 §4。

## Task 6: C 阶段——落库、索引登记与门禁

- **Priority**: high
- **Status**: completed
- **Depends On**: Task 4, Task 5
- **Description**: 落盘到 `docs/knowledge` 对应分类，登记上层索引，运行链接门禁；不执行 push。
- **Test Requirements**:
  - **TR-6.1 (rule)**：wiki 位于 `docs/` 文档中心对应目录，且上层索引可检索到。
  - **TR-6.2 (rule)**：链接检查退出码为 0。
  - **TR-6.3 (rule)**：不把 `.temp` 一次性脚本作为长寿命引用。
- **Completion Evidence**: 交付提交 `9492ff67f`；`docs/knowledge/dev/tech/README.md`
  「Wiki 教程系列」表已列本包；2026-12-15 复跑链接检查：26 个 Markdown 文件、
  162 条本地引用全部有效，退出码 0。

## Task Dependencies

- Task 1 → Task 2 → Task 3 → Task 4 → Task 5 → Task 6

## Out of Scope

- **未执行项**：Gradle 构建与单元测试实跑（缺 Android SDK 35 + JDK 17 组合）、真机安装与运行、
  模型 API 调用（无 API Key）、上游仓库远程可访问性校验（无凭据）。四项均在
  `references/02-adversarial-review.md` §4 明示。
- **Git push**：本 spec 与 wiki 均只在本地提交，未推送远端。
