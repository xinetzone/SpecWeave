---
title: "Spec：微软 Freehand Agent Harness 源码拆解 → OKF 知识包"
status: "draft"
---

# Spec：微软 Freehand Agent Harness 源码拆解 → OKF 知识包

## 目标

按 L3 版 `blog-article-to-okf-bundle` 模式，将微信博文《拆了微软 Freehand 的源码：只给模型一个 bash，它靠什么兜底》转化为 OKF v0.2 知识包。内容性质为**技术综述／源码拆解笔记**，使用无 `examples/` 骨架。

## 内容敏感度预检（启动协议步骤 2.3）

- URL：`https://mp.weixin.qq.com/s/FZgH5kh6kFSTKNRW6ICLDw?from=industrynews&color_scheme=light#rd`
- 判定信号：`from=industrynews`、`color_scheme=light` 为展示参数，**非**访问控制参数；无 `share?code=` / `token=` / 邀请码；页面无需登录即可读取全文
- 结论：**公开内容** → 标准工作流，spec 落 `.trae/specs/`，产出物落 `projects/awesome-okf-xs/doc/bundles/`

## 归属判定（步骤 3 决策树）

| 候选位置 | 判定 | 理由 |
|---------|------|------|
| `jishu/ai/frameworks/`（选定） | ✅ | ① 主线实体是 Freehand 这个 agent harness 框架本身（开源库，MIT，PyPI 包），属"Agent 与 LLM 应用框架"；② 分组内已有博文转化先例（`firecrawl`、`llama-cpp-local-inference` 均为微信博文经七阶段转化）与同类框架束（`microsoft-agent-framework`）可交叉引用；③ 论文与源码均为可核验一手源 |
| `jishu/ai/practice/` | ❌ | practice 定位为工程方法论与行业洞察；`coding-harness-general-purpose-agents` 是 Thoughtworks Radar 综述，本篇是具体框架源码拆解，主体性质不同（作主题关联互链而非落位） |
| `jishu/ai/ecosystems/` | ❌ | ecosystems 以厂商/社区组织为轴（anthropic、deepseek、tencent 等），Freehand 是微软研究院单项目，无对应厂商生态分组；新建分组违反"单篇博文禁止新建分组" |
| `jishu/ai/models/` | ❌ | models 是模型能力与多模态，本篇主角是 harness 而非模型 |

- 域：`jishu/ai/`
- 分组：`frameworks/`
- bundle：`freehand-agent-harness/`

## 骨架判定（步骤 2，操作可复现性两问）

1. 博文中是否有读者可照做的安装/配置/代码/调用/实测流程？→ **否**。文章是源码阅读笔记，给出的是源码片段与机制解读，没有端到端可照做的操作步骤（安装命令、配置项清单、调用序列均未成体系给出）。
2. 这些流程是否经作者实测、具备可复现性？→ 不适用（第一问为否）。

**判定：不设 `examples/`**，骨架为 `index + concepts/ + references/ + log`，`index.md` 顶部声明"技术综述／源码拆解，非操作教程"。

## 知识结构三层拆分（步骤 5）

| 文章内容层 | 映射篇目 |
|-----------|---------|
| 事件与成绩事实层（What/When/Who） | `projects/awesome-okf-xs/doc/bundles/jishu/ai/frameworks/freehand-agent-harness/concepts/00-freehand-overview.md` |
| 设计主张层（把哪三类决定交还模型 + 主流 harness 审计对照） | `projects/awesome-okf-xs/doc/bundles/jishu/ai/frameworks/freehand-agent-harness/concepts/01-decisions-returned-to-model.md` |
| 机制原理层（主循环、bash 工具、transcript 自编辑与回滚、meter） | `projects/awesome-okf-xs/doc/bundles/jishu/ai/frameworks/freehand-agent-harness/concepts/02-runtime-mechanics.md` |
| 兜底与边界层（无沙箱、快照、hooks、默认关闭项、协议错误恢复） | `projects/awesome-okf-xs/doc/bundles/jishu/ai/frameworks/freehand-agent-harness/concepts/03-safety-and-defaults.md` |
| 格局/选型层（小模型反转、harness 价值随模型能力变化） | `projects/awesome-okf-xs/doc/bundles/jishu/ai/frameworks/freehand-agent-harness/concepts/04-model-capability-dependence.md` |

## 关键约束

- **勘误 1 项（核心数字，源文滞后于论文当前版本）**：F-017 —— 博文与 arXiv **v1**（2026-12-01）称成本低 **49%**；arXiv **v2**（2026-12-09，博文发布前一天）已修订为 **45% lower cost**。正文须呈现双口径并标注时点，不得只写 49%。该项属 P0 成效数字，但**非核心声明失效**（论文主结论"更省"在两版均成立，仅幅度修订）→ bundle 状态仍可 `stable`，但勘误必须完整且 index 顶部提示。
- **源码级核验为本篇特色**：文章主体是源码事实，故对 `bbf24cc` 实际拉取源码逐条核验（行数、提示词词数、函数原文、注释原文、配置默认值），不依赖二手报道。
- 论文为**未经同行评审的预印本**，全部成绩为作者自报 → index 顶部加"作者自报数据"提示块（信源距离预判：第三方综述 + 作者一手读码，成效数字一律 P0）。
- `stale_after: 2027-03-31`（仓库 2026-12 仍在 alpha 快速迭代，0.1.x 预览版；论文 v1→v2 八天内已修订数字，说明口径仍会变）。
- 索引更新：`frameworks/` 103→104（目录 13→14）、`jishu/ai/` 319→320、`jishu/` 564→565、`projects/awesome-okf-xs/doc/bundles/index.md` total_bundles 763→764。

## 产出文件清单（11 个）

```
freehand-agent-harness/
├── index.md                          # 根索引（性质声明 + 作者自报提示 + 已知边界）
├── log.md                            # 生成与审查记录
├── concepts/
│   ├── index.md
│   ├── 00-freehand-overview.md
│   ├── 01-decisions-returned-to-model.md
│   ├── 02-runtime-mechanics.md
│   ├── 03-safety-and-defaults.md
│   └── 04-model-capability-dependence.md
└── references/
    ├── index.md
    ├── article-source.md             # 双份 F 登记之一（F-001~F-098）
    └── verification.md               # P0 核验报告 + 勘误
```
