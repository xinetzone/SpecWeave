---
id: "templates-mermaid-templates-flowchart-top-bottom"
title: "流程图模板（上→下布局）"
source: "AGENTS.md#模板"
x-toml-ref: "../../../../../.meta/toml/.agents/standards/templates/knowledge-wiki/mermaid-templates/flowchart-top-bottom.toml"
---

# 流程图模板（上→下布局）

```mermaid
flowchart TB
    START("开始") --> STEP1["第一步：输入"]
    STEP1 --> STEP2["第二步：处理"]
    STEP2 --> STEP3["第三步：验证"]
    STEP3 --> FINISH("结束")
    style START fill:#d4edda
    style FINISH fill:#f8d7da
```

## 多行文本节点

节点文本保持单行；需要分隔时使用空格：

```mermaid
flowchart TB
    A["第一行文本 第二行文本 第三行文本"] --> B["后续节点"]
```

## 编号格式

步骤编号使用中文冒号或圈号数字，避免「数字+英文句点+空格」：
    - ✅ `"步骤1：输入"`、`"步骤2：处理"`
- ❌ `"1. 输入"`（触发Markdown列表解析）
