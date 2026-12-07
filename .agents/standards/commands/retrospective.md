---
id: "retrospective"
title: "复盘指令集"
source: "AGENTS.md#复盘指令"
x-toml-ref: "../../../.meta/toml/.agents/standards/commands/retrospective.toml"
---

# 复盘指令集

## 触发条件

- 项目里程碑完成
- 任务迭代周期结束
- 重大问题或故障发生后
- 用户明确请求复盘

## 输入规范

| 参数 | 类型 | 必选 | 说明 |
|------|------|------|------|
| scope | string | 是 | 复盘范围：`project`/`iteration`/`task`/`incident` |
| time_range | string | 否 | 时间范围，如 `2024-01-01..2024-01-31` |
| participants | list | 否 | 参与角色列表 |
| focus_areas | list | 否 | 重点关注领域 |

## RACI责任分配矩阵

**RACI模型说明**：
- **R** = 负责执行（Responsible）：实际完成工作的角色
- **A** = 最终审批（Accountable）：对结果负最终责任，拥有最终决策权，每项活动有且仅有一个A
- **C** = 需咨询（Consulted）：决策前需征求意见、提供专业输入的角色，双向沟通
- **I** = 需知会（Informed）：决策后需告知进展与结果的角色，单向沟通

| 复盘核心活动 | orchestrator | architect | developer | reviewer | tester | co-founder |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| 触发复盘与范围定义 | **R/A** | C | C | C | C | I |
| 事实数据收集（步骤1） | **R/A** | C | C | C | C | I |
| 过程分析（步骤2） | **R/A** | C | C | C | C | I |
| 洞察提炼与模式萃取（步骤3） | R | C | C | **A** | I | C |
| 复盘报告撰写（步骤4） | R | C | C | **A** | I | I |
| 报告归档与通知（步骤5） | **R/A** | I | I | C | I | I |
| 复盘质量验收 | C | C | I | **R/A** | I | I |
| 重大复盘（incident/project级）最终审批 | R | C | I | C | I | **A** |

### 审批权限边界

- **常规复盘（task/iteration级）**：reviewer审批报告质量，orchestrator负责流程协调
- **重大复盘（project/incident级）**：co-founder最终审批，orchestrator统筹执行
- **复盘报告中的模式入库建议**：reviewer负责质量审核，模式成熟度评估归自我萃取模块
- **改进行动项**：由orchestrator分配至对应角色执行，不归属复盘指令本身
- **洞察质量争议**：reviewer作为质量门禁，architect参与技术相关争议仲裁

## 核心原则

### 验证优先原则

复盘过程必须遵循"验证优先"原则：任何建议或结论在执行前必须经过事实验证与价值评估，禁止凭主观判断直接执行。验证流程包括：

- **事实验证**：搜索引用、评估当前状态、确认影响范围
- **价值评估**：判断是否适用、是否有更好方案、分析成本收益
- **决策**：基于验证结果决定执行/暂缓/不执行

验证优先原则确保复盘产出基于可追溯的事实依据，避免主观臆断导致的无效行动。

## 执行步骤

### 步骤 1：收集事实数据

- 收集项目/任务的执行记录与变更历史
- 提取关键决策节点与时间线
- 汇总问题与异常事件列表
- 整理产出物与交付结果

### 步骤 2：分析过程

- 按「事实→分析→洞察→建议」结构梳理
- 识别成功因素与失败原因
- 分析流程瓶颈与改进机会
- 评估资源配置合理性

### 步骤 3：提炼洞察

- 归纳可复用模式与最佳实践
- 识别系统性问题与根因
- 总结经验教训与知识沉淀
- 提出具体改进建议

### 步骤 4：生成报告

- 撰写结构化复盘报告
- 包含执行摘要与关键发现
- 列出改进行动项与责任人
- 标注优先级与时间计划
- **数据验证三查法（强制，生成README/统计摘要前必须执行）**：
  1. **查关键数据**：报告中所有行数、字数、文件数、提交数等数字必须用 `wc`/`(Get-Content file).Count`/`grep` 实际统计，禁止凭记忆或估算；统计时记录验证命令，可在报告中标注。
  2. **查file:///链接**：使用 `.agents/scripts/docs-metadata/check-links.py --path <report-dir>` 验证所有 `file:///` 链接指向真实存在的文件，发现断链立即修复。
  3. **查章节结构**：用 Grep 搜索 `^#` 标题层级，确认预期章节完整存在（如"## 关键决策"/"## 问题根因"/"## 改进建议"），防止章节遗漏或编号错误。

### 步骤 5：归档与通知

- 将报告归档至 `docs/retrospective/reports/`
- 更新知识资产索引
- 通知相关角色与利益相关方
- 同步至自我萃取模块
- **交叉引用检查**（涉及模式升级/合并/新建/重命名时必做）：用中英文双关键词 Grep 搜索所有引用，识别"需更新/已正确/不同概念"三类文件，采用"添加更新说明"方式同步更新，避免"模式已升级但引用仍指向旧位置"的断链

## 输出规范

| 产出物 | 格式 | 存储位置 |
|--------|------|---------|
| 里程碑复盘报告 | Markdown | `docs/retrospective/reports/milestone/<topic>-retrospective-<YYYYMMDD>.md` |
| 知识沉淀复盘报告 | Markdown | `docs/retrospective/reports/knowledge/` |
| 项目治理复盘报告 | Markdown | `docs/retrospective/reports/governance/project-governance/` |
| 可复用模式 | TOML frontmatter + Markdown | `docs/retrospective/patterns/` |
| 改进行动项 | Markdown | `docs/retrospective/actions/` |
| 执行摘要 | Markdown | 报告开头 |

### 重要目录边界约束

- **`.trae/specs/<theme-subdir>/` 目录仅保留规划过程文件**：
  - ✅ 必须存在：`spec.md`（PRD需求文档）、`tasks.md`（任务拆解）、`checklist.md`（验收清单）
  - ❌ 禁止存放：`retrospective.md`（复盘报告）、最终产出的知识文档、TOML元数据
  - **理由**：`.trae/specs/`是规划过程的临时工作区，最终知识产出归入`docs/`知识管理体系，便于复用和检索

- **里程碑复盘报告命名规范**：`<kebab-case-topic>-retrospective-<YYYYMMDD>.md`
  - 示例：`harness-engineering-wiki-retrospective-20260803.md`
  - 日期使用复盘完成日期，便于时间排序

## 质量验收

- 报告结构完整，包含「事实→分析→洞察→建议」四部分
- 改进建议具体可执行，包含责任人与时间计划
- 可复用模式已标注成熟度等级（L1-L4）
- 报告已归档至指定目录，链接有效
- 相关角色已收到通知

## 约束条件

- 复盘分析必须基于事实数据，不得主观臆断
- 报告须遵循统一模板，确保可追溯与可比较
- 不负责改进建议的执行（归对应执行模块）
- 不负责可复用模式的最终入库评估（归自我萃取）

## 关联资源

- [自我复盘模块](../modules/self-retrospective.md)
- [复盘报告模板](../../../docs/retrospective/templates/retrospective-report-template.md)
- [模式成熟度标准](../../../docs/retrospective/patterns/index.md)