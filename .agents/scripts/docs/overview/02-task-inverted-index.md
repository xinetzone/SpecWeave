---
id: "scripts-overview-task-inverted-index"
title: "按任务找脚本（倒排入口）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/overview/02-task-inverted-index.toml"
---
# 按任务找脚本（倒排入口）


| 我想做的事 | 直接去用 |
|---|---|
| 检查 Markdown 链接 / 锚点 | `check-links.py`（链接+URL）、`check-anchors.py`（#fragment）、`fix_md_links.py` / `verify_md_links.py`（补 .md 后缀） |
| 跑全量 CI / 综合仓库检查 | `ci-check.ps1` / `ci-check.sh`；单项走 `repo-check.py` 或 `spec-tool.py` |
| 原子提交（Windows 中文） | `git-commit-utf8.py` |
| 新建文档 / 补 frontmatter | `new-kb-doc.py`、`add-frontmatter*.py`、`fix-x-toml-ref.py` |
| 生成导航 / 看板 / 索引 | `docgen.py`（统一入口）、`generate-readme.py`、`build-ref-index.py` |
| 查知识库 / 建知识图谱 | `search-knowledge.py`、`review-knowledge.py`、`generate-graph.py` |
| 走七概念方法论 | `seven-concepts-trigger.py`、`trigger_matcher.py`、`load-adversarial-addendum.py` |
| 检查 Skill / Spec 质量 | `check-skill-quality.py`、`check-skill-registration.py`、`spec-tool.py` |
| 原子化收尾 | `finalize-atomization.py` |
| WSL / Docker / GPU 环境 | `setup-wsl-docker-gpu.sh`、`Restart-WslDockerGpu.ps1`、`docker-cache.ps1` |
| 构建原生 C++ 扩展 | `build_native_ext.ps1`（通用），`build_*_ffi.ps1` 为各项目薄包装 |
| UTF-8 / 编码问题 | `sitecustomize.py`（Python 启动自动加载）、`setup-utf8-env.ps1`、`check-encoding.ps1` |
| 复盘报告校验 | `check-retro-data.py`、`check-report-categorization.py`、`check-action-items.py` |

**全量 11 域归类**见 [inventory/](../inventory/README.md) 各域清单；**机器盘点视图**见 [GROUPING-INVENTORY.md](../../../GROUPING-INVENTORY.md)（由 `generate-agents-grouping.py` 每次覆写，随脚本增减自动更新；用于交叉核对，不作为移动依据）。
