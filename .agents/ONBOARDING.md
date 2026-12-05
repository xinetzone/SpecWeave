---
version: "2.6"
last_updated: "2026-10-13"
schema: "l0-onboarding-v1"
layer: "L0"
max_lines: 100
title: "SpecWeave Agent Onboarding"
x-toml-ref: "../.meta/toml/.agents/ONBOARDING.toml"
---
# SpecWeave Agent Onboarding

> ⚠️ **L0入口层**（<100行）：L0=本文件，L1=[capability-registry.md](capability-registry.md)，L2=完整规范（按需进入）

---

## 环境准备
```
Windows 必需：
  1. pwsh7.4+（PowerShell 7）
     安装：winget install Microsoft.PowerShell
     验证：pwsh --version  （应显示 7.4.x 或更高）
     VS Code：Ctrl+Shift+P → "Terminal: Select Default Profile" → PowerShell

  2. Python 3.10+（治理脚本要求）
     安装：winget install Python.Python.3.12
     验证：python --version  （应显示 3.10.x 或更高）
     注意：业务代码(projects/xuanspace)要求 Python 3.14+
```

---

## 快速开始（3 步）
```
1. 读本文件 ✅  2. 读capability-registry.md  3. 按路由表定位能力，按需加载L2文档
```

---

## 核心实践（4200+次提交验证·17条）

| # | 实践 | 一句话说明 |
|---|------|-----------|
| 1 | 启动协议先行 | 先读AGENTS.md+本文件+L1注册表，再动手 |
| 2 | Spec-driven开发 | 先写spec/tasks/checklist再实施，减少返工 |
| 3 | 入口+容器二元架构 | 入口<100行，细节放.agents/容器按需加载 |
| 4 | 零依赖原则 | 脚本只用Python标准库，跨环境即用 |
| 5 | 原子化单一职责 | 每个文件聚焦一个主题，支持并行编辑 |
| 6 | 三层治理闭环 | 原子化→自动化→验证，10+脚本防护 |
| 7 | 高频批次复盘 | 每个里程碑后复盘，知识转化率3×+ |
| 8 | 事实表述一致性 | 修一处→搜同类→统一修正→验证闭环 |
| 9 | 双区开发模型 | .temp/探索→门禁→apps/沉淀；寿命不确定的长期实验走 .chaos/，不进治理流程 |
| 10 | MECE分类+决策树 | 8主题分类，新内容自动归位 |
| 11 | Skills渐进披露 | L0<100/L1<500/L2按需，降认知负担 |
| 12 | 跨Wiki引用精确化 | 先读目录确认章节号再写引用，减少断链 |
| 13 | 单元测试保障质量 | 关键脚本/工具配单元测试，防回归 |
| 14 | 三区域边界模型 | projects/xuanspace/libs/tao子模块治理，核心区轻量化 |
| 15 | 问题驱动治理演化 | 治理规则来自真实问题抽象，而非预设 |
| 16 | pwsh7统一标准 | Windows脚本必须用pwsh7.4+，禁止PowerShell 5 |
| 17 | Python 3.10+统一标准 | .agents/scripts下脚本必须要求Python 3.10+，禁止低版本运行 |

> 💡 详细说明见 [development-standards.md](../docs/tech/references/development-standards.md)，新增：[三阶段原则](standards/rules/three-stage-universal-principle.md)、[元文档优先](standards/rules/meta-document-priority-principle.md)、[修复即闭环](standards/rules/fix-prevent-close-loop.md)

---

## 能力速查（核心高频Skill）

| 任务 | Skill | 任务 | Skill |
|------|-------|------|-------|
| 复盘 | retrospective-cmd | 原子化提交 | atomic-commit-cmd |
| 洞察萃取 | insight-cmd | Mermaid画图 | mermaid-cmd |
| 导出报告 | export-report-cmd | CI全量检查 | ci-check-cmd |
| 原子化文档 | atomization-cmd | 链接检查/修复 | link-check-cmd |
| 原子化收尾 | atomization-finalize-cmd | 导航/看板更新 | docgen-cmd |
| 主权区治理落盘 | sovereign-rollout-cmd | | |
| 扫描版书转教程 | scanned-book-to-okf-wiki | | |
| 榜样人物解读 | role-model-methodology | 人物关联洞察 | role-model-methodology |

> 完整能力索引见 [capability-registry.md](capability-registry.md)（含脚本/协议/工作流/规则/知识库入口）

---

## 任务路由
```
收到任务 → 匹配对应Skill → 执行
└─ 不确定 → 查capability-registry.md
```

---

## 新会话启动确认
```
📋 上下文已建立：已读 AGENTS.md、ONBOARDING.md（L0）、capability-registry.md（L1）
任务类型：<类型>  将使用：<对应能力>
```

---

<!-- TODO: 2026-10-13 全面复盘登记的待办（sc-20261013-specweave-review）
  - [ ] 入口徽章计数接入 docgen stats 自动生成，CI 校验 README 与 docs/index 数字一致
  - [ ] .agents/skills 自研门面区与技能库素材区做二级分区或加清晰边界
  - [ ] projects 区域补「普通目录 vs 子模块」对称校验
  - [ ] capability-registry/02-skills 补登记 openkylin-wsl-devkit 等最近迁入技能
-->
