---
id: "scripts-overview-confusable-script-pairs"
title: "最容易混淆的脚本对"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/overview/03-confusable-script-pairs.toml"
---
# 最容易混淆的脚本对


| 困惑 | 区分 |
|---|---|
| `check-links.py` vs `check-anchors.py` | 前者校验链接目标文件与外部 URL；后者只校验 `#fragment` 锚点可达性（补前者盲区） |
| `check-*.py` vs `repo-check.py` | 一批 `check-gitignore` / `check-vendor` / `check-mermaid` / `check-filename-convention` / `check-role-permissions` 是**向后兼容薄包装**，实际逻辑在 `repo-check.py <子命令>`；`check-spec-*` 则转调 `spec-tool.py` |
| `check-*.py` vs `fix-*.py` | `check-` 多为只读门禁，`fix-` 为批量修复；同名对（如 `check-cmd-log-compliance` / `fix-cmd-log-compliance`）应先 check 后 fix |
| `docgen.py` vs `generate-*.py` | `generate-nav` / `generate-dashboard` / `generate-apps-index` 都是转调 `docgen.py` 的薄包装 |
| `check-mermaid.py` vs `mermaid-full-scan.py` | 前者是 CI 增量基线门禁（转调 repo-check），后者定期全量扫描 docs |
