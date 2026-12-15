# 新技能登记操作指南（Runbook）

> 定位：这是**可执行清单**，不是格式模板。四个登记面的逐字格式见 [registration-surfaces.md](registration-surfaces.md)；判定口径与边界见 [SKILL.md](../SKILL.md)。
> 所有命令以仓库根为工作目录，`python` 指 Python 3.14+。

## 0. 先判定轨道（决定要做几步）

看 `SKILL.md` 的 frontmatter：

| 判据 | 轨道 | 要求 |
|---|---|---|
| 有 `origin: mirror` | **镜像轨** | 只需 README 一行 + `source` 溯源 |
| 其它（含没有 `origin`） | **原生轨** | 四面全量 |

> ⚠️ **不要用 `source` 判轨**。原生技能按派生产物溯源规则**同样必须**带 `source`；拿 `source` 当镜像判据，会把原生技能误判成镜像，进而把本该阻断的漏登记藏进镜像噪音里（2026-12-15 实测藏住 6 个）。

## 1. 原生轨：四步

| 步 | 改哪里 | 关键动作 |
|---|---|---|
| ① | `.agents/skills/README.md` 对应分类表 | 加一行；**同步表头 `（N个）`** |
| ② | `.agents/contract/capability-registry/02-skills.md` 同名分类 | 加一行；**同步表头 `（N个）`** |
| ③ | `.meta/toml/.agents/skills/<name>/SKILL.toml` | 五字段：`id` / `title` / `category=skills/<name>` / `date` / `version`（两段式，如 `1.0`） |
| ④ | `.agents/skills/CHANGELOG.md` 顶部 | 新增 `- **vX.Y** (日期): …`，**条目正文必须出现技能名** |

两处表行的列数不同：README 是 5 列（名称/类型/功能描述/核心触发词/路径），registry 也是 5 列（名称/触发词/方案数/版本/路径）。**两面独立写，不要互相复制**——触发词与描述口径不同。

## 2. 镜像轨：一步 + 一条约束

| 步 | 改哪里 | 关键动作 |
|---|---|---|
| ① | `.agents/skills/README.md` 任一分类表（含镜像家族表、补充索引用表） | 加一行即可 |
| 约束 | `SKILL.md` frontmatter | 必须有 `source`（镜像唯一可追溯凭据） |

镜像轨**不建** `02-skills.md` 行，**不建** TOML 镜像，CHANGELOG 以家族级条目承载（不逐名要求）。

## 3. 一条命令看结果

```bash
python -X utf8 .agents/scripts/retro-methodology/check-skill-registration.py
```

九项指标按来源分栏，**不要合并成一个「通过」**：

| 指标 | 含义 | 归零条件 |
|---|---|---|
| `count_drift` | 表头声明数 ≠ 表体行数 | 同步 `（N个）` |
| `cross_surface` | 同名分类两面名称集合差 | 两面补同一批行 |
| `unregistered_native` | 原生技能缺任一面行 | 第 1 节 ①② |
| `mirror_unindexed` | 镜像未进 README 表 | 第 2 节 ① |
| `mirror_missing_source` | `origin: mirror` 但无 `source` | 补 `source` |
| `toml_missing_native` | 原生缺 TOML 镜像 | 第 1 节 ③ |
| `toml_drift` | TOML 字段不符（`category`/`title`/`x-toml-ref`） | 按报错改字段 |
| `orphan_mirror` | 有 TOML 但两面缺行 | 补行或删 TOML |
| `changelog_missing` | 原生技能无专名条目 | 第 1 节 ④ |

退出码：`0` 全清 / `1` 仅漏登记 / `2` 含计数、镜像溯源或 TOML 漂移 / `3` 参数或环境错误。

## 4. 常见失败 → 定位 → 修法

| 现象 | 先查什么 | 修法 |
|---|---|---|
| 明明加了行仍报 `unregistered_native` | 「加了行」是否加在**另一面**；技能名是否与目录名**逐字一致** | 两面同补；名称以目录名为准 |
| 只报 `cross_surface` 不报缺行 | 某分类只存在于一面 | 补另一面同名分类 |
| `toml_drift` 说 `category` 不对 | 写成 `skill/<name>` 或带前缀 | 必须 `skills/<name>` |
| `toml_drift` 说 `title` 为空 | TOML 缺 `title` | 填 `SKILL.md` 的 `title` |
| `changelog_missing` 清了又出现 | 条目里只有版本号、没写技能名 | 在条目正文点出技能名 |
| 中文名技能（如 `天眼一下`）永远匹配不上 | 名称解析器是否剥掉了 CJK | 已在 2026-12-15 修复；如复现，跑 `node .agents/skills/skill-registry-count-drift-audit/scripts/audit_surface_counts.js --self-test` 看 `CJK 技能名不被剥掉` 用例 |
| `orphan_mirror` 指向一个已废弃技能 | 目录已删但 TOML 残留 | 删 `SKILL.toml`，或补回两面行 |

## 5. 批量场景（镜像家族整表）

镜像批量入库（如 Trae builtin 一次性 85 个）时，**不要手写八十多行**：

1. 在 README 建一节 `### <家族名>补充索引（N个）`，表头 5 列；
2. 行内容从各 `SKILL.md` 的 frontmatter 生成（名称/描述/触发词/路径），**不臆造描述**；
3. 生成器必须**幂等**：重跑时先摘掉本节旧表再重建，否则会把已入表的项再算一遍；
4. 重跑后核对表头计数 = 行数，再跑第 3 节命令。

> 触类坑：生成表格时 frontmatter 里的 `\"` 转义要还原，否则触发词会带反斜杠；解析或生成涉及中文名时确认 CJK 不被剥离。

## 6. 并行会话纪律

- 登记面是**共享写面**：动手前先 `git status --short .agents/skills`，凡人已改同一文件就先读现盘、按差异只补自己缺的行，**不重写整份文件**；
- 只提交自己那一束（显式文件清单，禁 `git add .`）；
- 发现别人的在途未登记技能（如 `unregistered_native` 里出现不是自己加的目录），**如实报告，不代改**。

## 7. 提交前自检

- [ ] 轨道判定正确（按 `origin`，不按 `source`）
- [ ] 原生：四面齐 + 两处表头计数已同步
- [ ] 镜像：README 有行 + `source` 存在
- [ ] `check-skill-registration.py` 九项全 0，退出码 0
- [ ] `check-skill-quality.py --path <skill> --score` → 100
- [ ] `check-links.py --path <skill> --check-frontmatter-paths` → 0 断链
- [ ] CHANGELOG 条目含技能名与新版本号
- [ ] 未动他人文件；`git status` 只剩本任务清单
