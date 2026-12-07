---
id: "scripts"
title: "Scripts 脚本目录"
x-toml-ref: "../../.meta/toml/.agents/scripts/README.toml"
---

# Scripts 脚本目录

`.agents/scripts/` 存放智能体自动化脚本与共享工具库（[lib/](lib/README.md)）。

> **导航主从关系（2026-12-07 更新，12-07 二轮补正）**：本文件是脚本的**唯一权威导航**。根层 28 个条目按**两轴正交**归类（见下表）——11 个「职责域」收纳 186 个一级脚本，17 个「支撑/包目录」按约束强度分层。另两处索引为专用视图，新增脚本须先登记 [_domains.json](_domains.json) 再落目录：
> - [_domains.json](_domains.json)：机器可读的「脚本名→域 slug」契约，新增/迁移脚本的唯一登记面；
> - [capability-registry/01-scripts.md](../contract/capability-registry/01-scripts.md)：按「触发关键词」检索的补充视图，不重复维护全量清单；
> - [GROUPING-INVENTORY.md](../GROUPING-INVENTORY.md)：`generate-agents-grouping.py` 的机器盘点产物，自动覆写。

## 根层全景（两轴正交，2026-12-07 二轮统一）

> **为什么合并成一张表**：早期本文用「11 域清单」与「子目录地图」两个章节分别描述两类目录，读者须自行映射两套世界观。二者实为**同一根层的两个正交分类轴**——轴 A（职责域）只覆盖一级脚本，轴 B（约束层）覆盖支撑/包目录，互不重叠。本表为唯一落点，下方各节为下钻细节。

**轴 A · 职责域（一级脚本，11 域，共 186 个 `.py`/`.ps1`/`.sh`/`.bat`/`.cmd`）**

数量口径＝**物理落点数**；`encoding-python` 另含 2 个留根脚本（概念归属 21），见留根说明。

| 子目录 | 职责域 | 物理落点 |
|---|---|---|
| `native-build/` | 原生扩展构建 | 11 |
| `wsl-container/` | WSL与容器运维 | 13 |
| `encoding-python/` | 编码与Python环境 | 19（+2 留根） |
| `git-repo/` | Git与仓库运维 | 22 |
| `spec-planning/` | Spec与规划 | 19 |
| `docs-metadata/` | 文档与元数据治理 | 44 |
| `knowledge-search/` | 知识库与检索 | 17 |
| `retro-methodology/` | 复盘与方法论 | 31 |
| `external-integration/` | 论坛与外部集成 | 4 |
| `mermaid/` | Mermaid专项 | 3 |
| `testing/` | 测试与验证 | 1 |

**轴 B · 支撑/包目录（17 个，按约束强度分层，非一级脚本）**

| 层 | 目录 | 约束 | 可动性 |
|---|---|---|---|
| 运行时根 | `lib/` | 241 个 py 以 `sys.path` 注入；148 处外部真引用 | ❌ 禁动（内部可重组） |
| 契约锚点 | `tests/`、`data/` | `test_layout_contract.py` 固化 `parents[1/2/4]`；1.3MB 基线 | ❌ 禁动 |
| 引用网 | `mdi/`、`hooks/`、`docs/`、`templates/`、`archive/`、`config/` | 真引用 4–24 处，可机械修复 | ⚠️ 可动，须同批修引用＋回归 |
| 独立工具包 | `forum_bot/`、`sg_dashboard/`、`gil-bench/`、`git-baidu-sync/`、`trae_edge_case_handler/` | 自包含，真引用 0–3 处 | ✅ 可动，收益≈0 |
| 长尾单文件 | `include/`、`shell/`、`logs/` | 各 1–2 文件；`logs/` 已 gitignore | ✅ 可动，收益≈0 |

**留根/非脚本条目（4 个，不属轴 A/B）**：`sitecustomize.py`（Python 启动自动加载，依赖 `sys.path` 根）、`constants.py`（被 `lib/` 11 处裸名 import）——两者概念归属 `encoding-python`，物理留根；`docker-cache`（50KB 无扩展名可执行文件，第一轮按扩展名过滤时未纳入 11 域，登记为分类盲区）；`requirements-dev.txt`（依赖清单）。

> **二级「族」是虚拟分组，不是物理目录（2026-12-07 二轮裁决）**：下方四个大域（文档与元数据治理/复盘与方法论/Git与仓库运维/Spec与规划）的清单表有「族」列，按**真实职责**归类（`frontmatter`/`链接校验`/`行动闭环` 等），**不对应任何子目录**——文件仍平铺在域目录内。理由：2026-12-07 对抗审查实测，按动词前缀（check-/fix-）切族会打散职责，而按职责切出的族被枢纽脚本钉死（如 `check-links` 被 745 文件引用、`check-frontmatter` 137），84 个脚本里仅 13 个低引用叶子可安全移动，零散移动破坏族内聚且要再付一轮全仓引用重写。虚拟分组拿到定位收益、零路径成本。带「·枢纽」标记的脚本引用面 ≥30 文件，物理细分时须保留原位。解除条件：若某族长大到 ≥15 个脚本且枢纽占比下降，可重新评估该族物理化（届时复用第一轮 `migrate.py` 工具链并完整回归）；解除人：治理委员会。

