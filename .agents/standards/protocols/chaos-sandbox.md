---
id: "chaos-sandbox"
title: "操练场（.chaos）使用协议"
source: "AGENTS.md#本地非版本控制工作区"
x-toml-ref: "../../../.meta/toml/.agents/standards/protocols/chaos-sandbox.toml"
---

# 操练场（.chaos）使用协议

`.chaos/` 是仓库根级、完全不入库、长期保留的低摩擦实验区。进入这里不需要元数据、评审与测试；但产出必须守住「单向依赖」边界，成熟后按出口升级到受治理区域。**私域文档类产出（分析报告、洞察、知识包、教程）是例外：默认就落在这里的 `out/<主题>/`，不外迁**——它们不需要元数据与评审，也不该进公开文档区（见 §4.1）。

## 1. 定位：它解决什么问题

试错有成本，治理也有成本。任何进入 `apps/`、`projects/`、`vendor/`、`docs/` 的产物都要付元数据、测试、引用稳定性与评审成本，而多数实验会在几小时内被丢弃。缺少低摩擦区时，实验只有两条路：污染受治理区，或塞进 `.temp/` 被保留期清掉（长期实验被误删）。

`.chaos/` 是第三条路：**长期存在、零治理义务、不入库**。

| 目录 | 定位 | 版本控制 | 生命周期 | 典型内容 |
|---|---|---|---|---|
| `.temp/` | 任务中间产物 | 忽略 | 3/7/14 天保留期，自动清理 | 备份、导出、截图、短命脚本 |
| `.chaos/` | 开发操练场 | 完全忽略 | 长期保留，不自动清理 | 三方库浅克隆、一次性脚本、临时环境、实验产物 |
| `external/` | 外部参考库 | 忽略 | 手动管理 | 只读参考资料 |
| `playground/` | 个人 demo 与存量私域资产 | 忽略 | 手动管理 | huncheng-lab 原型、life KB、生成类媒体；**新建私域文档类产出不再落此**，改落 `.chaos/out/<主题>/` |
| `vendor/` | 受治理的三方依赖 | 子模块 gitlink | 元数据登记 | 固定版本依赖 |

### 为什么它不是第五个顶层区域

顶层区域（`.agents/`、`apps/`、`projects/`、`vendor/`）的共同前提是**目录本身入库**，因此可以在目录内放 `AGENTS.md` 作为入口契约。`.chaos/` 被 `.gitignore` 完全忽略，库内无法承载任何契约文件——写进去的 `AGENTS.md` 只存在于本机，克隆后即丢失，反而制造「规范存在但不可达」的幻觉。

因此本协议是 `.chaos/` 的**唯一权威契约**（版本化、可评审），根 `AGENTS.md` 的启动协议只保留一个路由分支。目录内的 `README.md`/`AGENTS.md` 仅为本机指引存根，内容以本协议为准。

## 2. 硬约束（四条）

| # | 约束 | 含义 | 验证方式 |
|---|---|---|---|
| 1 | 零入库 | `.chaos/` 下任何文件不得进入 git 索引 | `git ls-files .chaos` 为空；`repo-check.py gitignore` 已把 `.chaos/` 纳入临时依赖路径 |
| 2 | 单向依赖（存量冻结） | **新增**受跟踪代码与文档不得 import、引用、读取 `.chaos` 路径；`.chaos` 内的实验可以反向引用仓库内代码与已安装包。既有引用按技术债登记（见 §6 存量清单），不因本协议而自动失效 | 变更 diff 中不出现 `.chaos`；`git grep -n "\.chaos" -- apps projects` 的命中应与存量清单一致 |
| 3 | 不作信源 | `docs/`、`.agents/`、`.trae/specs/` 不得以 `.chaos` 内路径作为资料出处 | 信源稳定性门 GATE-SPS |
| 4 | 不接子模块 | 需要固定版本的三方仓库走 `vendor/`（submodule + `vendor/VERSION.md`）；`.chaos/libs/` 只做浅克隆试用 | `.gitmodules` 中无操练场条目；`repo-check.py vendor --deep` |

