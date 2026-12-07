---
id: "scripts-usage-check-scripts"
title: "检查类脚本使用说明"
source: "README.md#使用说明"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/usage/01-check-scripts.toml"
---
# 检查类脚本使用说明

本文档描述 `.agents/scripts/` 目录下所有检查（check）类脚本的用法。

---

## check-gitignore.py

验证 `.gitignore` 是否包含所有必需的忽略规则，并确认 `git status` 中不包含临时依赖文件。

```bash
python .agents/scripts/git-repo/check-gitignore.py
```

---

## check-vendor.py

验证 `vendor/` 第三方依赖目录的结构合规性和元数据完整性：

- **目录结构检查**：验证根目录是否存在 `README.md` 和 `VERSION.md`
- **元数据完整性**：检查每个手动管理依赖子目录的 `README.md` 是否包含必需字段（名称、版本、来源、引入日期、用途、许可证）
- **.gitignore 规则验证**：确认 `vendor/` 已在 `.gitignore` 中配置忽略
- **Submodule 深度集成验证（--deep）**：检查 git submodule 初始化状态、工作树清洁度、VERSION.md commit 一致性、项目中非法 vendor 引用（sys.path hack/import vendor.）、pytest 测试路径隔离
- **自动修复（--fix）**：自动创建缺失的模板文件和目录结构
- **引用扫描（--scan-refs）**：扫描代码中对 vendor 路径的引用，辅助识别未使用依赖

```bash
# 合规性检查（默认，快速）
python .agents/scripts/git-repo/check-vendor.py

# 深度集成验证（包含 submodule 检查、非法引用扫描、测试隔离检查）
python .agents/scripts/git-repo/check-vendor.py --deep

# 自动创建缺失的模板文件
python .agents/scripts/git-repo/check-vendor.py --fix

# 扫描代码中的 vendor 引用
python .agents/scripts/git-repo/check-vendor.py --scan-refs

# 修复并扫描引用
python .agents/scripts/git-repo/check-vendor.py --fix --scan-refs

# 完整检查（深度+引用扫描）
python .agents/scripts/git-repo/check-vendor.py --deep --scan-refs
```

---

## check-anchors.py

校验 Markdown 链接中 `#fragment` 锚点是否真实存在于目标文件（`check-links.py` 只校验目标文件存在，不校验锚点）。

```bash
python .agents/scripts/docs-metadata/check-anchors.py --path .agents --exempt templates
python .agents/scripts/docs-metadata/check-anchors.py --path playground/life/workbuddy \
    --exempt wiki/themes/_template
```

- **GitHub slug 规则**：小写、去 `*`/反引号、去标点（保留下划线）、空格转连字符、同名标题追加 `-1`/`-2`
- **双渲染面容忍**：同一标题同时按 GitHub（保留前导/连续连字符）与 docutils/Sphinx（压缩连字符、去首尾连字符）两种 slug 校验，任一命中即视为可达——避免 `## ⚠️ 警示` 这类符号开头标题的 `#警示` 链接被误报
- **标题标记剥离**：标题内的 HTML 标签（`<kbd>`）与 Markdown 链接/图片（`[文本](url)`）按渲染后可见文本生成 slug
- **跳过**：围栏代码块内文本、外部 URL、`file://`、`#L12`/`#L12-L20` 行号引用、含 `{}`/`<>` 的占位符锚点与占位符路径、站点绝对路径（`/concepts/x.md`）与系统绝对路径（`C:\...`）；目标路径的 `?query` 先剥离，锚点按 URL 解码
- **跨根引用**：目标在 `--path` 之外但文件存在时按需解析，不误报「目标缺失」
- **退出码**：0 = 无锚点断链；1 = 有断链或目标缺失（逐条打印文件与行号）
- **基线说明**：`--path .agents --exempt templates` 当前存量为 24 条历史锚点断链（标题改写后未同步链接），尚未纳入 CI 门禁

---