## 按任务找脚本（倒排入口）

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

**全量 11 域归类**见下方「一级脚本全量清单（按职责域）」；**机器盘点视图**见 [GROUPING-INVENTORY.md](../GROUPING-INVENTORY.md)（由 `generate-agents-grouping.py` 每次覆写，随脚本增减自动更新；用于交叉核对，不作为移动依据）。

## 为什么按 11 域物理拆分（2026-12-07 决策变更）

2026-12-05 曾判定「不做物理分目录」，依据是 186 个脚本引用密集、移动即大规模断链。2026-12-07 用户裁决改为物理拆分；执行前用七概念对抗审查确认三项前置条件：① `sitecustomize.py` / `constants.py` 因运行时加载机制必须留根；② 三种引用前缀（`.agents/scripts/`、`scripts/`、`./`）全量重写；③ Pester 与契约测试同步升级。拆分后 185 个脚本入 11 域、2 个留根，路径依赖统一 +1 层（`Path(__file__).parent` → `parents[1]`）。决策依据与审查记录见 `.temp/experiments/20261207-scripts-11dirs/review.md`（中间产物，不入库）。

## 深入阅读：分类用法文档

以下文档按旧分类给出脚本的详细用法（含参数示例），与下方职责域清单互补——前者讲「怎么用」，后者讲「有哪些」。

| 文档 | 主题 |
|---|---|
| [docs/usage/01-check-scripts.md](docs/usage/01-check-scripts.md) | 检查类脚本详解 |
| [docs/usage/02-generate-build-scripts.md](docs/usage/02-generate-build-scripts.md) | 生成与构建脚本详解 |
| [docs/usage/03-git-ci-scripts.md](docs/usage/03-git-ci-scripts.md) | Git 与 CI 脚本详解 |
| [docs/usage/04-fix-scripts.md](docs/usage/04-fix-scripts.md) | 批量修复与分析脚本详解 |
| [docs/maintenance/01-generate-readme-testing.md](docs/maintenance/01-generate-readme-testing.md) | `generate-readme.py` 维护与验证 |
| [mdi/PATTERN-APPLICATION.md](mdi/PATTERN-APPLICATION.md) | MDI 模式应用指南 |

## 最容易混淆的脚本对

| 困惑 | 区分 |
|---|---|
| `check-links.py` vs `check-anchors.py` | 前者校验链接目标文件与外部 URL；后者只校验 `#fragment` 锚点可达性（补前者盲区） |
| `check-*.py` vs `repo-check.py` | 一批 `check-gitignore` / `check-vendor` / `check-mermaid` / `check-filename-convention` / `check-role-permissions` 是**向后兼容薄包装**，实际逻辑在 `repo-check.py <子命令>`；`check-spec-*` 则转调 `spec-tool.py` |
| `check-*.py` vs `fix-*.py` | `check-` 多为只读门禁，`fix-` 为批量修复；同名对（如 `check-cmd-log-compliance` / `fix-cmd-log-compliance`）应先 check 后 fix |
| `docgen.py` vs `generate-*.py` | `generate-nav` / `generate-dashboard` / `generate-apps-index` 都是转调 `docgen.py` 的薄包装 |
| `check-mermaid.py` vs `mermaid-full-scan.py` | 前者是 CI 增量基线门禁（转调 repo-check），后者定期全量扫描 docs |

## 一级脚本全量清单（按职责域）

下列 11 个域互斥且穷尽，覆盖全部 186 个一级脚本（.py/.ps1/.sh/.bat/.cmd）。域是**职责**划分，不是文件扩展名或动词前缀。

### 原生扩展构建（11）

| 脚本 | 职责 |
|---|---|
| `build_caffe_ffi.bat` | Windows 批处理入口，转调 build_caffe_ffi.ps1 |
| `build_caffe_ffi.ps1` | caffe-ffi C++ 扩展构建（薄包装，转调通用构建器） |
| `build_demo_ffi.ps1` | demo-ffi C++ 扩展构建（薄包装） |
| `build_native_ext.ps1` | 通用原生 C++ 扩展构建器（scikit-build-core + MSVC） |
| `build_npu_ffi.ps1` | npu-ffi C++ 扩展构建（薄包装） |
| `build_xuan_ext_demo.ps1` | xuan-ext-demo C/C++ 扩展构建（薄包装） |
| `check-cmake-naming.py` | 版本校验：导入共享库 |
| `check_conda_recipe.py` | Conda Recipe 配置自动化检查脚本 |
| `test-dockerfiles.ps1` | Dockerfile 合法性与构建测试 |
| `verify_caffe_ffi.ps1` | caffe-ffi 构建产物加载与功能验证 |
| `verify_native_ext.ps1` | 通用原生扩展构建产物验证 |

