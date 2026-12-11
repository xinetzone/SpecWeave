---
id: "retro-20261210-orca-okf-and-gate-defect-a0"
title: "A-0 前置统计：调用点与影响面"
scope: "task"
type: "a0-callpoint-audit"
source: "seven-concepts-cmd 场景1 里程碑复盘行动项 A-0 的执行结果；取证脚本落 临时取证目录（未入库）"
related_patterns: []
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/2026-12-10-orca-okf-and-gate-defect/a0-callpoint-audit.toml"
---

# A-0 前置统计：调用点与影响面

> **职责**：统计 `extract_all_yaml_fields` 的调用点与各自影响文件数。
> **为什么阻塞 A-1/A-2**：改共享库函数会影响所有调用方；未统计就改 = 盲改。
> **本次结论**：**影响面远超复盘时的估计**——原以为只有 `check-frontmatter.py` 一个调用方，实测 **9 个直接调用文件** + **23 个间接下游文件**，其中含 3 个加密/备份/完整性模块。
> **状态**：只读统计，**未修改任何文件**。

## 一、计数边界声明

| 项 | 口径 |
|----|------|
| 扫描范围 | `git ls-files`（受跟踪）+ `本地技能区/`（本地 skill 区） |
| 排除 | `<私域根目录>/`（gitignore、体量大、非门禁调用方）、`<临时目录>` |
| 匹配方式 | 字面量 `extract_all_yaml_fields`（含定义、import、调用、文档提及） |
| 候选文件 | 20693 个（tracked 19245 + `本地技能区` 追加 1448） |
| 命中 | 32 行，分布在 12 个文件 |

> ⚠️ **首次全仓搜索漏了 `.agents/scripts/`**——ripgrep 默认跳过隐藏目录。这与复盘洞察中「任何计数必须声明边界」是同一条纪律的又一次实证。

### md 文件数（受跟踪口径）

| 目录 | 受跟踪 .md | 备注 |
|------|-----------|------|
| `docs/` | 4642 | 磁盘实测 4818，差 176 为未跟踪/被忽略 |
| `.trae/` | 2714 | — |
| `.agents/` | 1540 | 磁盘实测 1605 |
| `apps/` | 482 | 磁盘实测 7715（含未跟踪与子项目产物） |
| `projects/` | 258 | 子模块 |
| `vendor/` | 6 | 子模块 |
| `本地技能区/` | 0（未跟踪） | 本地 skill 区 |

> **磁盘口径不可用于本统计**：`projects/`（子模块）遍历超时；Python 子进程里的 `find` 解析到 Windows `find.exe`（返回空）。故统一采用 `git ls-files` 口径。

## 二、定义位置

| 文件:行号 | 签名 |
|-----------|------|
| `.agents/scripts/lib/frontmatter.py:374` | `def extract_all_yaml_fields(frontmatter_text: str) -> dict[str, str \| list[str]]` |

**缺陷点**（复盘 F-021 已登记）：`:401` `key = line[:colon_pos].strip()` —— 缩进被 strip，嵌套键覆盖顶层键。

## 三、直接调用点清单（9 个文件）

### 3.1 import（8 处）

| 文件:行号 | 上下文 |
|-----------|--------|
| `.agents/scripts/docs-metadata/check-frontmatter.py:39` | 与 `parse_yaml_frontmatter` / `extract_yaml_field` 同批 |
| `.agents/scripts/docs-metadata/check-metadata-layering.py:38` | — |
| `.agents/scripts/docs-metadata/fix-x-toml-ref.py:41` | — |
| `.agents/scripts/lib/check_spec_adoption/check_frontmatter.py:8` | — |
| `.agents/scripts/lib/metadata_audit/scanner.py:9` | — |
| `.agents/scripts/spec-planning/suggest-spec-updates.py:37` | — |
| `.agents/scripts/tests/governance/test_audit_metadata_ecosystem.py:163,176` | 单测（2 处） |

### 3.2 call（19 处）