## check-links.py

扫描项目中的所有 Markdown 文件，提取并校验链接有效性：

- **本地文件引用**：检查相对路径引用的目标文件是否存在（默认启用）
- **外部 URL 检查**：通过 HTTP HEAD 请求检查外部链接可达性，HEAD 失败时自动用 GET `Range: bytes=0-0` 回退（需显式启用）
- **x-toml-ref 校验**：校验 Markdown 文件 frontmatter 中 `x-toml-ref` 指向的 TOML 元数据文件是否存在（需显式启用）
- **结果缓存**：外部链接检查结果缓存 7 天（存于 `.agents/cache/external-links-cache.json`），避免重复请求
- **模板占位符过滤**：自动跳过 `<!-- ... -->` 格式的模板占位符与 `{变量名}` 占位符
- **智能容错**：401/403（反爬虫/需认证）和 405（不支持 HEAD）视为链接可达
- **自动修复**：支持 `--fix` 自动修复可修复断链（绝对路径→相对路径、`../` 层级校正、目录斜杠补全、文件名重命名映射）

### 参数说明

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `--path PATH` | Path | 项目根目录 | 指定单个目标目录进行扫描 |
| `--paths PATH [PATH ...]` | Path+ | — | 指定多个目标目录批量扫描（与 `--path` 互斥） |
| `--check-external` | flag | `false` | 同时检查外部 HTTP/HTTPS 链接可达性 |
| `--check-x-toml-ref` | flag | `false` | 校验 frontmatter 中 `x-toml-ref` 指向的 TOML 文件是否存在 |
| `--timeout N` | int | `10` | 外部链接检查超时秒数 |
| `--workers N` | int | `5` | 并发检查外部链接的线程数 |
| `--exclude DIR [DIR ...]` | str+ | `docs/templates` | 额外排除的目录名称 |
| `--fix` | flag | `false` | 自动修复可修复的断链 |
| `--dry-run` | flag | `false` | 与 `--fix` 配合使用，仅预览修复内容不写入文件 |
| `--rename OLD=NEW [OLD=NEW ...]` | kv+ | `[]` | 文件名重命名映射（文件迁移后修复引用） |
| `--no-cache` | flag | `false` | 外部链接检查时强制重新请求，忽略缓存 |
| `--clear-cache` | flag | `false` | 清除外部链接检查缓存后退出 |
| `--cache-ttl N` | int | `7` | 外部链接缓存有效期（天） |
| `--json` | flag | `false` | 以 JSON 格式输出结果（便于 CI 集成） |

### 使用示例

```bash
# 仅检查本地文件引用（默认，快速）
python .agents/scripts/docs-metadata/check-links.py

# 检查指定目录（单目录）
python .agents/scripts/docs-metadata/check-links.py --path docs/

# 检查多个目录（批量扫描，去重）
python .agents/scripts/docs-metadata/check-links.py --paths docs/retrospective docs/knowledge .agents/

# 同时检查外部链接（使用缓存，7天内不重复请求）
python .agents/scripts/docs-metadata/check-links.py --check-external

# 校验 x-toml-ref TOML元数据引用完整性
python .agents/scripts/docs-metadata/check-links.py --check-x-toml-ref

# 全量检查：本地引用 + 外部链接 + x-toml-ref
python .agents/scripts/docs-metadata/check-links.py --check-external --check-x-toml-ref

# 强制重新检查所有外部链接（忽略缓存）
python .agents/scripts/docs-metadata/check-links.py --check-external --no-cache

# 清除外部链接检查缓存
python .agents/scripts/docs-metadata/check-links.py --clear-cache

# 指定超时与并发数
python .agents/scripts/docs-metadata/check-links.py --check-external --timeout 15 --workers 8

# 自定义缓存有效期（天）
python .agents/scripts/docs-metadata/check-links.py --check-external --cache-ttl 14

# 排除指定目录
python .agents/scripts/docs-metadata/check-links.py --exclude docs/templates vendor node_modules

# 自动修复可修复的断链（预览模式，不写入文件）
python .agents/scripts/docs-metadata/check-links.py --fix --dry-run

# 自动修复可修复的断链（实际写入）
# 修复类型：绝对路径→相对路径、相对路径层级校正（../层数错误）、目录斜杠补全
python .agents/scripts/docs-metadata/check-links.py --fix

# 修复同时处理文件重命名映射（可多个）
python .agents/scripts/docs-metadata/check-links.py --fix --rename old-name.md=new-name.md chapter1.md=part1.md

# 检查指定目录 + x-toml-ref + JSON输出（CI集成）
python .agents/scripts/docs-metadata/check-links.py --path docs/ --check-x-toml-ref --json
```