### WSL与容器运维（13）

| 脚本 | 职责 |
|---|---|
| `bundle-project.ps1` | 项目打包（排除临时/依赖目录） |
| `cleanup-trae-cache.ps1` | Trae IDE 缓存清理 |
| `compact-vhdx-with-baseline.ps1` | WSL VHDX 压缩（带前后体积基线） |
| `compress-wsl-vhdx.ps1` | WSL VHDX 压缩（需管理员权限） |
| `deploy-trae-server.ps1` | Trae Server 远程部署 |
| `deploy-vscode-server.ps1` | VS Code Server 远程部署 |
| `docker-cache.ps1` | Docker 镜像缓存管理 |
| `docker-save-to-wsl-rootfs.py` | ⚠️  **仅供学习参考 — 不推荐生产使用** ⚠️ |
| `podman-remote-lock-audit.ps1` | Podman 远程锁诊断 |
| `Restart-WslDockerGpu.ps1` | 重启 WSL + Docker + GPU 透传栈 |
| `restore-wsl-from-cache.ps1` | 从缓存恢复 WSL 发行版 |
| `setup-wsl-docker-gpu.sh` | WSL + Docker + GPU 环境初始化 |
| `Verify-FileIntegrity.ps1` | 文件完整性校验 |

### 编码与Python环境（概念归属 21 = 物理落点 19 + 留根 2）

| 脚本 | 职责 |
|---|---|
| `check-encoding.ps1` | Windows PowerShell 编码诊断 |
| `check-powershell-pipe-safety.py` | 检查 Windows PowerShell 文本管道写中文文档的高风险模式。 |
| `check-pwsh7-compliance.py` | PowerShell 7 合规性检查脚本。 |
| `check-python310-compliance.py` | Python 3.10+ 合规性检查脚本。 |
| `check-rules-id-uniqueness.ps1` | 规则文档 id 唯一性检查（PowerShell 7） |
| `constants.py` | 脚本共用常量 |
| `fix-screenshot-tool.ps1` | 截图工具配置修复 |
| `fix-screenshot.cmd` | 截图工具编码修复（chcp 65001） |
| `Install-Profile.ps1` | 安装 PowerShell Profile |
| `normalize-eol.ps1` | 行尾归一（PowerShell） |
| `normalize-eol.sh` | 行尾归一（Bash） |
| `pickle_diagnosis_checklist.py` | DataLoader Pickle 序列化问题诊断检查清单脚本 |
| `profile.ps1` | PowerShell 会话启动配置 |
| `safe-kill.py` | 安全进程终止工具 |
| `setup-cmd-utf8.ps1` | CMD UTF-8 环境配置 |
| `setup-utf8-env.ps1` | UTF-8 环境变量配置 |
| `sitecustomize.py` | Python 启动时自动执行的站点定制模块，配置 UTF-8 编码环境。 |
| `test-encoding-safety.ps1` | 编码安全测试 |
| `verify-batch2-lib.py` | lib/ 共享库 Python 3.10+ 迁移验证 |
| `verify-encoding.ps1` | UTF-8 编码验证 |
| `verify-sitecustomize-autoload.py` | sitecustomize.py 自动加载验证脚本。 |

### Git与仓库运维（22）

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
| `git-clean-stale-locks.ps1` | Git 陈旧锁文件清理 | 提交与子模块 |
| `git-commit-utf8.py` | Windows Git UTF-8 提交工具。 | 提交与子模块·枢纽 |
| `repo-brief.py` | repo-brief.py — 仓库状态简报（只读、零写入、零网络）。 | 仓库诊断 |
| `repo-check.py` | 仓库合规检查统一工具。 | 仓库门禁·枢纽 |
| `scan-git-index-view.sh` | Git 视图振荡只读诊断 | 仓库诊断 |
| `scan-git-secrets.sh` | Git 历史密钥泄露扫描 | 仓库诊断 |
| `submodule-commit.py` | Git 子模块原子提交工具。 | 提交与子模块 |
| `temp-triage.py` | 临时目录「可再生分级」清理法——盘点与分组建议工具（只建议，不删除）。 | 仓库诊断 |

### Spec与规划（19）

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

### 文档与元数据治理（44）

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

### 知识库与检索（17）

