---
id: "scripts-inventory-retro-methodology"
title: "复盘与方法论（31）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/inventory/08-retro-methodology.toml"
---
# 复盘与方法论（31）


| 脚本 | 职责 | 族 |
|---|---|---|
| `check-action-closure.py` | P-2 洞察到行动的闭环检查器。 | 行动闭环 |
| `check-action-first.py` | Action-First 输出范式合规性自检工具 | 行动闭环 |
| `check-action-items.py` | 扫描复盘报告中的行动计划表格，提取状态为"待规划"的条目，输出待办清单。 | 行动闭环 |
| `check-atomization-coverage.py` | 原子化前置检查：搜索已有模式库，判断新洞察是否被已有模式覆盖。 | 原子化 |
| `check-atomization-duplication.py` | 原子化后内容一致性检查：检测源文件中是否残留已提取至模式文件的深度分析内容。 | 原子化 |
| `check-busfactor.py` | 人维关系冗余（bus factor）扫描 | 治理合规 |
| `check-cmd-log-compliance.py` | CMD-LOG v1.3.0 合规性检查器：自动验证命令集执行日志是否符合强制日志纪律。 | CMD-LOG |
| `check-duplication.py` | 自动化重复代码检测工具。 | 方法论编排·枢纽 |
| `check-margin.py` | 四维留余框架交互式检查工具。 | 治理合规 |
| `check-pattern-quality.py` | 方法论模式文档质量检查 | 治理合规 |
| `check-raci-compliance.py` | RACI合规性检查器：验证Markdown文档中的RACI矩阵是否符合治理规范。 | 治理合规 |
| `check-report-categorization.py` | 复盘报告归类验证：检查 reports/ 根目录下是否存在未归类的报告。 | 治理合规 |
| `check-retro-data.py` | 复盘报告量化数据验证器。 | 复盘数据 |
| `check-retrospective-index.py` | 复盘体系索引一致性检查（薄包装） | 复盘数据 |
| `check-role-permissions.py` | 角色权限检查（→ repo-check.py roles） | 治理合规 |
| `check-skill-quality.py` | Skill 五要素质量检查 | 方法论编排·枢纽 |
| `check-skill-registration.py` | Skill 四处登记面只读判定器（dry-run）。 | 方法论编排 |
| `check-stage-guardrail-runtime.py` | 阶段守卫运行时强制执行工具。 | 阶段守卫 |
| `check-stage-guardrails.py` | 阶段守卫日志离线分析 | 阶段守卫 |
| `check-version-ripple.py` | 版本涟漪效应检测器 (Version Ripple Detector) | 治理合规 |
| `finalize-atomization.py` | 原子化操作收尾脚本：自动完成断链修复、导航更新、看板刷新等后处理工作。 | 原子化·枢纽 |
| `fix-cmd-log-compliance.py` | CMD-LOG v1.3.0 合规性自动修复脚本：批量修复 check-cmd-log-compli… | CMD-LOG |
| `generate-sg-dashboard.py` | generate-sg-dashboard.py — 阶段守卫日志聚合可视化仪表盘生成工具（入口垫片… | 阶段守卫 |
| `load-adversarial-addendum.py` | 对抗审查补充内容自动加载器 - CLI入口 | 方法论编排 |
| `pattern-maturity-stats.py` | 模式库成熟度分布统计脚本（薄包装层）。 | 模式成熟度 |
| `pattern-maturity.py` | 模式成熟度统一工具。 | 模式成熟度·枢纽 |
| `scan-adversarial-wiki.py` | 扫描wiki知识库中旧版"四大攻击者"定义的使用，分类标记并生成报告。 | 方法论编排 |
| `scan-maturity-upgrades.py` | 模式成熟度偏差扫描脚本（薄包装层）。 | 模式成熟度 |
| `seven-concepts-trigger.py` | 七概念方法论触发匹配工具 | 方法论编排 |
| `test-seven-concepts-trigger.py` | 七概念触发工具批量测试 | 方法论编排 |
| `trigger_matcher.py` | 触发词三级信号匹配器（Keyless 渐进式披露模式） | 方法论编排 |