| 文件:行号 | 语义 | 类别 |
|-----------|------|------|
| `check-frontmatter.py:87` | `fields = extract_all_yaml_fields(fm_text)` | 门禁 |
| `check-metadata-layering.py:121` | 同上 | 门禁 |
| `fix-x-toml-ref.py:236` | `fm_fields = ...` | ⚠️ **写入类**（`:197` toml、`:310` md `write_text`） |
| `lib/check_spec_adoption/check_frontmatter.py:22` | 同上 | 库 |
| **`lib/frontmatter.py:545`** | `yaml_meta = extract_all_yaml_fields(yaml_text)` | ⚠️ **库内自调用**（复盘未登记） |
| `lib/metadata_audit/scanner.py:37` | 同上 | 库 |
| `suggest-spec-updates.py:99` | 同上 | 规划 |
| `tests/frontmatter/test_frontmatter_unified.py:29,35,41,48,53,58,63,69,75,82` | 10 处单测断言 | 单测 |
| `tests/governance/test_audit_metadata_ecosystem.py:164,177` | 2 处单测断言 | 单测 |

## 四、⚠️ 库内自调用：影响面的关键放大器

`lib/frontmatter.py:545` 位于 `split_frontmatter_and_content()` 内（`:519` 定义），而后者是 `parse_frontmatter_unified()` 的底层。

**含义**：A-1 改的不只是门禁，而是**所有走统一解析入口的模块**。

### 4.1 间接下游（23 个非测试文件）

| 下游文件 | 用的入口 | 风险标注 |
|---------|---------|---------|
| `lib/knowledge/knowledge_crypto.py` | `split_frontmatter_and_content` | 🔴 **加密** |
| `lib/knowledge/knowledge_backup.py` | `split_frontmatter_and_content` | 🔴 **备份** |
| `lib/knowledge/knowledge_security.py` | `split_frontmatter_and_content` | 🔴 **完整性校验** |
| `lib/knowledge/knowledge_search.py` | 两者都用 | — |
| `lib/docs_as_product/discovery.py` | `split_frontmatter_and_content` | — |
| `.agents/skills/load-flexloop-skills/scripts/parser.py` | `split_frontmatter_and_content` | — |
| `本地技能区中的 load-flexloop-skills/scripts/parser.py` | `split_frontmatter_and_content` | 两侧镜像 |
| `docs-metadata/add-frontmatter.py` | `parse_frontmatter_unified` | ⚠️ 写入类 |
| `docs-metadata/docgen.py` | `parse_frontmatter_unified` | ⚠️ 写入类 |
| `docs-metadata/generate-categories.py` | `parse_frontmatter_unified` | ⚠️ 写入类 |
| `docs-metadata/generate-readme.py` | `parse_frontmatter_unified` | ⚠️ 写入类 |
| `docs-metadata/migrate-frontmatter.py` | `parse_frontmatter_unified` | ⚠️ 写入类 |
| `knowledge-search/generate-knowledge-index.py` | `parse_frontmatter_unified` | ⚠️ 写入类 |
| `lib/migrate_frontmatter/converter.py` | `parse_frontmatter_unified` | ⚠️ 写入类 |
| `docs/knowledge/_meta/scripts/generate_index.py` | `parse_frontmatter_unified` | ⚠️ 写入类（索引每次覆写） |
| `docs-metadata/analyze_missing_sources.py` | `parse_frontmatter_unified` | — |
| `docs-metadata/check-links.py` | `parse_frontmatter_unified` | — |
| `lib/check_pattern_quality/checker.py` | `parse_frontmatter_unified` | — |
| `lib/checks/roles.py` | `parse_frontmatter_unified` | — |
| `lib/migrate_frontmatter/__init__.py` | `parse_frontmatter_unified` | — |
| `lib/pattern_maturity/scanner.py` | `parse_frontmatter_unified` | — |
| `lib/spec_tool/metadata_checker.py` | `parse_frontmatter_unified` | — |
| `spec-planning/check-spec-duplication.py` | `parse_frontmatter_unified` | — |

### 4.2 🔴 最高风险：加密字段集会被改变

`knowledge_crypto.py:32` 的敏感字段清单：

```python
DEFAULT_SENSITIVE_FIELDS = {"author", "source", "source_url", "x-toml-ref"}
PLAINTEXT_METADATA_FIELDS = {"security_level", "knowledge_type", "integrity", "category", "tags", "id", "title"}
```

