---
type: Report
id: "export-suggestions"
title: "导出建议"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/governance/project-governance/documentation-governance/retrospective-readme-sync-and-brand-naming-20260624/export-suggestions.toml"
---

# 导出建议

## 一、改进方向

### 建议 1：建立 README ↔ AGENTS 自动一致性检查

| 维度 | 详情 |
|------|------|
| 问题 | README.md 和 AGENTS.md 中角色数量、协议数量等数字存在不同步风险 |
| 方案 | 新增验证脚本 `check-readme-agents-consistency.py`，自动提取两文件中角色列表、协议列表、数量声明等关键数据并对比 |
| 预期收益 | 零人工成本发现不一致，避免数据漂移 |
| 实施难度 | 低（参考现有 `check-spec-consistency.py` 模式） |
| 优先级 | P1 |

### 建议 2：将品牌命名选型框架固化为模板

| 维度 | 详情 |
|------|------|
| 问题 | 品牌命名选型目前是临时性分析，缺乏可复用的标准化流程 |
| 方案 | 创建 `.agents/templates/brand-naming-selection.md`，固化四维评估矩阵和选型流程 |
| 预期收益 | 未来类似任务可直接套用模板，提高选型效率和质量 |
| 实施难度 | 低 |
| 优先级 | P2 |

### 建议 3：技术路线演进图中的数字同步

| 维度 | 详情 |
|------|------|
| 问题 | README.md 第 93 行的 Mermaid 技术路线图中仍有 `5 角色 + 4 协议 + 3 工作流` 的过时标注 |
| 方案 | 更新该 Mermaid 节点文本为 `7 角色 + 5 协议 + 3 工作流` |
| 备注 | Mermaid 代码块中的文本容易在全文替换时被遗漏，需单独检查 |
| 优先级 | P0（立即修复） |

## 二、行动计划

### 短期（本周内）

| 行动项 | 具体步骤 | 优先级 |
|--------|---------|--------|
| 修复 Mermaid 中的过时数字 | 更新 README.md L93 处 Mermaid 节点文本 | P0 |
| 提交本轮变更 | `git add README.md` + spec 文件 + 复盘报告，生成规范的 commit message | P0 |

### 中期（本月内）

| 行动项 | 具体步骤 | 优先级 |
|--------|---------|--------|
| 创建一致性检查脚本 | 实现 `check-readme-agents-consistency.py` | P1 |
| 固化品牌命名模板 | 创建 `.agents/templates/brand-naming-selection.md` | P2 |
| 将方法论入库 | 将 M1-M3 三个方法论纳入 `docs/retrospective/patterns/` 模式库 | P2 |

### 长期

| 行动项 | 具体步骤 | 优先级 |
|--------|---------|--------|
| SpecWeave 品牌全面推广 | 在项目文档体系中统一使用 SpecWeave 品牌名 | P3 |
| 品牌命名选型框架推广 | 将四维评估法分享至 AGENTS.md 社区 | P3 |

## 三、风险预警

| 风险 | 可能性 | 影响 | 预防措施 |
|------|--------|------|---------|
| Mermaid 代码块中的过时数据再次被忽略 | 高 | 中 | 建立包含 Mermaid 文本的检查范围 |
| 后续角色/协议新增后 README.md 再次滞后 | 中 | 中 | 实现自动化一致性检查脚本 |
| SpecWeave 品牌词与其他项目重名 | 低 | 高 | 持续监控，必要时注册域名/商标/Twitter 账号 |
