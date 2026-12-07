---
id: "scripts-inventory-docs-metadata"
title: "文档与元数据治理（44）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/inventory/06-docs-metadata.toml"
---
# 文档与元数据治理（44）


| 脚本 | 职责 | 族 |
|---|---|---|
| `add-agents-frontmatter.py` | .agents/ 目录 Frontmatter 批量补全工具。 | frontmatter |
| `add-frontmatter-id.py` | 批量为缺失id字段的Markdown文件frontmatter添加id字段。 | frontmatter |
| `add-frontmatter-title.py` | 批量为Markdown文件的YAML frontmatter添加title字段（从H1提取）。 | frontmatter |
| `add-frontmatter.py` | 为 docs/knowledge/ 下缺少 frontmatter 的文件批量添加 YAML fro… | frontmatter |
| `analyze_frontmatter_issues.py` | 分析 frontmatter 路径问题的分类统计。 | frontmatter |
| `analyze_missing_sources.py` | 分析 frontmatter source 字段指向缺失文件的情况。 | 溯源修复 |
| `audit-metadata-ecosystem.py` | 元数据生态健康度审计工具。 | 元数据审计 |
| `build-ref-index.py` | 构建文件引用反向索引：{目标文件: [引用文件列表]}。 | 链接校验·枢纽 |
| `check-absolute-path-links.py` | 提交前质量门禁：拒绝 Markdown 文档中仍含盘符绑定 file:/// 绝对路径的链接。 | 链接校验 |
| `check-anchors.py` | Markdown 锚点（`#fragment`）可达性校验。 | 链接校验 |
| `check-file-size.py` | 源代码文件大小门禁 | 质量门禁 |
| `check-filename-convention.py` | 文件名规范检查（→ repo-check.py filename） | 质量门禁·枢纽 |
| `check-frontmatter.py` | Frontmatter 完整性校验工具。 | frontmatter·枢纽 |
| `check-hardcode.py` | Python 硬编码检测（AST，8 类） | 质量门禁 |
| `check-line-form.py` | 行形态校验：检测「行合并」故障与行首标记残缺。 | 质量门禁 |
| `check-links.py` | 扫描 Markdown 文件中的链接，校验外部 URL 可达性与本地文件引用有效性。 | 链接校验·枢纽 |
| `check-metadata-layering.py` | 元数据分层校验 | 元数据审计 |
| `check-move.py` | 文件移动时的路径迁移工具。 | 质量门禁 |
| `check_markdown_duplication.py` | Markdown 文档重复内容检测工具。 | 质量门禁 |
| `cleanup-dead-subsystems.py` | 死子系统清理（dry-run + 引用清理 + 原子提交） | 路径修复 |
| `docgen.py` | 文档索引与看板生成统一工具。 | 文档生成·枢纽 |
| `docgov.py` | docgov - 文档元数据治理统一 CLI 工具。 | 元数据审计 |
| `docs-as-product.py` | 文档即产品校验（结构/门禁/元数据/读者契约） | 元数据审计 |
| `export-md-to-pdf.py` | 三段式 Markdown+Mermaid -> PDF 导出工具。 | 文档生成 |
| `fix-file-urls.py` | 将 file:///<盘符>/spaces/SpecWeave/... 绝对链接转换为相对路径。 | 链接校验 |
| `fix-flexloop-reverse-links.py` | 修复 flexloop 子模块中遗留的反向依赖 Markdown 链接。 | 链接校验 |
| `fix-hardcoded-paths.py` | 可复用的「硬编码路径批量修复」工具。 | 路径修复 |
| `fix-x-toml-ref.py` | 自动生成/修复 Markdown 文件的 x-toml-ref 相对路径。 | frontmatter·枢纽 |
| `fix_cross_project_temp.py` | 修复 frontmatter source 字段中的跨项目路径和 temp 路径（通用版）。 | 溯源修复 |
| `fix_directory_and_missing.py` | 批量修复目录链接和缺失文件的 frontmatter source 路径。 | 溯源修复 |
| `fix_directory_link_warnings.py` | 批量修复目录链接警告：dir/ → dir/README.md | 链接校验 |
| `fix_docs_prefix_paths.py` | 批量修复 docs/ 前缀的 frontmatter source 路径。 | 溯源修复 |
| `fix_inline_broken_links.py` | Phase 7: 批量修复63个内联断链。 | 链接校验 |
| `fix_md_links.py` | 批量修复 Markdown 文件中缺少 .md 后缀的内部链接。 | 链接校验 |
| `fix_remaining_frontmatter.py` | 批量修复剩余的 frontmatter 路径问题。 | frontmatter |
| `generate-apps-index.py` | 应用清单索引生成（→ docgen.py apps） | 文档生成 |
| `generate-categories.py` | CATEGORIES.md 自动重建工具。 | 文档生成 |
| `generate-dashboard.py` | 执行看板生成（→ docgen.py dashboard） | 文档生成 |
| `generate-nav.py` | 文档导航生成（→ docgen.py nav） | 文档生成 |
| `generate-readme.py` | 目录 README 自动生成与索引更新工具。 | 文档生成·枢纽 |
| `migrate-frontmatter.py` | 批量迁移 TOML frontmatter 文件为 YAML+x-toml-ref 格式。 | frontmatter |
| `new-kb-doc.py` | 新建知识库/复盘/规范文档，自动生成符合项目规范的YAML frontmatter骨架。 | frontmatter |
| `scan_toml_frontmatter.py` | TOML frontmatter 基线扫描脚本。 | frontmatter |
| `verify_md_links.py` | Markdown 链接 .md 后缀验证 | 链接校验 |
