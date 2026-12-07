---
type: Pattern
id: "cascade-update-prerequisite-check"
source: "本次改进建议执行任务的自我萃取；2026-07-19 扩展迁移场景支持（来源：retrospective-specweave-full-project-20260719 ACT-03）"
x-toml-ref: "../../../../.meta/toml/docs/retrospective/patterns/architecture-patterns/cascade-update-prerequisite-check.toml"
---
# 级联更新拓扑的前提检查（cascade-update-prerequisite-check）

## 模式类型
架构模式

## 成熟度
L1 实验性（与 `.meta/toml/` 镜像的 `maturity = "L1"`、`validation_count = 1` 对齐）。

**2026-12-07 口径更正**：本节原写「L2 已验证（…2026-07-19 扩展至目录/文件迁移场景）」，
与 toml 镜像的 `L1` 及 `architecture-patterns/README.md` 的「L1 实验性」矛盾。定为 L1 的依据：

- 迁移场景扩展（2026-07-19）源自 2026-07-15 事故的**事后归纳**，属单案例；
- 全仓检索 `migration-cascade-checklist-template`（本模式指定的强制配套清单）引用数为 **0**，
  说明该清单从未被实际执行过；
- 2026-12-07 的 11 域物理拆分（`1b2bba75e`，186 脚本 / 184 files）产生 22 处 workflow 引用失效，
  正是本模式第 86 行标为「高」严重度的第三类引用方（脚本硬编码路径，含 CI）。
  该次事故构成对本模式的一次**反证**，不计入 `validation_count`。

> **判据**：模式的成熟度取决于它是否被**执行**过并拦住过问题，而非它的判据是否写对了。
> 清单模板零引用时，模式 maturity 不得高于 L1。

## 适用场景
1. **模式入库场景**：新建模式文件入库至 pattern 体系前，检查目标目录是否具备级联更新的前提条件（README 索引存在性）。
2. **目录/文件迁移场景**：执行目录重命名、路径迁移、根路径调整等 refactor 前，检查三类引用方（md链接/x-toml-ref/脚本硬编码路径）是否已全量扫描，避免级联遗漏。

## 问题背景
- **原始场景**：入库模式文件时发现 code-patterns/ 和 architecture-patterns/ 目录无 README.md 索引文件，导致无法完成级联更新（索引同步）。
- **迁移场景（2026-07-19 新增）**：2026-07-15 文档根路径迁移（`docs/`→`.agents/docs/`）后，docgen.py stats 统计路径未同步更新，导致核心数据连续3天显示"模式0+"（实际493个存活），16步CI质量门未覆盖统计合理性，属于典型的"迁移级联遗漏"事故。详细复盘见[retrospective-specweave-full-project-20260719](../../reports/milestones/project-reports/retrospective-specweave-full-project-20260719/README.md)。

## 规则

**在执行级联更新拓扑前，先检查目标目录是否已有索引文件（README.md）。**

### 检查清单

| 目标目录 | 检查项 | 若缺失 | 处理方式 |
|---------|--------|--------|---------|
| methodology-patterns/ | README.md 是否存在？ | — | 直接级联更新 |
| code-patterns/ | README.md 是否存在？ | 需先创建索引文件 | 先创建 README.md，再级联更新 |
| architecture-patterns/ | README.md 是否存在？ | 需先创建索引文件 | 先创建 README.md，再级联更新 |

### 操作流程

```mermaid
flowchart LR
    A["新建模式文件"] --> B{"目标目录有 README?"}
    B -->|"是"| C["级联更新索引"]
    B -->|"否"| D["先创建目录 README"]
    D --> C
    C --> E["验证链接有效性"]
```

## 关键要点

1. **前提检查先于级联更新**：避免因索引文件缺失导致级联更新阻断
2. **目录 README 是级联更新的锚点**：无锚点则无法完成索引同步
3. **补全历史遗漏优先**：发现缺失立即补全，而非绕过

## 成功案例

| 任务 | 发现缺失 | 处理方式 | 结果 |
|------|---------|---------|------|
| 改进建议执行 - 模式入库 | code-patterns/、architecture-patterns/ 无 README | 先创建两个 README.md，再入库模式 | 级联更新完成，索引同步 |

## 反例警示

| 错误操作 | 后果 |
|---------|------|
| 不检查前提直接入库模式 | 索引无法同步，模式可发现性受限 |
| 发现缺失后绕过不补全 | 历史遗漏持续存在，后续入库继续受阻 |

## 与 cascade-update-topology 的关系

本模式是 `cascade-update-topology` 的前置检查模式，两者配合使用：