| 脚本 | 职责 |
| `analyze-xlsx-test-report.py` | 解析 .xlsx 测试报告并导出 Markdown 报告。 |
| `audit-wiki-count-declarations.py` | OKF 知识包交付的「计数类声明」取证与对账脚本。 |
| `backup-knowledge.py` | 知识库备份/恢复/时光机 CLI 工具。 |
| `check-academic-sources.py` | 学术来源自动化验证脚本（L0-L2 MVP）。 |
| `check-source-traceability.py` | 扫描 Markdown 文件的 frontmatter，提取 source 溯源字段，建立"源文件→… |
| `check-wiki-staleness.py` | Wiki / 知识库新鲜度检查脚本。 |
| `credibility-stats.py` | 可信度标记统计工具。 |
| `defuddle-batch-extract.py` | 使用defuddle批量提取网页内容，支持llms.txt格式和普通URL列表。 |
| `extract-key-entities.py` | extract-key-entities.py - 从子代理报告中提取关键实体汇总表 |
| `feishu-doc-extract.py` | SaaS云文档内容提取CLI（飞书/钉钉/企微等）。 |
| `generate-graph.py` | 通用知识图谱生成器命令行入口。通过TOML配置从Markdown文档集生成交互式HTML知识图谱。 |
| `generate-knowledge-graph.py` | 第一性原理知识图谱生成脚本。解析Markdown文档提取节点和关系，生成交互式vis-network… |
| `generate-knowledge-index.py` | 知识库多维索引生成工具。 |
| `knowledge_graph_config.py` | 知识图谱可视化配置模块。 |
| `knowledge_graph_data.py` | 第一性原理知识图谱静态数据模块。 |
| `review-knowledge.py` | 对抗式审查 CLI 工具。 |
| `search-knowledge.py` | 知识库检索 CLI 工具。 |

### 复盘与方法论（31）

| 脚本 | 职责 | 族 |
|---|---|---|
| `check-action-closure.py` | P-2 洞察到行动的闭环检查器。 | 行动闭环 |
| `check-action-first.py` | Action-First 输出范式合规性自检工具 | 行动闭环 |
| `check-action-items.py` | 扫描复盘报告中的行动计划表格，提取状态为"待规划"的条目，输出待办清单。 | 行动闭环 |
| `check-atomization-coverage.py` | 原子化前置检查：搜索已有模式库，判断新洞察是否被已有模式覆盖。 | 原子化 |
| `check-atomization-duplication.py` | 原子化后内容一致性检查：检测源文件中是否残留已提取至模式文件的深度分析内容。 | 原子化 |
| `check-busfactor.py` | 人维关系冗余（bus factor）扫描 | 治理合规 |
| `check-cmd-log-compliance.py` | CMD-LOG v1.3.0 合规性检查器：自动验证命令集执行日志是否符合强制日志纪律。 | CMD-LOG |
| `check-duplication.py` | 自动化重复代码检测工具。 | 方法论编排·枢纽 |
| `check-margin.py` | 四维留余框架交互式检查工具。 | 治理合规 |
| `check-pattern-quality.py` | 方法论模式文档质量检查 | 治理合规 |
| `check-raci-compliance.py` | RACI合规性检查器：验证Markdown文档中的RACI矩阵是否符合治理规范。 | 治理合规 |
| `check-report-categorization.py` | 复盘报告归类验证：检查 reports/ 根目录下是否存在未归类的报告。 | 治理合规 |
| `check-retro-data.py` | 复盘报告量化数据验证器。 | 复盘数据 |
| `check-retrospective-index.py` | 复盘体系索引一致性检查（薄包装） | 复盘数据 |
| `check-role-permissions.py` | 角色权限检查（→ repo-check.py roles） | 治理合规 |
| `check-skill-quality.py` | Skill 五要素质量检查 | 方法论编排·枢纽 |
| `check-skill-registration.py` | Skill 四处登记面只读判定器（dry-run）。 | 方法论编排 |
| `check-stage-guardrail-runtime.py` | 阶段守卫运行时强制执行工具。 | 阶段守卫 |
| `check-stage-guardrails.py` | 阶段守卫日志离线分析 | 阶段守卫 |
| `check-version-ripple.py` | 版本涟漪效应检测器 (Version Ripple Detector) | 治理合规 |
| `finalize-atomization.py` | 原子化操作收尾脚本：自动完成断链修复、导航更新、看板刷新等后处理工作。 | 原子化·枢纽 |
| `fix-cmd-log-compliance.py` | CMD-LOG v1.3.0 合规性自动修复脚本：批量修复 check-cmd-log-compli… | CMD-LOG |
| `generate-sg-dashboard.py` | generate-sg-dashboard.py — 阶段守卫日志聚合可视化仪表盘生成工具（入口垫片… | 阶段守卫 |
| `load-adversarial-addendum.py` | 对抗审查补充内容自动加载器 - CLI入口 | 方法论编排 |
| `pattern-maturity-stats.py` | 模式库成熟度分布统计脚本（薄包装层）。 | 模式成熟度 |
| `pattern-maturity.py` | 模式成熟度统一工具。 | 模式成熟度·枢纽 |
| `scan-adversarial-wiki.py` | 扫描wiki知识库中旧版"四大攻击者"定义的使用，分类标记并生成报告。 | 方法论编排 |
| `scan-maturity-upgrades.py` | 模式成熟度偏差扫描脚本（薄包装层）。 | 模式成熟度 |
| `seven-concepts-trigger.py` | 七概念方法论触发匹配工具 | 方法论编排 |
| `test-seven-concepts-trigger.py` | 七概念触发工具批量测试 | 方法论编排 |
| `trigger_matcher.py` | 触发词三级信号匹配器（Keyless 渐进式披露模式） | 方法论编排 |