**定期检查建议**：
- CI 中仅检查本地链接（快速、无网络依赖）：`check-links.py --path docs/`
- 提交前完整性检查可加 `--check-x-toml-ref`：`check-links.py --check-x-toml-ref`
- 外部链接检查可定期（每周/每月）手动运行 `--check-external` 或加入定时任务
- 缓存机制确保频繁运行不会对目标网站造成压力
- `--fix` 修复前建议先用 `--dry-run` 预览变更

---

## check-spec-consistency.py

检查指定 spec 目录或全部 spec 目录中三份文档（spec.md、tasks.md、checklist.md）的一致性：

- 需求 → 任务覆盖检查
- 场景 → 检查点覆盖检查
- 关键数据引用一致性检查
- 交叉引用有效性检查

```bash
# 扫描所有 spec 目录
python .agents/scripts/spec-planning/check-spec-consistency.py

# 检查指定 spec 目录
python .agents/scripts/spec-planning/check-spec-consistency.py --spec-dir .trae/specs/create-agents-md-and-config

# JSON 格式输出
python .agents/scripts/spec-planning/check-spec-consistency.py --json
```

---

## check-filename-convention.py

检查文件名是否符合命名规范：

- **语言要求**：文档、代码、配置文件均统一使用英文命名
- **允许字符**：字母、数字、连字符 `-`、下划线 `_`、点号 `.`
- **禁止**：空格、中文及其他非 ASCII 字符、连续连字符 `--`
- **保留名称**：Windows 系统保留名称（CON、PRN、AUX、NUL、COM1-9、LPT1-9）

此检查已集成到 pre-commit hook 和 CI 流程中。

```bash
# 检查项目所有文件
python .agents/scripts/docs-metadata/check-filename-convention.py

# 指定目录检查
python .agents/scripts/docs-metadata/check-filename-convention.py --directory docs/

# 尝试自动修复（仅对部分问题有效）
python .agents/scripts/docs-metadata/check-filename-convention.py --fix
```

---

## check-move.py

当 Markdown 文件需要移动到新目录时，自动调整文件内部的相对链接路径，确保移动后所有链接仍然有效。支持 `--update-refs` 选项同时更新其他文件中对源文件的引用。

```bash
# 预览变更（不实际修改）
python .agents/scripts/docs-metadata/check-move.py --dry-run docs/old.md docs/new/location.md

# 执行移动并调整链接
python .agents/scripts/docs-metadata/check-move.py docs/old.md docs/new/location.md

# 执行移动并同步更新其他文件中的引用
python .agents/scripts/docs-metadata/check-move.py --update-refs docs/old.md docs/new/location.md
```

---

## check-source-traceability.py

扫描含 TOML frontmatter 的 Markdown 文件，提取 `source` 溯源字段，建立"源文件→派生产物"反向索引。当源文档变更时，可快速定位受影响的派生产物，避免信息失同步。

- **审计模式（默认）**：列出所有 source 字段及其对应派生产物
- **影响分析模式**：给定变更的源文件，输出受影响的派生产物清单