> **约束 4 的由来（2026-08-06 事件）**：`.chaos/libs/` 曾长期承载 OKF 相关三方仓库的完整克隆，最终因边界违规整体迁移为 `vendor/` 子模块。教训是——**操练场可以「用」三方库，但不能「拥有」三方库**。

## 3. 判断：该不该用它

逐问确认，任一命中即适合放进 `.chaos/`：

1. 预计寿命不确定，可能超过 `.temp/` 的 14 天保留期？
2. 需要装一堆依赖、建临时虚拟环境，或克隆整仓源码？
3. 产物是大体积素材（模型、镜像、音视频、数据集），不适合进库？
4. 只是一次性验证：跑个 demo、试个 API、比几个库的手感？
5. 还不确定最终归属哪个区域，需要先跑通再决定？

反过来，以下情形**不该**用它：要给别人用、要进 CI、要在文档里被引用、要固定依赖版本——这四类直接去对应受治理区。

## 4. 目录结构（软约定）

```
.chaos/
├── README.md      本机说明存根（不入库）
├── AGENTS.md      本机入口存根，指向本协议（不入库）
├── libs/          三方源码浅克隆，只读试用
├── scratch/       一次性脚本，按 YYYYMMDD-<topic>/ 或 task-<id>/ 组织
│   └── old/       旧工作区整包迁入的待分流入口（见 §4.2）
├── envs/          临时虚拟环境、node_modules 等可重建依赖
└── out/           实验产物 + 私域交付物：截图、日志、数据、导出件、分析报告、知识包（按 <主题>/ 分目录）
```

四个桶的命名与保留期**不强制校验**，因为操练场的价值在零仪式感：强制命名与保留期会把它退化成第二个 `.temp/`，实验又会回流到受治理区。

但必须分桶：`libs/`（大体积、可重新克隆）与 `scratch/`（自己写的代码）混放时，清理时无法区分「可删的下载物」与「要保留的思路」。这是唯一一条硬性建议。

### 4.1 私域文档产出的落点（2026-11-30 起）

私域内容（内部会议、商业培训、含隐私或商业秘密）的**文档类产出**——分析报告、洞察、OKF 知识包、教程——一律落 `out/<主题>/`，不落 `playground/`：

| 项 | 约定 |
|---|---|
| 落点 | `.chaos/out/<主题>/`，一个主题一个目录；同主题的多次分析放同一目录，用文件名区分日期（`insight-report-20261130.md`） |
| 不外迁 | 这类产出不需要按 §5 升级。`docs/` 是公开区、进不去；`playground/` 只余 huncheng-lab demo、life KB 与生成类媒体，也不是它的归宿 |
| 命名 | 目录名与文件名一律 ASCII 英文 slug（`ai-workshop-design-review-wiki/`），中文只出现在 frontmatter `title` 与正文。理由：路径要跨平台命令行可用、可被脚本无转义处理 |
| 校验 | **三个校验器在此目录下有假信号，别当缺陷**：① `check-links.py` 会空转——`constants.py` 的 `EXCLUDED_DIRS` 含 `.chaos`，输出「找到 0 个 Markdown 文件」后仍报「校验通过」，长文档须自建脚本实检相对引用；② `check-line-form.py --path <目录>` 同样报「0 个文件」，**必须传文件路径**；③ `check-frontmatter.py` 恒报「缺少必填字段 id / x-toml-ref」与「date 应移至 TOML」——这是入库元数据的要求，私域产出不入库、无 `.meta/toml` 镜像，属预期而非违规。`check-anchors.py` 不受影响 |

> 口径变化的原因：`playground/` 原本被当作「私域产出」总落点，实际同时住着 demo、life KB 与媒体资产，语义已经漂移；而私域文档不需要版本历史、评审与索引，与操练场的「零治理义务」正相合。**用户 2026-11-30 明确指定此落点。**

### 4.2 归档暂存：scratch/old/

从旧工作区整包搬来的东西放 `scratch/old/<包名>/`。它既不是实验（实验会接着做），也不是下载物（下载物可重下），而是**待分流资产**：身份是「入口」，不是「仓库」。

三条约束，其余仍按「零仪式感」放任：