### 论坛与外部集成（4）

| 脚本 | 职责 |
| `agents.py` | 泛化引擎 CLI —— 新项目脚手架初始化工具。 |
| `forum-bot.py` | forum-bot.py — forum.trae.cn 论坛自动化操作工具（入口垫片）。 |
| `ha_api.py` | Home Assistant API 自动化脚本。 |
| `test-wechat-extraction.ps1` | 微信内容提取测试 |

### Mermaid专项（3）

| 脚本 | 职责 |
| `check-mermaid-quotes.py` | Mermaid 引号语法检查 |
| `check-mermaid.py` | Mermaid 检查（→ repo-check.py mermaid，CI 增量基线） |
| `mermaid-full-scan.py` | Mermaid 全量扫描（docs 目录） |

### 测试与验证（1）

| 脚本 | 职责 |
| `test_trae_edge_case_handler.py` | trae_edge_case_handler.py 模块功能测试。 |


## 支撑/包目录（轴 B 下钻）

17 个支撑/包目录的分层表已上移至本文「根层全景（两轴正交）」一节的轴 B，此处不重复维护，唯一权威以该节为准。

正确读法是**按约束强度分层**，不是按划分轴归类。2026-12-05 复核发现：早期把这里记为「混用四种划分轴」是**伪诊断**——统一轴会迫使 `lib/`（运行时根，241 处注入）与 `config/`（单文件）遵守同一规则，而两者性质差三个数量级。真正的问题是**量级悬殊**（`lib/` 279 文件 vs `config/`/`include/`/`data/` 各 1 个）与 `lib/` 内部两种组织并存（25 个模块目录 + 42 个平铺模块）。

### 移动子目录前必须知道的 5 项隐藏约束

早期技术债登记只写了 `tests/` 契约一项，以下 4 项是复核时补齐的——**任何一项被忽略都会造成静默失效**：

1. **`lib/` 是运行时根**：241 处 `sys.path` 注入 + 包内相对导入（`from .python310_version_check import`）。`lib/` 内模块**不可移出 `lib/`**，只能在其内部重组，且须同步全部注入点。
2. **引用面判据必须能识别包前缀**：只匹配 `from X import` 会漏掉 `from lib.X import`，把活模块误判为死代码。2026-12-05 实测：42 个 `lib/` 平铺模块中仅 1 个（`knowledge_fuzzer.py`）真零引用，而朴素判据误判 28 个。
3. **函数体内延迟 import 不可见**：`_h_*` 系列 handler 在函数体内 import 依赖模块，删除依赖方后**只有执行到该分支才 ImportError**，事后 `import lib` 验证仍全绿。`cleanup-dead-subsystems.py` 已于 `caf0f83ea` 增加 AST 引用扫描拦截此类清理。
4. **零引用 ≠ 死代码**：`trae_edge_case_handler/` 代码引用为 0，但被 `standards/teams/trae-edge-case-handler/` 整套文档族描述且当日仍有提交；`git-baidu-sync/` 是 13 对 `.ps1`/`.sh` 双平台工具包。死代码走 `archive/`（当日刚归档 6 个退役脚本）。
5. **`lib/` 内部双组织**（27 模块目录 + 24 平铺实现模块）：平铺模块**不是一律不可动**，而是按「lib 外引用数」分层——枢纽留顶层，功能族归拢为子包（详见下节）。已归拢：`knowledge_*`（10 模块）、`ps1_*`（2 模块）。

### lib/ 内部重组范式：thin-entry-shim（2026-12-05 落地）

`lib/` 顶层平铺模块的归拢**已有成熟范式**：`patterns.py` → `pattern_maturity/`、`knowledge_*` → `knowledge/`。**不要硬搬**——硬搬要改 241 处 `sys.path` 注入与全部 import；垫片范式下外部引用改动为 **0**。

| 判据 | 处置 | 实例 |
|---|---|---|
| lib 外引用 ≥ 8 | **枢纽，留顶层**（迁入子包会让全库依赖子包路径） | `python310_version_check`(374)、`cli`(64)、`project`(42)、`frontmatter`(22)、`markdown`(15)、`atomic_write`(16)、`patterns`(8)、`spec_loader`(9) |
| lib 外引用 ≤ 3 且有家族内聚 | **归拢为子包 + 顶层垫片** | `knowledge_*` 10 模块 5729 行（组内互依）；`ps1_*` 2 模块 1989 行（显式配套声明） |
| 其余（lib 外引用 2–5、无家族内聚） | **不动**（判据不成立，强行归拢只是换位置） | `quality_report`（跨子包共享的报告基础设施，lib 内引用 10）、`rules`(6)、`spec_loader`(6) |

