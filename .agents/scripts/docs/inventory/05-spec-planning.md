---
id: "scripts-inventory-spec-planning"
title: "Spec与规划（19）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/inventory/05-spec-planning.toml"
---
# Spec与规划（19）


| 脚本 | 职责 | 族 |
|---|---|---|
| `add-spec-frontmatter.py` | 批量为 spec.md 补全 frontmatter — 薄包装脚本（向后兼容） | Spec工具集 |
| `check-spec-adoption.py` | Spec 采用度检查 | Spec门禁 |
| `check-spec-consistency.py` | Spec 一致性检查（→ spec-tool.py check） | Spec门禁·枢纽 |
| `check-spec-duplication.py` | Spec 近名目录查重门禁 — 防止新建 spec 与已有目录近名并存。 | Spec门禁 |
| `check-spec-format.py` | Spec 格式检查（→ spec-tool.py format） | Spec门禁 |
| `check-spec-metadata.py` | Spec 元数据扫描 — 薄包装脚本（向后兼容） | Spec门禁 |
| `check-spec-output-archive.py` | Spec目录产出物归档检查：检测spec目录中是否存在未归档的产出物文件。 | Spec门禁 |
| `classify-specs.py` | C-2: 根级 spec 批量归类迁移脚本 | Spec工具集 |
| `generate-agents-grouping.py` | 生成 `.agents` 二级能力分组清单。 | 分组清单生成 |
| `generate-tests.py` | 测试生成（→ spec-tool.py gen-tests） | Spec工具集 |
| `migrate-checklist-to-review.py` | 批量迁移：将 .trae/specs 下历史 checklist.md 重命名为 review.md | Spec工具集 |
| `spec-cleanup.py` | Spec工作目录清理脚本——任务完成后归档中间产物，保持spec目录精简。 | Spec工具集 |
| `spec-loader-export-metrics.py` | spec_loader 配置与性能基线导出脚本。 | 渐进披露加载器 |
| `spec-loader-stress-test.py` | spec_loader 多进程并发写入压测脚本。 | 渐进披露加载器 |
| `spec-loader-warmup.py` | spec_loader 缓存预热脚本（Warmup Script）。 | 渐进披露加载器 |
| `spec-loader.py` | L2 渐进式披露规范加载器 CLI。 | 渐进披露加载器·枢纽 |
| `spec-sanity-check.py` | Spec Sanity Check - 规划文档主题健全性检查脚本 | Spec门禁 |
| `spec-tool.py` | Spec 文档工具集统一入口 | Spec工具集 |
| `suggest-spec-updates.py` | 模式反哺规范更新建议工具（Pattern→Spec Feedback Loop）。 | Spec工具集 |
