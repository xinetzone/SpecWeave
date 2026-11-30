# 生成物与脚本（_meta）

本目录**不是知识内容**，而是知识库的可再生产物与工具链。放在 `_meta/` 下是为了让它们与知识条目在目录层级上彻底分离——此前 `categories/`、`tags/`、`scripts/` 与内容目录同级并列，运行脚本会覆写，人工放进去的内容会被无声冲掉。

| 路径 | 性质 | 是否可手改 |
|------|------|-----------|
| `categories/` | 分类索引分片（由 `frontmatter.category` 聚合） | ❌ 脚本覆写 |
| `tags/` | 标签索引分片（按首字符分桶） | ❌ 脚本覆写 |
| `category-index.md` | 分类总索引 Hub | ❌ 脚本覆写 |
| `template.md` | 知识条目模板 | ✅ 手改 |
| `scripts/` | 索引生成脚本与工具 | ✅ 手改 |

## 重新生成索引

```bash
cd docs/knowledge/
python _meta/scripts/generate_index.py
```

## 与分类体系的关系

分类索引读的是每个条目 frontmatter 里的 `category` 字段，**不读目录路径**。因此调整目录分组不会自动改变分类统计——两者需要显式对齐。

```{toctree}
:maxdepth: 1
:hidden:

categories/index
tags/index
scripts/index
```
