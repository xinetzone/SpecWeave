---
id: "meta-directory"
title: ".meta 目录说明"
---
# .meta 目录说明

本目录存储项目的元数据文件和迁移产物。

## 目录结构

- `toml/` — 外部TOML元数据存储目录（纳入Git版本控制）
  - 镜像项目源文件目录结构
  - 每个文件对应源.md文件的完整元数据
  - 通过YAML frontmatter中的`x-toml-ref`字段引用
- `backup/` — 迁移前原始文件备份（不纳入Git版本控制，仅用于回滚）

## x-toml-ref 使用规范

带 YAML frontmatter 的 Markdown 文件，其 frontmatter 通过`x-toml-ref`字段引用对应的外部TOML文件（适用范围见下节）：

```yaml
---
id: "document-id"
x-toml-ref: "../.meta/toml/path/to/file.toml"
---
```

路径规则：
- 相对于当前.md文件所在目录
- 从.md所在目录到.meta/toml/的相对路径
- YAML字段优先于TOML同名字段

## 适用范围：按文件自愿加入

`x-toml-ref` 义务以**单个文件是否带 frontmatter** 为界，不以所在根目录为界：

- Markdown 文件**可以不带** YAML frontmatter；不带即不纳入元数据分层，没有镜像义务。
- **一旦带 frontmatter**，就必须同时具备 `id` 与 `x-toml-ref`，并在 `.meta/toml/` 下有对应的 TOML 镜像，与文件位于哪个根目录无关。
- 镜像路径是机械的：`.meta/toml/` + 该 Markdown 的仓库相对路径（`.md` 换成 `.toml`）。镜像根目录因此**不是白名单**，新增根级目录不必预先登记；`.agents/`、`.trae/`、`apps/`、`docs/`、`projects/` 只是当前镜像文件最多的五个。
- 以上是 `check-frontmatter.py` 的判定口径。截至 2026-12-04，该校验未接入 pre-commit 钩子与 CI，需显式运行：`python .agents/scripts/docs-metadata/check-frontmatter.py --dir <目录>`；全仓存量尚未清零，某目录通过只是局部结论。

## 迁移记录

2026-07-01：完成833个文件从TOML frontmatter(+++)到YAML frontmatter(---)+x-toml-ref的迁移。
