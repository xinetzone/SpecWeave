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
| [convert_toml_to_yaml.py](convert_toml_to_yaml.py) | TOML(+++) → YAML(---) frontmatter 转换，仓库已无待转换目标 | 无（一次性转换） |
| [migrate-to-pwsh7.py](migrate-to-pwsh7.py) | pwsh7 版本声明与校验块批量注入，脚本已全量合规 | 运行时强制由 `../lib/pwsh7-version-check.ps1` 与 `../check-pwsh7-compliance.py` 承担 |
| [migrate-to-python310.py](migrate-to-python310.py) | Python 3.10+ 版本校验块批量注入，脚本已全量合规 | `../lib/python310_version_check.enforce_python310` |
| [path-migration-ci.ps1](path-migration-ci.ps1) | 路径迁移 CI 封装（Windows）；全仓无调用者，与 Bash 版同为归档 | 无（模板仍在 `../templates/path-migration-template.py`） |
| [path-migration-ci.sh](path-migration-ci.sh) | 路径迁移 CI 封装（Bash）；全仓无调用者，与 Windows 版同为归档 | 无（同上） |
| [batch-rename-idl.py](batch-rename-idl.py) | **从未包含实现**：历史为空文件复制链（`docs/knowledge/best-practices/.gitkeep` → … → 本路径，全程 `C100` 且 0 字节），`55d4f0d10` 批量注入版本校验头时被误当作脚本；全仓无 IDL 批量重命名逻辑 | 无（守卫无条件 `exit 2`） |

> **2026-12-05 归档批次**（session `sc-20261205-scripts-restructure`）：以上 6 个均已修正自定位（`archive/` → `scripts/`、`parents[3]`、`..\lib\`）。守卫分两类：
>
> - `convert_toml_to_yaml.py`、`migrate-to-pwsh7.py`、`migrate-to-python310.py`：目标不存在 → 打印 `[RETIRED]` 诊断并 `exit 2`。
> - `batch-rename-idl.py`：无条件打印 `[RETIRED]` 并 `exit 2`（本无实现）。
> - `path-migration-ci.ps1` / `path-migration-ci.sh`：CI 封装，保留原有「参数缺失 / 模板缺失 / 项目根无效 → 打印诊断并 `exit 2`」校验，**未加 `[RETIRED]` 前缀**（带参调用仍可运行，仅全仓无调用者）。
>
> **回退记录**：同批次曾归档 `classify-specs.py` 与 `migrate-checklist-to-review.py`，实测发现二者迁移目标**尚未清零**（`.trae/specs` 仍有根级平铺 spec 与 `checklist.md`，守卫按契约不拦截），**已退回 `../` 原位**——归档一个仍能干活的一次性迁移脚本等于把活工具藏进停尸房。待目标清零后再归档。

## 归档时必做

1. 修自定位：脚本若用 `Path(__file__).resolve().parent` 求仓库根，迁入本目录后须回溯对应层数（本目录为 `parents[3]`）。
2. 修引用：`git grep -F` 该文件名，把 frontmatter `paths` 与正文链接改为新路径。
3. 在 `.agents/skills/stale-path-remediation/SKILL.md` 的案例中保持链接可达（该 Skill 以 `count_wikis.py` 为退役守卫范例）。
