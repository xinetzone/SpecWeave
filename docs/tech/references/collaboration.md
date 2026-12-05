---
type: Facts
id: "collaboration"
title: "协作体系"
x-toml-ref: "../../../.meta/toml/docs/tech/references/collaboration.toml"
---

# 协作体系

> **文档边界**：本文件是面向人类读者的协作体系概览，权威协议与工作流位于 [`.agents/protocols/`](../../../.agents/standards/protocols/README.md) 和 [`.agents/workflows/`](../../../.agents/standards/workflows/README.md) 目录（AI智能体执行时读取的机器可读版本）。
>
> **来源**：从 `README.md` "协作协议"与"标准工作流"章节拆分

## 协作协议

多智能体协作通过以下 5 项协议保障：

| 协议 | 入口 | 用途 |
|---|---|---|
| 任务交接 | [.agents/protocols/handoff.md](../../../.agents/standards/protocols/handoff.md) | 智能体间任务转移的标准化格式 |
| 消息传递 | [.agents/protocols/messaging.md](../../../.agents/standards/protocols/messaging.md) | 智能体间通信的消息结构 |
| 冲突解决 | [.agents/protocols/conflict-resolution.md](../../../.agents/standards/protocols/conflict-resolution.md) | 分歧仲裁与升级机制 |
| 临时依赖管理 | [.agents/protocols/dependency-management.md](../../../.agents/standards/protocols/dependency-management.md) | 依赖存放、使用与清理 |
| 应用开发生命周期 | [.agents/protocols/app-development-workflow.md](../../../.agents/standards/protocols/app-development-workflow.md) | 新应用从 `.temp/` 暂存到 `apps/` 稳定迁移的完整流程 |
| 三层路由协议 | [.agents/protocols/three-layer-routing.md](../../../.agents/standards/protocols/three-layer-routing.md) | SpecWeave→vendor→flexloop跨子模块路由、嵌套优先原则与异常分支处理 |
| 前置文档强制读取 | [.agents/protocols/pre-document-reading.md](../../../.agents/standards/protocols/pre-document-reading.md) | 任务开始前必读文档清单、读取确认机制（PDR-LOG规范） |

### 应用开发生命周期

该协议规范了新应用的三阶段生命周期：

1. **暂存开发（`.temp/<app-name>/`）**：快速迭代阶段，允许频繁修改，不要求代码审查；应用名称使用 kebab-case，按模板搭建 `src/`、`tests/`、`README.md` 等目录结构。
2. **稳定迁移（→ `apps/`）**：分两种模式——**全量迁移**（完整应用，需通过测试、代码审查、无阻塞缺陷、文档完善四项门禁）与**选择性归档**（参赛交付物/阶段性快照，仅归档指定文件，豁免质量门禁）。迁移后运行 `generate-apps-index.py` 更新索引。
3. **清理**：全量迁移删除整个暂存目录并通知相关方；选择性归档仅删除已归档源文件，保留 `.temp/` 中间产物。

核心约束：禁止直接在 `apps/` 下启动新开发，禁止逆向迁移，迁移后须执行功能验证。

### 协作流程

```mermaid
flowchart TD
    A["接收任务"] --> B["读取 AGENTS.md"]
    B --> C["路由到对应规范"]
    C --> D["加载角色定义"]
    D --> E["加载系统提示词"]
    E --> F["执行任务"]
    F --> G{"需要交接?"}
    G -->|"是"| H["按交接协议转移"]
    G -->|"否"| I["按消息协议通信"]
    H --> J["下一智能体接收"]
    I --> J
```

## 标准工作流

本项目定义了 3 个标准工作流，均包含 Mermaid 流程图与详细步骤：

| 工作流 | 入口 | 适用场景 |
|---|---|---|
| 特性开发 | [.agents/workflows/feature-development.md](../../../.agents/standards/workflows/feature-development.md) | 新功能从需求到交付 |
| 代码审查 | [.agents/workflows/code-review.md](../../../.agents/standards/workflows/code-review.md) | 代码合并前的质量把关 |
| 测试 | [.agents/workflows/testing.md](../../../.agents/standards/workflows/testing.md) | 测试编写、执行与验收 |

> **关联模块**：
> - `../README.md`
> - `agent-roles.md`
> - `../.agents/protocols/README.md`
> - `../.agents/workflows/README.md`