1. **cascade-update-prerequisite-check**：检查前提条件（目录 README 存在性）
2. **cascade-update-topology**：执行级联更新（按拓扑顺序更新索引）

---

## 扩展场景：目录/文件迁移

> 2026-07-19 新增。当执行目录重命名、路径迁移、根路径调整等 refactor 类操作时，"前提检查"的范围从"目录README存在性"扩展为"三类引用方全量扫描"。

### 三类引用方检查

迁移类操作必须在执行前完成以下三类引用方的 Grep 扫描：

| 引用方类型 | 扫描目标 | 遗漏后果 | 严重度 |
|-----------|---------|---------|--------|
| **Markdown 相对链接** | 所有 `[text](relative/path)` 跨目录引用 | 文档断链，导航失效 | 中 |
| **x-toml-ref 元数据** | frontmatter 中的 `x-toml-ref:` 字段 + `.meta/toml/` 下 TOML 文件 | TOML 双斜杠断裂错误，元数据丢失 | 中 |
| **脚本硬编码路径** | Python/Shell/PowerShell/CI 中的字符串路径构造 | 静默失效（返回0/空），污染正式档案，CI不报错 | **高** |

### 迁移清单模板

迁移类操作强制使用配套清单模板，确保不遗漏任何引用方：

**模板位置**：[migration-cascade-checklist-template.md](../../../../.agents/standards/templates/quality-governance/migration-cascade-checklist-template.md)

使用方式：
1. 迁移前：复制模板"迁移前"章节，执行三类引用方全量扫描，填写迁移影响清单
2. 迁移中：按模板"迁移中"步骤顺序执行（git mv → 修改引用方 → 删除空目录）
3. 迁移后：执行链接校验、单元测试、关键脚本冒烟测试三重验证

### 迁移场景反例（2026-07-15 事故）

| 错误操作 | 后果 | 本模式如何预防 |
|---------|------|---------------|
| 迁移 `docs/`→`.agents/docs/` 后只更新 Markdown 链接 | docgen.py 统计路径硬编码未更新，changelog连续3天显示"模式0+" | 三类引用方扫描强制包含脚本硬编码路径（第三类） |
| 路径不存在时函数静默返回0 | StatsSourceError防线缺失前，问题被掩盖 | 配套双防线机制（见 StatsSourceError + snapshot 环比校验） |
| 分三天逐步修复级联遗漏 | D1修md链接、D2修toml、D3修stats，返工成本高 | 迁移前全量扫描一次性闭环 |

### 迁移场景操作流程

```mermaid
flowchart TD
    A["计划目录/文件迁移"] --> B["使用迁移清单模板"]
    B --> C["第一类：Grep md链接"]
    B --> D["第二类：Grep x-toml-ref"]
    B --> E["第三类：Grep 脚本硬编码路径<br/>（含CI工作流）"]
    C --> F["填写迁移影响清单"]
    D --> F
    E --> F
    F --> G["git mv 执行迁移"]
    G --> H["按清单逐一修改三类引用方"]
    H --> I["check-links 链接校验"]
    I --> J["pytest 单元测试回归"]
    J --> K["关键脚本冒烟测试"]
    K --> L{"全部通过?"}
    L -->|"是"| M["提交（引用本清单模板）"]
    L -->|"否"| H
```

**使用顺序**：先执行前提检查，再执行级联更新拓扑。

---

## 扩展场景：把引用面扫描门禁化（2026-12-07 新增）

> 2026-07-19 版本要求迁移前「按清单执行三类引用方扫描」。2026-12-07 的 11 域拆分证明：
> **靠人按清单执行会漏，且漏了没有任何信号**。同一批迁移连续三次在三个引用面上漂移
> （tests 11 处 → test-refs 3 处存量 → workflow 22 处），每次都是事后才发现。
> 本节把「清单式扫描」升级为「常驻门禁」，判据与执行层实例一并固化。

### 核心判据：解析结果必须真实存在

不要写「路径必须带域目录段」这类**随约定漂移**的规则，写**不随约定漂移的不变式**：

| 判据形态 | 是否可依赖 | 原因 |
|---------|-----------|------|
| 「路径必须包含 `<域>/` 段」 | ❌ | 约定一改就全红；且对域外目标（子模块内模块、知识库脚本）必然误判 |
| **「静态解析出的目标路径必须存在」** | ✅ | 与目录约定无关；目标迁到哪都能被检出 |

### 引用面是四段，不是三类

物理迁移必然同时移动四段引用面，缺一即漂移。**任一段无门禁覆盖，就等于该段迟早漂移**：