1. **不作信源**。包内的旧 `.agents/`、`AGENTS.md`、`README.md` 一律只读参考，不生效、不可被引用。真实规则只认仓库根 `AGENTS.md`。旧规范副本混进来最危险：它会让智能体用一套过期口径办事，而用户以为还在现行体系内。
2. **不留活动仓库**。包内不得长期保留独立 `.git`（尤其带未推送提交的）。迁入前剥离版本目录，或整包直接外移到 `playground/`、`projects/` 或自己的远端——有历史的东西属于受治理区，不属于「可随时清空」的操练场。
3. **分流而非堆积**。每个包一份 `TRIAGE.md`（本机文件，不入库）：逐项写「迁 `projects/`、迁 `playground/`、迁 `docs/`、删除、保留待查」。处置完连壳一起删，不留空目录。

体积与期限不设阈值：分不分流、先删谁，取决于本机磁盘和这些材料还有没有用，日历说了不算。

## 5. 升级出口

实验成熟后**不要原地长大**，按下表迁移：

| 产物性质 | 出口 | 迁移时必须做的事 |
|---|---|---|
| 可复用三方依赖（需固定版本） | `vendor/`（submodule）或包管理器 + 锁文件 | 登记 `vendor/VERSION.md`；删除 `.chaos` 内副本 |
| 长期运行、供他人使用的应用 | `apps/` | 补齐 `README.md` + `AGENTS.md` + `.agents/`；依赖改由 `pyproject.toml` 声明；测试通过 |
| 第一方子项目/独立仓库 | `projects/` | 走 submodule 或主仓追踪工作目录流程 |
| 个人原型/demo | `playground/huncheng-lab/` | 三件套齐全，命名 `demo-<主题>-<技术栈>` |
| 私域文档类产出（报告/知识包/教程） | **不外迁**：留 `.chaos/out/<主题>/` | 无需元数据与评审（见 §4.1）；若确需版本历史或多人协作，才走 `projects/` |
| 结论、方法、踩坑经验 | `docs/knowledge/` 或 `docs/retrospective/` | 按 R→I→E 萃取，补 `source` 溯源 |

```mermaid
flowchart LR
    A["实验在操练场跑通"] --> B{"产物要长期存在吗"}
    B -->|"否"| C["用完即删 或 留在 out"]
    B -->|"是"| D{"属于哪一类"}
    D -->|"三方库"| E["vendor 子模块 或 包管理器锁文件"]
    D -->|"应用"| F["apps 补齐三件套与测试"]
    D -->|"子项目"| G["projects 走子模块流程"]
    D -->|"个人原型"| H["playground/huncheng-lab"]
    D -->|"私域文档产出"| K["留在 .chaos/out 不升级"]
    D -->|"经验结论"| I["docs 按 R I E 萃取"]
    E --> J["清除操练场内副本与引用"]
    F --> J
    G --> J
    H --> J
    I --> J
```

迁移检查单：

- [ ] 新位置不出现任何 `.chaos` 路径引用（含硬编码绝对路径、相对路径、注释里的路径）
- [ ] 依赖从「本机装过」改为「清单声明」（pyproject / requirements / package.json + 锁文件）
- [ ] 一次性脚本不原样搬入：删调试输出、死代码、写死的本机路径
- [ ] 若迁入 `docs/`，补 `source` 字段与 frontmatter
- [ ] 迁完 `git ls-files .chaos` 仍为空（确认没有顺手 `git add`）

## 6. 生命周期与清理

- **不自动清理**：`check-temp-lifecycle.py` 不扫描 `.chaos/`，也不设保留期。这是与 `.temp/` 的核心区别，也是它存在的理由。
- **建议节奏**：`out/` 每季度清空；`libs/` 内半年未再打开的克隆可删；`envs/` 可随时重建，磁盘紧张时优先删。`scratch/old/` 不按日历清空，按各自的 `TRIAGE.md` 推进。
- **删除前**：确认没有被受跟踪文件引用（正常情况下只应有 §6 存量清单内的命中，因为约束 2 冻结了新增引用）。若发现清单外引用，先修引用再删。
- **不要在里面 `git init`**：一旦需要版本历史，说明它已经超出操练场定位，直接迁到 `projects/` 或 `playground/huncheng-lab/`（私域文档类产出不适用——它不需要版本历史，见 §4.1）。