`:279` 按 `field in DEFAULT_SENSITIVE_FIELDS` 决定**哪些字段加密**。

**风险链条**：若 A-1 让解析器不再产出嵌套 `source` 键，则 `metadata` 字典的键集变化 → 加密/解密时遍历的字段集变化 → **已加密的 `internal` 级条目可能解密后字段缺失，或本该加密的字段落到明文**。

**结论**：A-1 **不能只按门禁影响面评估**。加密链路必须单独回归验证。

## 五、各调用方的扫描范围

| 调用方 | `--dir` 定义 | 默认范围 | 受跟踪 .md 数 |
|--------|-------------|---------|--------------|
| `check-frontmatter.py` | `:195` 无 default（必填） | 由调用方指定；文档示例 `--dir docs/` | docs 4642 |
| `check-metadata-layering.py` | `:197` 无 default | 同上 | docs 4642 |
| `fix-x-toml-ref.py` | `:326` 无 default | 示例 `--dir docs/knowledge/` | 子集 |
| `suggest-spec-updates.py` | 未用 `--dir` | `.trae/specs/` | 2714（`.trae` 全量） |
| `lib/metadata_audit/scanner.py` | 无 CLI | 由调用方传 `project_root` | 取决于调用方 |
| `lib/check_spec_adoption/check_frontmatter.py` | 无 CLI | 由调用方传 `fm_text` | 取决于调用方 |

**门禁扫描实现**（`lib/markdown_checker.py` 的 `resolve_target_files`）：

```python
md_files = sorted(target_dir.rglob("*.md"))
```

- `rglob` **不排除隐藏目录** ⇒ 复盘中 `<私域输出目录>` 报 492 而 `find -not -path "*/.*"` 报 491 的差异来源；
- 无 `--dir`/`--file` 时 `sys.exit(1)`，不存在「默认全仓扫描」。

## 六、A-2 真因复核（修正复盘结论）

### 6.1 `has_source` 是双条件

`check-frontmatter.py:113` 原文：

```python
has_source = 'source' in fields or bool(re.search(r'^source\s*:', fm_text, re.MULTILINE))
```

| 条件 | 行为 |
|------|------|
| `'source' in fields` | 来自被污染的 `fields` ⇒ **嵌套 `source` 也会命中** |
| `re.search(r'^source\s*:')` | 行首锚定 ⇒ 不认嵌套，但**也不认 `sources`（复数）** |

### 6.2 模拟验证

| 样本 | `fields` 键 | `'source' in fields` | `^source\s*:` | `has_source` |
|------|------------|---------------------|--------------|-------------|
| 顶层 `sources:` + 嵌套 `source:` | `['- title','- url','id','source','title']` | True | False | **True**（靠条件1） |
| 顶层 `sources:`（无嵌套 source） | `['- url','id','title']` | False | False | **False** ← 误报来源 |

> **修正点**：复盘时我把 A-2 归为「纯口径不匹配」。实测表明它**同时是解析缺陷的下游受害者**——`has_source` 之所以写成双条件，正是为了兜住 `fields` 不可靠。**A-1 修好后，条件1 的兜底作用消失，A-2 的修法需重新设计。**

### 6.3 docs 下 112 条告警的口径分解

| 类别 | 数量 | 判定 |
|------|------|------|
| 顶层有 `source`（单数） | 0 | — |
| 顶层仅 `sources`（复数） | **73** | 口径不匹配（OKF 0.2 范式字段） |
| 仅嵌套 `source` | 0 | — |
| 两者都无 | **39** | 需逐条判（样本为 `docs/knowledge/_meta/tags/*.md`） |

样本（顶层仅 `sources`）：`docs/knowledge/ai/ai-education/openmaic/concepts/00-project-overview.md` 等。
样本（都无）：`docs/knowledge/_meta/tags/01-0-9.md` 等——`_meta/` 是脚本每次覆写的可再生产物，是否要求 `source` 需单独定口径。

## 七、现有单测覆盖

