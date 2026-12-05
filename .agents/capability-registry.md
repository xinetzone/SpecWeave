---
id: "capability-registry"
title: "SpecWeave 能力注册中心"
version: "1.9"
last_updated: "2026-10-13"
generator: "manual"
schema: "specweave-capability-registry-v1"
note: "初始版本手动维护，后续由 generate-capability-registry.py 自动生成"
layer: "L1"
x-toml-ref: "../.meta/toml/.agents/capability-registry.toml"
---
# SpecWeave 能力注册中心

> ⚠️ **本文件是L1索引层**，遵循[渐进式披露三层架构](contract/capabilities/ARCHITECTURE.md)：
> - L0：[ONBOARDING.md](ONBOARDING.md)（入口速查，<100行，<30秒读完）
> - L1：本文件（全量能力索引，1-3分钟读完）
> - L2：[commands/](standards/commands/README.md)、[protocols/](standards/protocols/README.md)、[rules/](standards/rules/README.md) 等目录下的完整规范文档（按需阅读）
>
> **如何使用**：
> - Agent 在新会话中通过本文件快速了解全部能力
> - 按功能分类组织，先定位类别，再找具体工具
> - 每个条目包含：名称、用途、触发关键词、安全等级、路径
> - 不确定用什么？先看底部"快速查找指南"

---


## 文档导航

| 章节 | 说明 |
|------|------|
| [脚本索引](contract/capability-registry/01-scripts.md) | 检查验证、生成构建、统计分析、自动化、CI等脚本清单 |
| [Skill索引](contract/capability-registry/02-skills.md) | 完整Skill、应用内置完整Skill、命令集门面、脚本命令门面四类Skill清单 |
| [命令集、工作流、协议、规则索引](contract/capability-registry/03-commands-workflows-protocols-rules.md) | 9个命令集、3个工作流、7个协议、9条规则索引 |
| [知识参考、快速查找指南与更新说明](contract/capability-registry/04-knowledge-guide-changelog.md) | 知识库引用、场景快速查找决策树、版本更新历史 |

---

## 相关模式