### 存量引用清单（技术债，截至 2026-11-30）

本协议生效前已存在的受跟踪引用，登记但不追溯阻断；新增引用一律按违规处理。

| 位置 | 形态 | 清偿方向 |
|---|---|---|
| `apps/dev-tools/camera-power-controller/camera_power.py` | 硬编码 `.chaos/libs/tuya-openclaw-skills/.../scripts` 目录常量 | 改为配置项/环境变量，或将依赖迁入包管理器 |
| `apps/doocs-md-py/`（`AGENTS.md`、`docs/*.md`、`README.md` 的 `source` 字段） | 只读参照树 `d:/AI/.chaos/libs/md`（属旧工作区路径，已失效） | 迁为 `vendor/` 子模块固定 commit，或改由 `MD_SRC` 指向本地路径 |
| `apps/dev-tools/camera-power-controller/RETROSPECTIVE.md` | 复盘事实中记录的历史路径 | 保留（历史记录不回改），后续引用时注明时点 |

## 7. 初始化

目录不入库，新克隆的本机需先创建：

```powershell
New-Item -ItemType Directory -Force -Path .chaos\libs, .chaos\scratch, .chaos\envs, .chaos\out | Out-Null
```

随后写入两个本机存根：`README.md`（说明本目录不入库、可随时清空）与 `AGENTS.md`（一行指向本协议）。存根不承载规则，避免与本协议形成第二份真相。

## 8. 反模式

| 反模式 | 后果 | 正确做法 |
|---|---|---|
| 把 `.chaos/libs` 当 vendor 用（`git submodule add`，或从受跟踪代码 import） | 边界违规，最终被迫整体迁移（2026-08-06 事件） | 试用留在操练场，定型走 `vendor/` |
| 长期实验放进 `.temp/` | 保留期到时清理，实验白做 | 预计寿命超过保留期即用 `.chaos/` |
| 从 `.chaos` 拷脚本进 `apps/` 不清理路径 | 脚本指向本机路径，换机器即断 | 迁移检查单逐项过 |
| 在 `docs/` 里引用 `.chaos/libs/xxx` 当信源 | 链接腐烂，GATE-SPS 拦截 | 信源先迁到 `vendor/` 再引用 |
| 把临时凭证、token 从 `.chaos` 抄回受跟踪区 | 密钥入库 | 凭证只留在操练场或被删除 |
| 在操练场内再建一层「小治理体系」（命名规范、保留期、索引） | 摩擦回到原点，实验重新外流 | 只分四个桶，其余放任 |
| 把含未推送提交的仓库整包丢进 `scratch/old` | 唯一副本躺在「可随时清空」的目录里，误删即丢历史 | 整包外移 `playground/`/`projects/`，或先推远端 |
| 把旧工作区的 `.agents/`、`AGENTS.md` 副本当规范读 | 过期口径污染判断，行为与现行体系不一致 | 只作只读参考，规则一律取仓库根入口 |
| 把私域文档类产出落进 `playground/`（沿用「私域＝playground」的旧口径） | 两份私域落点并存，目录语义漂移，找东西靠记忆 | 落 `.chaos/out/<主题>/`；`playground/` 只留 demo 与存量资产（见 §4.1） |

## 9. 验证命令

```powershell
git ls-files .chaos                                  # 应为空
git grep -n "\.chaos" -- apps projects               # 命中应与 §6 存量清单一致
python .agents/scripts/git-repo/repo-check.py gitignore       # 含 .chaos/ 临时依赖路径校验
python .agents/scripts/git-repo/check-source-path-stability.py
```

## 关联入口

- [AGENTS.md](../../../AGENTS.md) — 启动协议与「本地非版本控制工作区」表
- [临时依赖管理流程](dependency-management.md) — `.temp/`、`vendor/` 与包管理器的分工
- [上下文路由表](../../context-routing.md) — 进入 `.chaos/` 时的路由项
