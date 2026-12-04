---
id: "agents-scripts-archive-readme"
title: ".agents/scripts/archive —— 已退役脚本归档区"
source: "根目录治理复盘 2026-12-04（count_wikis.py 自仓库根目录迁入）"
---
# `.agents/scripts/archive/` —— 已退役脚本归档区

本目录存放**已退役但仍需可追溯**的一次性脚本：它们不再被任何 CI、钩子、Skill 或工作流调用，仅为历史结论留证。

## 什么该进来

- 文档字符串自述"一次性/已退役"的脚本（例：`count_wikis.py` 服务 2026-08 的 `docs/knowledge` 迁移）
- 逻辑已被 `repo-check` 子命令或共享库取代、但仍有历史结论引用的旧入口
- 保留条件：脚本自身带**显式退役守卫**（目标不存在时打印诊断并以退出码 2 结束），不做裸崩溃

## 什么不该进来

| 形态 | 正确落点 |
|---|---|
| 仍在被调用的向后兼容入口（如根 `check_mermaid.py` 委托包装） | 留在原位，逻辑收敛到 `.agents/scripts/` |
| 只是一次性临时调试脚本、无历史结论 | 直接删除，不进归档 |
| 一次性实验代码 | `.chaos/`（不入库） |

## 已有归档

| 脚本 | 退役原因 | 继任者 |
|---|---|---|
| [count_wikis.py](count_wikis.py) | 统计目标 `docs/knowledge/learning` 的 0x 分类与 `-wiki` 结构已整体重组 | 知识包清单由 `projects/awesome-okf-xs/doc/_ext/okf_inventory_builder.py` 权威维护 |

## 归档时必做

1. 修自定位：脚本若用 `Path(__file__).resolve().parent` 求仓库根，迁入本目录后须回溯对应层数（本目录为 `parents[3]`）。
2. 修引用：`git grep -F` 该文件名，把 frontmatter `paths` 与正文链接改为新路径。
3. 在 `.agents/skills/stale-path-remediation/SKILL.md` 的案例中保持链接可达（该 Skill 以 `count_wikis.py` 为退役守卫范例）。
