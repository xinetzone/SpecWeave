---
id: "scripts-docs-inventory"
title: "一级脚本全量清单（按职责域）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/inventory/README.toml"
---
# 一级脚本全量清单（按职责域）

11 个域互斥且穷尽，覆盖全部 186 个一级脚本（`.py`/`.ps1`/`.sh`/`.bat`/`.cmd`）。域是**职责**划分，不是文件扩展名或动词前缀。

| 文档 | 职责域 | 脚本数 |
|---|---|---|
| [01-native-build.md](01-native-build.md) | 原生扩展构建 | 11 |
| [02-wsl-container.md](02-wsl-container.md) | WSL与容器运维 | 13 |
| [03-encoding-python.md](03-encoding-python.md) | 编码与Python环境 | 21（物理落点 19 + 留根 2） |
| [04-git-repo.md](04-git-repo.md) | Git与仓库运维 | 22 |
| [05-spec-planning.md](05-spec-planning.md) | Spec与规划 | 19 |
| [06-docs-metadata.md](06-docs-metadata.md) | 文档与元数据治理 | 44 |
| [07-knowledge-search.md](07-knowledge-search.md) | 知识库与检索 | 17 |
| [08-retro-methodology.md](08-retro-methodology.md) | 复盘与方法论 | 31 |
| [09-misc-domains.md](09-misc-domains.md) | 论坛与外部集成 / Mermaid专项 / 测试与验证 | 4 / 3 / 1 |

**留根/非脚本条目**（4 个，不属任何域）：`sitecustomize.py`、`constants.py`（概念归属 `encoding-python`，物理留根）、`docker-cache`（无扩展名可执行文件，分类盲区）、`requirements-dev.txt`。详见 [根层全景](../overview/01-root-landscape-and-split-decision.md)。