```bash
# 审计模式：列出所有溯源关系
python .agents/scripts/knowledge-search/check-source-traceability.py

# 影响分析：查询源文件变更的受影响产物
python .agents/scripts/knowledge-search/check-source-traceability.py --affected README.md

# JSON 格式输出（便于 CI 集成）
python .agents/scripts/knowledge-search/check-source-traceability.py --json
python .agents/scripts/knowledge-search/check-source-traceability.py --affected README.md --json
```

---

## check-role-permissions.py

校验 `.agents/standards/roles/` 目录下角色文件的 TOML frontmatter 中 `tier` 字段与 `[permissions]` 权限声明完整性：

- **frontmatter 有效性**：所有角色文件必须包含有效的 TOML frontmatter
- **tier 字段合法性**：`tier` 值仅允许 `co-founder` 或 `standard`（未声明时默认 `standard`）
- **权限声明完整性**：当 `tier = "co-founder"` 时，`[permissions]` 表必须存在且包含 `view` 与 `manage` 字段

```bash
# 校验默认目录（.agents/standards/roles/）
python .agents/scripts/retro-methodology/check-role-permissions.py

# 指定扫描目录
python .agents/scripts/retro-methodology/check-role-permissions.py --path .agents/standards/roles/

# JSON 格式输出（便于 CI 集成）
python .agents/scripts/retro-methodology/check-role-permissions.py --json
```

---

## check-mermaid.py

扫描 Markdown 文件中的 Mermaid 代码块，检测并自动修复常见语法陷阱：

- **代码块内空行检测**：subgraph 之间、边定义与 style 之间的空行会导致解析中断（错误级）
- **裸中文 subgraph ID 检测**：含中文/全角字符的 subgraph ID 会导致渲染失败（错误级）
- **未加引号的中文节点检测**：含中文/特殊字符的节点文本应使用双引号包裹（警告级）
- **未加引号的中文边标签检测**：含中文/特殊字符的边标签应使用双引号包裹（警告级）
- **Markdown 列表触发模式检测**：节点文本中「数字+英文句点+空格」会触发列表解析错误（警告级）

自动修复（--fix）可处理空行、节点引号、边标签引号、数字点格式四类问题；裸中文 subgraph ID 需人工指定英文 ID 后修复。

默认 `check-mermaid.py` 执行严格全量扫描，任何错误都会返回非零退出码。CI 的 `repo-check.py all` 使用版本控制的历史基线，只阻断新增或同一指纹数量增加的错误；历史债务仍会汇总显示，不会自动修改基线。

```bash
# 仅检查（不修改文件）
python .agents/scripts/mermaid/check-mermaid.py

# 自动修复可安全修复的问题
python .agents/scripts/mermaid/check-mermaid.py --fix

# 预览修复效果（不写入文件）
python .agents/scripts/mermaid/check-mermaid.py --fix --dry-run

# 指定检查目录
python .agents/scripts/mermaid/check-mermaid.py --path docs/

# 排除指定目录
python .agents/scripts/mermaid/check-mermaid.py --exclude docs/templates

# 显式比较历史基线（不改变严格扫描默认行为）
python .agents/scripts/git-repo/repo-check.py mermaid --baseline .agents/scripts/data/mermaid-baseline.json

# 仅用于首次建档：从指定 Git 提交的已跟踪 Markdown 创建基线
python .agents/scripts/git-repo/repo-check.py mermaid --create-baseline .agents/scripts/data/mermaid-baseline.json --revision <commit>

# 显式缩减已修复的历史债务；新增问题不会写入基线
python .agents/scripts/git-repo/repo-check.py mermaid --prune-baseline .agents/scripts/data/mermaid-baseline.json
```

---

## check-root-hygiene.py

依据根目录 [AGENTS.md](../../../../AGENTS.md)「根目录准入规则」检查仓库根层，回答一个问题：根层有没有不该在这里的东西。只读，不修改任何文件。

