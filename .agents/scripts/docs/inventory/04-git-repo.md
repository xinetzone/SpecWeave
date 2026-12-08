---
id: "scripts-inventory-git-repo"
title: "Git与仓库运维（23）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/inventory/04-git-repo.toml"
---
# Git与仓库运维（23）


| 脚本 | 职责 | 族 |
|---|---|---|
| `check-commit-size.py` | 大文件提交粒度检查工具。 | 仓库门禁 |
| `check-concurrent-safety.py` | 并发模块安全检查 | 仓库门禁 |
| `check-file-placement.py` | 关键配置文件放置校验工具。 | 仓库门禁 |
| `check-gitignore.py` | .gitignore 覆盖检查（→ repo-check.py gitignore） | 仓库门禁·枢纽 |
| `check-risky-commands.py` | 高风险操作拦截检查CLI工具。 | 仓库门禁 |
| `check-root-hygiene.py` | 根目录卫生检查（Root Hygiene Checker）。 | 仓库门禁 |
| `check-sensitive-info.py` | sensitive-info-check: 敏感信息脱敏检查独立 CLI 工具。 | 仓库门禁 |
| `check-source-path-stability.py` | 信源引用稳定性扫描（Source Path Stability Gate，GATE-SPS）。 | 仓库门禁 |
| `check-submodule-pointer.py` | check-submodule-pointer.py: 子模块指针一致性健康检查。 | 仓库门禁 |
| `check-temp-lifecycle.py` | .temp/ 临时文件生命周期治理脚本。 | 仓库诊断 |
| `check-tree-order.py` | check-tree-order.py: Git tree 对象规范序预检。 | 仓库门禁 |
| `check-vendor.py` | vendor 目录合规检查（→ repo-check.py vendor） | 仓库门禁·枢纽 |
| `ci-check.ps1` | CI/CD pipeline check script | CI总入口·枢纽 |
| `ci-check.sh` | CI/CD pipeline check script | CI总入口·枢纽 |
| `ci-runner.py` | 声明式质量门禁统一执行器（读取 ci-gates.toml）。 | CI总入口 |
| `git-clean-stale-locks.ps1` | Git 陈旧锁文件清理 | 提交与子模块 |
| `git-commit-utf8.py` | Windows Git UTF-8 提交工具。 | 提交与子模块·枢纽 |
| `repo-brief.py` | repo-brief.py — 仓库状态简报（只读、零写入、零网络）。 | 仓库诊断 |
| `repo-check.py` | 仓库合规检查统一工具。 | 仓库门禁·枢纽 |
| `scan-git-index-view.sh` | Git 视图振荡只读诊断 | 仓库诊断 |
| `scan-git-secrets.sh` | Git 历史密钥泄露扫描 | 仓库诊断 |
| `submodule-commit.py` | Git 子模块原子提交工具。 | 提交与子模块 |
| `temp-triage.py` | 临时目录「可再生分级」清理法——盘点与分组建议工具（只建议，不删除）。 | 仓库诊断 |
