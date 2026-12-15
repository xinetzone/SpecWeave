---
type: Reference
id: "gemini-official-skills-wiki-concepts-readme"
title: "concepts 目录：8 篇原子教程"
category: "ai"
date: "2026-12-15"
summary: "教程正文的顺序、每篇回答的问题与前置依赖；按顺序读是学习路径，按需跳读是查阅路径。"
---

# concepts · 教程正文

> 返回[包首页](../index.md)

## 顺序与依赖

```text
00 总览（先读：术语 + 四个 Skill 一张表 + 三条结论）
 ├─ 01 安装与宿主矩阵 ──→ 02 前端设计
 │                          ├─→ 04 modern-web-guidance（写前端时的写法层）
 │                          └─→ 05 gemini-api-dev（接 API 时的写法层）
 ├─ 03 deep-research
 ├─ 06 模式：克制式 Skill 写法（四篇解剖后的抽象，可独立阅读）
 └─ 07 边界与核验（引用前必读：四层口径 + 版本漂移）
```

| 文件 | 回答的问题 | 前置 |
|---|---|---|
| [00 总览](00-overview.md) | 四个 Skill 是什么、文章哪些说对了、从哪读起 | 无 |
| [01 安装与宿主矩阵](01-install-and-host-matrix.md) | 我的宿主用哪条命令、装哪些、怎么验证 | 00 |
| [02 前端设计](02-frontend-design.md) | gemini-frontend-design 的五节规范与反模板禁令 | 00、01 |
| [03 deep-research](03-deep-research.md) | 21 行 5 条规则怎么读，何时不该用 | 00 |
| [04 modern-web-guidance](04-modern-web-guidance.md) | 检索式写法、205 tokens 指的是什么、评测与遥测 | 00、01 |
| [05 gemini-api-dev](05-gemini-api-dev.md) | 禁用清单、v1beta 坑、存储与合规取舍 | 00、01 |
| [06 模式：克制式 Skill 写法](06-skill-authoring-restraint.md) | 拿走一个可复用的六步写法与七条反模式 | 02–05（可独立） |
| [07 边界与核验](07-boundaries-and-verification.md) | 哪些说法只能当体验、哪些数字会过期 | 00 |

**读法建议**：只想知道怎么装 → 01；想做前端 → 02+04；想做调研 → 03；接 API → 05；自己写 Skill → 06 再回看 02–05 的示例。