**「家族内聚」的正确判据（2026-12-07 修正）**：满足以下任一即可，**「被同一测试文件覆盖」不算**——

- **A 组内互依**：同前缀模块互相 import（`knowledge_*` 内部 10 条依赖链）。
- **B 显式配套声明**：docstring 或正文声明配套关系（`ps1_test_cases` 明写它是 `ps1_syntax` 的共享测试用例）。**配套测试数据本就不 import 被测模块**，只查 import 会漏判整个家族。
- **✗ C 同测试覆盖（已降级为旁证）**：`quality_report` 与 `quality_rules` 被同一测试文件覆盖，但前者是跨子包共享的报告基础设施（lib 内引用 10），后者仅 29 行 file URL 检查——**职责不同源**，同测试只反映测试文件组织方式。

**引用面统计必须覆盖四种 import 形态**（2026-12-05、12-07、12-07 三轮在此连续出错，漏判即把活模块当死代码）：

1. `from lib.X import a` → `node.module == "lib.X"`
2. **`from lib import X`** → `node.module == "lib"`、符号在 `node.names`（12-07 上午漏此项，`link_baseline` 359 行被误判零引用，实际被核心脚本 `check-links.py` 引用）
3. `import lib.X` / 函数体内的延迟 import（AST 须 `ast.walk` 遍历全部节点，不能只看模块顶层）
4. **`lib` 外裸名 import**（`from X import a` / `import X`，依赖 `sys.path.insert(0, lib)` 注入，**不带 `lib.` 前缀**）——12-07 下午补登：实测 `python310_version_check` 372 处、`cli` 2 处（`forum_bot/__init__.py`、`sg_dashboard/__init__.py`）、`rules` 1 处（`mdi/validator/core.py`）。仅按形态 1–3 统计会把 `python310_version_check` 从 374 误判为 2，**枢纽判据直接失真**。

> 判据工具侧的现状：`cleanup-dead-subsystems.py` 的 `scan_live_references()` 用 `n.split(".")[0]` 兜底，**四种形态全覆盖，无需修**；缺口只在本文档的判据描述。

**垫片三条硬要求**（违反任一条都是静默失效）：

1. **不能用 `from ... import *`**：它不导入下划线开头的符号，而 `_SCENARIO_HANDLERS`、`_calc_brace_depth`、`_skip_ps1_here_string` 等私有符号有外部引用（`cleanup-dead-subsystems.py`、契约测试、Pester 端）。必须用 `importlib` 显式转发 `dir(_impl)` 全部符号。
2. **必须修正 `__file__` 层数**：`lib/X.py` 迁入 `lib/knowledge/X.py` 后 `parents[3]` → `parents[4]`、`parent.parent` → `parents[2]`。**漏改不报错，只静默指向错误目录**——`knowledge_*` 7 个模块、`ps1_test_cases` 的 `write_json` 都踩了这坑。
3. **外部平铺依赖改 `lib.` 前缀**：子包内 `from .X` 只能指向同包模块；对 `lib/` 顶层模块的依赖须写 `from lib.X`。
4. **有 CLI 入口的模块，垫片必须转发 `main()`**：`ps1_test_cases` 的 `python -m lib.ps1_test_cases --export-json` 是 Pester 端数据源，只转发符号会丢掉 `__main__` 入口，跨平台测试静默空转。
5. **模块级可变状态是垫片的硬阻断项**（12-07 补登，前四条只覆盖「符号可达性」，漏了「状态可达性」）：若模块用 `global` 维护模块级缓存，或被测试 `monkeypatch.setattr(module, "_X", ...)` 直接改写，**垫片化会让注入静默失效**——`setattr` 打在垫片模块上，而实现的 `global _X` 读的是实现自身命名空间，**不报错、不告警、测试照常"通过"，但测的是真实数据而非夹具**。迁移前必须先跑 `ast` 扫「模块级赋值 ∩ 函数内 `global` 语句」，命中即**放弃垫片**（除非同时改测试注入方式，属独立决策）。

**已知垫片阻断实例**：`api_docs`（详见下节）。

### `api_docs` + `_api_modules_data`：判据命中但垫片被 V 证伪（2026-12-07）

这两个模块**满足上表全部归拢判据**（lib 外引用 2 ≤ 3；A 组内互依 `api_docs` → `_api_modules_data`；B docstring 明写「内部数据模块，由 `lib.api_docs` 导入使用，不直接对外暴露」；共 684 行），但**垫片化会造成静默失效，故判定为不可归拢**：