| 测试文件 | 覆盖对象 | 命中数 |
|---------|---------|-------|
| `tests/frontmatter/test_frontmatter_unified.py` | `extract_all_yaml_fields` | 10 |
| `tests/governance/test_audit_metadata_ecosystem.py` | `extract_all_yaml_fields` | 4 |
| `tests/frontmatter/migrate/test_convert_file.py` | `parse_frontmatter_unified` | 1 |
| `tests/frontmatter/test_knowledge_frontmatter_delimiter.py` | `parse_frontmatter_unified` | 1 |
| `tests/specs/test_spec_tool_metadata_checker.py` | `parse_frontmatter_unified` | 1 |

### 7.1 ⚠️ 无任何嵌套/缩进行为断言

`TestExtractAllYamlFields` 的 10 个用例（`:27`~`:82`）覆盖：双引号、单引号、无引号标量、行内列表、单引号列表、空列表、中文与特殊字符、注释忽略、空行跳过、混合格式。

**没有一个用例断言「嵌套键不得覆盖顶层键」**。`test_audit_metadata_ecosystem.py` 的 `test_nested_file`（`:82`）/ `test_deeply_nested`（`:85`）指的是**目录嵌套**，不是 YAML 层级嵌套。

**结论**：A-1 的验收标准「现有单测不回归」**不足以证明修复正确**——现有单测根本不覆盖这个行为。必须新增断言（复盘 A-1 已写「预防措施：补单测」，此处确认其必要性）。

## 八、A-0 验收

| 验收标准 | 结果 |
|---------|------|
| 输出调用点清单（文件:行号） | ✅ 9 个直接调用文件 / 27 处命中（1 定义 + 8 import + 19 call 减单测重复） |
| 每个调用方扫描的文件数 | ✅ 见第五节，含边界声明 |
| 清单可被第三方复核 | ✅ 取证脚本属于未入库的临时证据（5 个 .py），全部实跑 |

## 九、对 A-1/A-2/A-3 的影响

| 行动项 | 复盘时的假设 | A-0 实测后 |
|--------|------------|-----------|
| **A-1** 修缩进层级过滤 | 单文件单函数，影响 `check-frontmatter.py` | ⚠️ **影响 9 个直接调用方 + 23 个间接下游**；其中 3 个加密/备份/完整性模块；现有单测不覆盖该行为 |
| **A-2** 修 source 单复数 | 单行判定，与 A-1 独立 | ⚠️ **依赖 A-1**：条件1 的兜底作用在 A-1 后消失，修法需重新设计；`_meta/tags/` 的 39 条需单独定口径 |
| **A-3** 评估回归影响面 | 在干净克隆上比对修复前后告警 | ⚠️ **须扩到加密链路**：门禁告警差异不足以覆盖 `knowledge_crypto` 的字段集变化 |

### 建议的执行顺序（本次统计得出，非用户排期）

1. **先补单测**（A-1 的预防措施前置）：为 `extract_all_yaml_fields` 补「嵌套键不覆盖顶层键」断言，并记录**当前行为**作为基线；
2. **再评估加密链路**：确认 `knowledge_crypto` 的 `DEFAULT_SENSITIVE_FIELDS` 在解析行为变化后是否仍覆盖全部应加密字段；
3. **A-1 与 A-2 合并设计**：A-2 的双条件兜底是 A-1 缺陷的补偿，两处应一起改，否则中间态会同时产生误报与漏报；
4. **A-3 扩到三类基线**：门禁告警计数 + 加密往返测试 + 统一解析入口的下游输出比对。

## 十、未覆盖边界

- 未实测 `knowledge_crypto` 的加密往返（只读了字段选择逻辑源码，未运行）；
- 未统计 `apps/`、`projects/`、`vendor/` 子模块内部是否另有 `extract_all_yaml_fields` 的独立实现（`git ls-files` 覆盖受跟踪文件，但子模块工作树未提交内容不在内）；
- 未跑 `check-metadata-layering.py` 与 `suggest-spec-updates.py` 的实际输出，只读了调用点与扫描范围定义；
- 磁盘口径的 md 计数在 `projects/` 超时、`find` 解析失败，故全部采用受跟踪口径——若门禁实际跑在含未跟踪文件的磁盘上，影响面会更大。