| 引用面 | 曾由谁覆盖 | 2026-12-07 状态 |
|-------|-----------|----------------|
| 代码内路径表达式 | 无（靠人工） | 拆分提交内已同步 +1 层 |
| Markdown 链接 | `check-links.py` | `9e4a37a72` 补 2 处 |
| 测试脚本路径 | **无** → GATE-TSR | `4059ca154` 补 11 处 |
| **CI workflow** | **无** → GATE-WFR | `05c332381` 补 22 处 |

### 执行层实例（可直接复用）

| 门禁 | 扫描范围 | 实现 |
|-----|---------|------|
| **GATE-TSR** | `tests/**/*.py` 内指向脚本的路径拼接表达式 | `lib/checks/test_script_refs.py` |
| **GATE-WFR** | `.github/workflows/*.yml` 内 `python <脚本>` / `-m py_compile` / `-m pytest <路径>` | `lib/checks/workflow_refs.py` |

两者均注册在 `git-repo/repo-check.py`（`test-refs` / `workflow-refs` 子命令，已进 `CHECKS_CI_ORDER`）。

### 零误报优先：门禁只判能确定解析结果的表达式

**误报比漏报致命**——`filename` 门禁曾因扫工作树误报 42447 条（未跟踪的 `docs/_build`
Sphinx 产物等），门禁一旦误报就会被整体忽略，此后连真问题一起放过。已实证的排除项：

- `-m pip ".[dev]"`（包路径）、`-m sphinx _build/html`（构建产物目录）——非文件形态；
- **heredoc 正文与 `echo`/`printf`/`cat` 的引号内文本**——`pbl-consistency-audit.yml`
  的失败提示用 `cat <<'EOF'` 内嵌「本地复跑：`python scripts/audit_consistency.py`」，
  按行正则会误报；只剥引号段，`echo "x" && python gone.py` 仍须检出；
- 容器内绝对路径（`devcontainer-variants.yml` 的 `/examples/...`）；
- 无法静态解析的 `${{ }}` 表达式——猜错就是误报；
- **未初始化的子模块挂载点**——CI 的 `actions/checkout` 未开 `submodules`，`projects/` 下
  目标必然不存在，属环境缺失而非引用断裂；判据＝挂载点下无 `.git`。
  已知局限：嵌套子模块（`xuanspace/libs/mystx`）声明在子模块自己的 `.gitmodules`，根仓读不到。

### 修复策略：保留 `working-directory`，只补脚本名的域段

同 step 内常有 `2>stats-anomaly.txt`、`--output *.json` 与后续 artifact 上传路径
（`daily-stats-update.yml` 的失败分支就按 `.agents/scripts/stats-anomaly.txt` 读回）。
**改 `working-directory` 会连带漂移这些相对路径**；只把脚本名补成带域段的相对路径，
改动面最小且不牵连产物路径。

### 门禁化后的双向实证要求

新增此类门禁必须同时满足：

1. **对修后工作树 0 失效**（否则门禁自己是红的）；
2. **对修前内容（存在性按真实仓库根判定）恰好等于已知失效数**——GATE-WFR 对 HEAD 内容
   恰好 22 处，且每条 hint 都指向同名脚本的真实位置。缺第 2 条则无法区分「门禁有效」与
   「门禁恒空转」。

### 反模式（均来自本次实测）

| 反模式 | 表现 | 后果 |
|-------|------|------|
| **清单零引用仍标高成熟度** | 模板存在但全仓 0 处引用，md 却写「L2 已验证」 | 决策者误信该模式可直接依赖；下一次迁移照旧漂移 |
| **只在迁移当时扫一次** | 判据写对了但没有常驻门禁 | 后续每次迁移都重犯；本次三次漂移同源 |
| **判据绑当前目录约定** | 规则写「必须带域段」 | 约定一改全红；域外目标必然误判 |
| **门禁扫工作树而非已跟踪文件** | `rglob` 全扫 | 误报未跟踪产物，门禁被整体忽略 |
| **只做正向验证** | 只验「修后 0 失效」 | 无法排除门禁恒返回空（退化） |

### 迁移清单模板的零引用自检

`migration-cascade-checklist-template.md` 是本模式指定的强制配套清单，但它与被删掉的脚本
一样会**静默失效**——失效时没有任何信号。执行迁移前先自检：

```bash
grep -rl "migration-cascade-checklist-template" docs/ .agents/ .meta/
```

命中数为 0（仅模板自身）即说明该清单从未被实际使用，此时不得声称「已按清单执行」，
也不得据此提升本模式成熟度。