| # | 失效链 | 后果 |
|---|---|---|
| 1 | `tests/docs/test_api_docs_split.py:59` 的 `monkeypatch.setattr(api_docs, "_MODULES", ...)` 打在垫片，`_get_modules()` 的 `global _MODULES` 读实现命名空间 | 夹具 `MODULES_FIXTURE`（2 条）被真实 16 条注册表取代，**测试仍绿但断言对象已变** |
| 2 | 上一条的直接伤害：真实注册表含 `handwritten` 分片与真实 slug | `test_missing_markers_raises_and_file_untouched` 等用例从「验证守卫」退化为「碰巧通过」 |
| 3 | `python -m lib.api_docs --split` 是 `lib/README.md` 记载的**唯一 CLI 形式**，且被测试硬断言该字符串 | 垫片须转发 `__main__`，而 `importlib` 符号转发不含 `__main__` 块 |
| 4 | `lib/README.md` frontmatter `source: "api_docs.py"` 自举依赖该生成器 | 生成器一旦失效，API 文档静默过期且无人察觉 |

**根因**：`api_docs` 是 `lib/` 平铺模块中**唯一**使用模块级 `global` 缓存（`_MODULES`）的模块，也是**唯一**被 `monkeypatch` 直接 setattr 的模块——两者同源，不是巧合。已用最小复现实验（`shim` + `pkg.impl` 两文件）证伪：注入 `['FIXTURE_INJECTED']` 后 `shim.generate()` 仍返回 `['REAL_DATA']`，**无任何异常**。

**处置**：**不动**。`api_docs`/`_api_modules_data` 留在 `lib/` 顶层。解除条件：若要把测试注入改为「通过 `lib.api_docs` 的公开 setter 或依赖注入」并同步改 `monkeypatch` 目标，方可重新评估——属独立决策，解除人：待定。

#### 2026-12-07 补记：溯源 bug 已修，但归拢仍阻断（解除条件未变）

排查该家族时发现生成器本身有**伪溯源 bug**（已由 `525c38820` 修复），这改变了上表第 4 条的强度，但**不改变归拢结论**：

- **原 bug**：`write_split_docs` 给每个分片写 `source: "lib/api_docs.py#{slug}"`——路径按 scripts 根解析（实际须相对分片自身目录 `lib/docs/`），且锚点 `#project`/`#cli` 等在 `api_docs.py` 中**并不存在**（实测计数 0）。同族第二处：首次生成 README 时写 `lib/api_docs.py`，从 `lib/` 解析会落到不存在的 `lib/lib/`。
- **为何长期未被发现**：门禁 `check-frontmatter.py` / `check-metadata-layering.py` **只校验 `source` 字段存在性，不校验值可达性**；`.meta/toml` 镜像不含 `source`。
- **反直觉之处**：现存 16 个分片的 `source` 全为 `../api_docs.py`——**产物是对的、生成器是错的**。此时「重跑生成器让产物与代码一致」是错误动作，会破坏 14 个正确溯源。正确方向是让代码回到产物的状态，修复后与全部 14 个非手写分片**零漂移**（这同时是最强验证）。
- **对第 4 条的影响**：`lib/README.md` 的 `source: "api_docs.py"` 语义不变（生成器来源），自举依赖仍在 ⇒ **第 4 条不因修复而解除**。

**遗留缺口（独立于归拢）**：溯源字段的「相对谁解析」与「锚点是否真实」无任何门禁覆盖。同一伪锚点模式全仓仅 `api_docs.py` 一处（未扩散），故暂不新增门禁；若后续出现第二处，须补 `source` 值可达性校验。

**验证判据**：`tests/governance/test_lib_import_contract.py` 迁移前后必须逐位一致（12-05 `knowledge`：20 passed / 9 skipped；12-07 `ps1`：26 passed / 1 failed → 27 passed / 0 failed，其中那条 failed 是预先记录的存量 bug 红灯）；全量 `pytest tests/` 的 failed/errors 清单必须逐位不变（12-07 实测：14 failures / 29 errors 零新增，tests 4909 → 4988）。

> ⚠️ **全量回归的汇总行可能被覆盖**：`pytest` 结尾若有 safe-delete guard 等插件输出，汇总行会被拼接吞掉（12-07 实测 `tail` 只见进度条）。**须用 `--junitxml` 精确提取 failures/errors 清单**，否则会误判为「零失败」。

> ⚠️ **判「零新增」必须跑基线，不能只看当前数字**：12-07 复核 `tests/docs` + `tests/governance` 得 2 failures + 1 error，若直接归因「我引入了 3 条」是错的——`git stash` 后重跑**同样 3 条且同名**（`test_doc_navbar_options` 存量）。基线先测才分得清「我引入的」与「存量」。全量 `pytest tests/` 在本机 5 分钟内跑不完会被 SIGTERM，**须按目录分组跑**。

**测试环境**：项目无 venv，用 `uv venv .temp/venv-py314 --python 3.14` + `uv pip install pytest pyyaml openpyxl markdown-it-py mdit-py-plugins sphinx myst-parser cryptography`；`tests/docs/sphinx_config` 依赖私有包 `mystx`，须 `--ignore` 排除。契约测试对缺失第三方依赖应 `skip` 而非 `fail`——契约只守护路径与符号。