- **未登记的入库条目**（`unregistered`）：已入库的根目录或根文件不在脚本白名单内
- **未忽略的未跟踪条目**（`untracked`）：既未入库、也未被 `.gitignore` 覆盖，可能被批量暂存误带入
- **空目录**（`empty-dir`）：根层目录下没有任何文件，也不含目录联接或符号链接

白名单写在脚本的 `REGISTERED_DIRS` / `REGISTERED_FILES` 中，每条注明登记处；`AGENTS.md` 两张根目录表里已登记的目录若漏进白名单，发现项会额外注明。被忽略的本机产物目录不计入前两类，只有「空目录」一项会把它们列出来。

默认严格模式：有发现即返回退出码 1。CI 的 `ci-check.ps1` 第 23 步以 `--warn-only` 接入，稳定运行一个周期后再决定是否升级为硬门禁。

```bash
# 严格模式：有发现即退出码 1
python .agents/scripts/git-repo/check-root-hygiene.py

# 只告警不阻断（CI 渐进模式）
python .agents/scripts/git-repo/check-root-hygiene.py --warn-only

# 机器可读输出
python .agents/scripts/git-repo/check-root-hygiene.py --json

# 指定仓库根（默认取本脚本所在仓库）
python .agents/scripts/git-repo/check-root-hygiene.py --path /path/to/repo
```

退出码：0 = 无发现或处于 `--warn-only`；1 = 严格模式下有发现；2 = 找不到仓库根或目标不是 git 仓库。

发现项的处理方式：未登记条目按 `AGENTS.md`「根目录准入规则」确定落点，确需留在根层的在白名单补一行并注明登记处；未忽略的未跟踪条目要么登记入库，要么加入 `.gitignore` 并注释用途。

---

## check-action-closure.py

基于可复用模式「洞察到行动的闭环（insight-to-action-closed-loop）」扫描复盘报告中的行动项，检查每个行动项是否具备可行动要素，并标记「假闭环」风险：

- **列表式行动项识别**：支持 `- **ACT-N**` 加粗 ID 与 `- [ ]` / `- [x]` checkbox 两种格式
- **缩进子属性解析**：自动解析行动项下缩进的「验收标准 / Owner / 状态 / 优先级」子项
- **可行动要素检查**：逐个检查优先级、Owner、验收标准、闭环状态四要素是否齐备
- **假闭环风险标记**：缺验收标准或未标注状态的行动项视为「无法验证闭环」的高风险项
- **双输出格式**：文本健康报告与 `--json` 结构化输出（便于 CI 集成）

### 参数说明

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `--path PATH` | Path | `docs/retrospective/reports/` | 指定目标文件或目录 |
| `--json` | flag | `false` | 以 JSON 格式输出结果（便于 CI 集成） |

### 使用示例

```bash
# 扫描默认报告目录
python .agents/scripts/retro-methodology/check-action-closure.py

# 检查单个复盘报告文件
python .agents/scripts/retro-methodology/check-action-closure.py --path playground/reports/mystx-milestone-retrospective-20260820/README.md

# 递归扫描指定目录
python .agents/scripts/retro-methodology/check-action-closure.py --path playground/reports/

# JSON 输出（便于 CI 集成）
python .agents/scripts/retro-methodology/check-action-closure.py --path playground/reports/ --json
```

**退出码约定**：`0` 全部要素齐备、无假闭环风险；`1` 存在要素缺失或假闭环风险；`2` 路径不存在或参数错误。

---

## 相关模式

- [工具链成熟度](../../../../docs/retrospective/patterns/methodology-patterns/tools-automation/toolchain-maturity.md)
- [共享库引力定律](../../../../docs/retrospective/patterns/methodology-patterns/tools-automation/shared-lib-gravity.md)
- [Dry-Run预览优先](../../../../docs/retrospective/patterns/methodology-patterns/tools-automation/dry-run-first.md)

---

**[返回索引](../../README.md)** | 下一章 → [生成与构建脚本](02-generate-build-scripts.md)