**技术债解除条件**：剩余平铺模块中多数为枢纽，按上表判据**不应再动**；新增模块若满足「lib 外引用 ≤3 + 家族内聚（A 或 B）**且无模块级可变状态**」可按本范式归拢。另有独立问题：`ps1_test_cases` 是测试数据却放在生产库 `lib/` 中，长期应考虑迁往 `tests/`——但那会改变 `from lib.ps1_test_cases import` 公共 API，属独立决策。解除人：待定。

**2026-12-07 复核结论**：`lib/` 顶层 35 个平铺模块已全量按四形态判据重算引用面，**无新增可归拢家族**——`api_docs` 家族是唯一判据命中者，已被 V 证伪（见上节）；其余候选（`adversarial_addendum`/`risk_interceptor`/`io_safety`/`cache`/`duplication`/`future_annotations`/`link_baseline`/`markdown_checker`/`process`）均**无家族内聚**（各自独立、跨前缀），`quality_rules`(ext 1) 与 `quality_report`(lib 内引用 10) 职责不同源，`python310_version_check`(374) / `cli`(64) / `rules`(6) / `spec_loader`(9) / `markdown`(15) / `atomic_write`(16) / `frontmatter`(22) / `project`(42) / `patterns`(8) 为枢纽。**本轮重组到此收敛：不是「没找到可动的」，而是「判据已穷尽且被证伪」。**

## 原生扩展构建工具族（归属待定，勿归档）

根目录 8 个脚本构成**完整工具族**，不是散落的治理脚本：

| 脚本 | 角色 |
|---|---|
| `build_native_ext.ps1` | 通用构建器（scikit-build-core + MSVC），经 `lib/NativeBuild.psm1` 自动发现项目/conda/VS |
| `build_caffe_ffi.ps1` / `build_npu_ffi.ps1` / `build_demo_ffi.ps1` / `build_xuan_ext_demo.ps1` | 薄包装，各自 `Join-Path $PSScriptRoot "build_native_ext.ps1"` 调用通用构建器并传入项目名 |
| `verify_native_ext.ps1` / `verify_caffe_ffi.ps1` | 构建产物验证 |
| `build_caffe_ffi.bat` | Windows 批处理入口，转调 `.ps1` |

**归属问题**：这族工具服务于具体应用（`caffe-ffi` / `npu-ffi` / `demo-ffi` / `xuan-ext-demo`），但 4 个目标项目中有 5 个位于 `projects/` submodule，按 AGENTS.md「submodule ❌ 不可直接修改」无法迁出，故暂留本目录。

**为何不可归档**（2026-12-05 复核）：

- `tests/powershell/test_build_scripts.Tests.ps1`（991 行，117 用例）以 `$script:repoScripts` 硬编码在本目录定位这 8 个脚本，含 60+ 处存在性与内容断言；归档即整套 Pester 失效。
- 该测试套件于 `ced2425d1` 随「按被测物族重组测试目录」一并维护，并新增 `tests/governance/test_layout_contract.py` 把「锚点必须解析到 `.agents/scripts`」固化为断言。
- `data/mermaid-baseline.json` 含 2 处 `build_native_ext.ps1` 基线条目，移动会触发 Mermaid 增量基线门禁。

> 该族**未接入 CI**（`.github/workflows` 与 `ci-check.ps1` 均无 Pester 调用），需手动运行：`pwsh -NoProfile -Command "Invoke-Pester -Path .agents/scripts/tests/powershell/test_build_scripts.Tests.ps1 -Output Detailed"`。未接 CI 是接入缺口，不是废弃信号。

## 已知接入缺口

| 对象 | 缺口 | 现状 | 解除条件 |
|---|---|---|---|
| [test_trae_edge_case_handler.py](testing/test_trae_edge_case_handler.py) | 位于 `testing/` 域根级，而 `pytest.ini` 的 `testpaths = .agents/scripts/tests` 只收集 `tests/` ⇒ pytest 永远收集不到它 | 手动运行 16 项断言全部通过；被测对象 `trae_edge_case_handler/` 是完整包 | 迁入 `tests/` 对应分组并把模块级 `assert` 改为 `test_` 函数；**勿归档** |
| `verify-batch2-lib.py` 的 `--fix` 分支 | 依赖的 `migrate-to-python310.py` 已归档，`SCRIPTS_DIR / "migrate-to-python310.py"` 不再存在 | 7 项验证功能不受影响；仅 `--fix` 分支打印「迁移脚本不存在」后返回 | 确认无需再迁移后删除 `--fix` 分支与旧提示；不建议改指 `archive/`（守卫会 exit 2） |

## 相关模式

- [工具工作流组合](../../docs/retrospective/patterns/methodology-patterns/tools-automation/tool-workflow-composition.md)
- [工具链成熟度](../../docs/retrospective/patterns/methodology-patterns/tools-automation/toolchain-maturity.md)
- [共享库引力定律](../../docs/retrospective/patterns/methodology-patterns/tools-automation/shared-lib-gravity.md)
