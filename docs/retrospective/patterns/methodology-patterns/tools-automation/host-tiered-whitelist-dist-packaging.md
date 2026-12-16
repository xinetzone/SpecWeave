---
id: "pattern-host-tiered-whitelist-dist-packaging"
title: "宿主分档白名单发包"
type: "methodology"
maturity: "L1-draft"
maturity_note: "单案例（SpecWeave 非 GitHub 开箱分发包 starter 与 prompt-pack 构建及 dist-v2026.12.16 首版发布），待第二个独立仓库复测升级 L2"
source: "固定链路 R→I→K→P→M（sc-20261216-non-github-dist-retro）——洞察 I-1 至 I-4"
related_patterns: ["bp-derived-file-auto-generation", "bp-dry-run-first", "bp-batch-spec-anchor-gate"]
validation_count: 1
reuse_count: 0
documentation_level: "complete"
abstract_level: "domain-general"
domain: "methodology"
layer: "methodology"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/patterns/methodology-patterns/tools-automation/host-tiered-whitelist-dist-packaging.toml"
---

# 宿主分档白名单发包

## 模式概述

当一个持续演进的研发型单体仓（含多区域子模块、本地私域忽略目录、历史媒体或特定平台二进制）需要向**不会使用 Git/GitHub 的最终用户**分发时，「直接打包全仓」会同时引爆体积膨胀、空子模块断链、二进制报毒/许可风险与本地私域泄漏四个问题。

**宿主分档白名单发包**将分发从「搬运仓库」重构为「按最终用户的运行宿主分档编译」：锁定已提交真源（`git ls-files`），用声明式白名单加安全黑名单裁剪，动态重写离线自洽入口，并在构建事务内自动完成解压验真与衍生目录说明同步。

```mermaid
flowchart LR
    A["git ls-files 已提交真源"] --> B["声明式白名单与安全黑名单"]
    B --> C["按宿主分档编译<br/>starter / prompt-pack"]
    C --> D["动态生成离线自洽入口<br/>AGENTS + 00-点我开始使用"]
    D --> E["确定性写 ZIP 并解压验真<br/>SHA256 + 0 断链 + 同源 README"]
    E --> F["子模块先推与双远端发版<br/>API 回读资产确认上架"]
```

> **为什么需要按消费宿主分档，而不是直接压缩整仓？** 不会用 GitHub 的人群分化为「用桌面工具打开本地目录」与「只用网页聊天框上传单文件」两类；直接打包全仓既引入 95+ MB 二进制与空子模块断链，又让网页用户无法直接拖入隐藏目录。

## 触发场景

**适用于**：
- 规范库、知识库、提示词体系、文档模板库或低代码脚手架需要分发给非开发者 / 无 Git 环境用户；
- 同一份核心资产需要同时服务两类及以上不同消费宿主（例如本地桌面文件夹型工具 vs 网页上传聊天框）；
- 研发仓体量远大于用户真正需要的运行时内核（如含大量历史复盘、媒体、二进制或子模块）；
- 需要把本地打包与 CI 打 tag 自动发布收口为同一套确定性流水线。

**不适用于**：
- 需要编译原生 C/C++ 扩展或管理运行时依赖树的软件发行（应走 wheel / Conda / 容器镜像）；
- 本身已极简（< 20 文件、无子模块、无二进制、无路由引用）的单目录纯文本仓库；
- 面向已有完整 Git 工具链的协作者内部源码同步（直接 `git clone` 即可）。

## 核心做法（6 步）

1. **按消费宿主而非目录结构划分档位**：先盘点最终用户打开产物的真实工具形态（例如「能打开本地目录的桌面 AI 工具」vs「只能拖入单文件的网页聊天框」），为每种宿主设计独立档位（如 `starter` 与 `prompt-pack`），绝不强迫网页用户解压隐藏目录。
2. **锁定已提交真源 + 声明式白名单与安全黑名单**：构建器只从 `git ls-files` 读取受跟踪公开文件，禁止直接扫描本地工作区；在独立配置（TOML/JSON）中同时声明「档位白名单」与「全局硬拦截黑名单」（违禁二进制后缀、私域/临时目录前缀、敏感文件名、单文件与总包体积上限），任一命中即 fail-closed 中止。
3. **动态重写离线自洽入口**：对于带路由表、总索引或启动契约的仓库，绝不原样拷贝指向已裁剪目录的根入口；由构建器基于实际入选文件集合动态渲染离线入口与索引，保留必需协议锚点，确保新包在无 `.git`、无子模块环境下自洽。
4. **固定时间戳确定性归档 + 解压全量验真**：按排序路径与固定时间戳写入 ZIP，写入后立即在临时目录解压执行五项验真——CRC 完整、ZIP SHA256 一致、逐文件 SHA256 与 `MANIFEST.json` 匹配、0 违禁文件、全部入口文档 0 断链。
5. **衍生说明与校验清单同源生成**：输出目录的 `SHA256SUMS.txt` 与 `README.md` 必须与 ZIP 在同一构建事务内自动生成（共享同一个 `built_at_utc` 与源提交号）并对 `README.md` 执行相对链接校验；本地临时导出留在短保留期目录（如 `.temp/exports/`），不与三方克隆缓存混放。
6. **子模块先推 + 双远端核对 + 线上产物回读收口**：打 tag 触发自动 Release 前，先检查本次推送区间是否存在未推送的子模块 gitlink（先推子模块并 `ls-remote` 确认可达），现取全部目标远端分歧度，打 UTF-8 annotated tag 推送后轮询 CI 转绿并回读线上 Release 资产列表确认 `DRAFT=False`。

> **为什么裁剪后的规范仓必须动态重写入口，而不能原样拷贝？** 路由表与索引页的价值在于「每一条指向都真实可达」；一旦目标目录（如 `docs/`、`projects/`、`vendor/`）已被裁剪，原样拷贝根入口就会让 AI 启动即撞断链，且手工维护第二份离线入口必然随主仓演进发生漂移。

> **为什么本地导出包留在短保留期 `.temp/exports/` 反而比长期囤积在 `.chaos/libs/` 更安全？** `.chaos/libs/` 专放第三方开源仓浅克隆且受跟踪代码禁止引用 `.chaos/`；对 1 秒可确定性重算的分发 ZIP，14 天保留期构成强制保鲜护栏，避免两个月后顺手把过期旧包发给用户。

## 正例

**SpecWeave 非 GitHub 开箱分发包首版交付（2026-12-16）**：
- **源仓体量**：20,034 个已跟踪文件、356.31 MB（含 95.73 MB 二进制、52.78 MB 视频、23 个 SSH 子模块、103 个依赖 `git` 的脚本）。
- **分档结果**：
  - `starter`（桌面 AI 工具版）：332 文件，原始 1.99 MB → ZIP **0.96 MB**（保留离线自洽 `AGENTS.md` 三锚点 + `00-点我开始使用.md` + 18 个纯文本精选技能）。
  - `prompt-pack`（网页聊天框零门槛版）：7 文件，原始 0.10 MB → ZIP **45.6 KB**（无隐藏 `.agents/` 目录，单文件 `01-SpecWeave-全合一提示词.md` 直接拖进豆包/Kimi/DeepSeek/ChatGPT 即可生效）。
- **门禁与发布证据**：`test_build_dist_package.py` 20/20 通过（覆盖人类/JSON 双输出与篡改/断链负向检测）；仓库外无 `.git` 中文路径盲测通过；按「先推子模块 `projects/awesome-okf-xs` → 再推 `origin`（GitCode）与 `upstream`（GitHub）→ 推 tag `dist-v2026.12.16`」完成发布，Actions Run `#49689914682` 2/2 `success`，Release 3 个资产线上回读 `DRAFT=False`。

## 反模式（5 条，源自实战教训）

| # | 反模式 | 实际表现与教训 | 正确做法 |
|---|---|---|---|
| 1 | **直接把研发仓打成全量 ZIP 或引导下 GitHub 源码包** | SpecWeave 全仓 356.31 MB 含 95+ MB 二进制、52+ MB 视频及 23 个 SSH 子模块（GitHub ZIP 会挖空全部子模块目录），小白既下不动又开箱即撞断链 | 剥离 99% 研发噪声，按宿主产出 0.96 MB 桌面包与 45 KB 网页包 |
| 2 | **裁剪目录却原样拷贝根入口路由文档** | 根 `AGENTS.md` / `context-routing.md` 硬指向已被裁掉的 `docs/`/`projects/`/`vendor/`，导致 AI 启动即报文件不存在 | 由构建器基于入选集合动态生成离线自洽入口并执行解压后 0 断链门禁 |
| 3 | **单元测试只覆盖 `--json` 分支，漏测人类可读 CLI 分支** | `build-dist-package.py` 首轮 18 项测试全绿，首次运行默认 CLI 却因 `print_summary(passed=...)` 参数名不匹配抛 `TypeError` | 必须同时为 `--json` 与默认人类输出模式编写 CLI 测试 |
| 4 | **把自产分发包塞进三方克隆桶（如 `.chaos/libs/`）或手写导出目录 `README.md`** | `.chaos/libs/` 存放外部开源仓克隆且受跟踪脚本禁引 `.chaos/`；手写导出 `README.md` 会在每次重打包后立刻与 `SHA256SUMS.txt` 哈希漂移 | 默认输出留在短保留期 `.temp/exports/` 防发旧包，目录 `README.md` 由脚本同源生成并验链 |
| 5 | **只看 `git push` 返回 0 就宣称发版完成** | 双远端仓库中 `origin` 为国内镜像、`upstream` 才是 GitHub Actions 触发端，且推送区间曾夹带未推送的子模块 `projects/awesome-okf-xs` 提交 `fbd82b72f` | 严格执行「子模块先推 + `ls-remote` 验三端 + 轮询 CI 与 Release API 回读」 |

## 实施检查清单

- [ ] 已按目标用户的真实消费宿主划分分发档位，不为网页用户输出隐藏目录
- [ ] 构建器仅从 `git ls-files` 取源，且在配置文件中声明违禁后缀、私域前缀、敏感文件名与体积上限
- [ ] 已执行 `--dry-run` 确认零写盘且 0 违禁、0 断链后再真实打包
- [ ] 单元测试同时覆盖人类可读输出、`--json` 输出、确定性 SHA256 以及篡改/断链负向用例
- [ ] 导出目录 `SHA256SUMS.txt` 与 `README.md` 均由脚本同源生成并通过相对链接校验
- [ ] 已在仓库外无 `.git` 中文路径目录完成解压与校验盲测
- [ ] 正式发版前已核查子模块 gitlink 可达性并先推子模块，发布后通过 API 回读线上 Release 资产

## 检验标准（6 项）

1. **零写盘预览**：执行 `--dry-run` 时目标输出目录不被创建，且能提前检出违禁后缀、超限体积与入口断链。
2. **体量与安全红线**：每个分发档位实测未压缩体积低于配置上限，解压树内 0 违禁后缀、0 私域/临时前缀、0 敏感文件名。
3. **确定性可复现**：相同源提交与固定 `built_at_utc` 连续构建两次，产出的 ZIP SHA256 逐字节一致。
4. **负向自证有效**：篡改包内任一文件或向入口注入一条坏链接，验真函数必须返回非空错误列表（证明门禁不是空转）。
5. **仓外中文路径盲测**：将 ZIP 复制到仓库外含中文与空格、无 `.git` 的干净目录解压，对照 `SHA256SUMS.txt` 全匹配且所有开箱入口可读、0 断链。
6. **线上收口可验证**：若走 tag 自动 Release，三端（子模块 + 双远端）`ls-remote` SHA 对齐，且 Release API 回读 `DRAFT=False`、全部产物字节数非零。

## 跨领域迁移示例（2 个）

### 迁移示例 1：企业合规与法务制度库（面向一线业务人员分发）
- **研发源仓**：法务团队用 Git + Markdown + 审校脚本维护 400+ 份带内部批注、历史修订和内部工单链接的制度文件。
- **应用本模式**：拆分为两档——`desktop-handbook`（含自洽目录与搜索索引的离线 HTML/Markdown 包，给分公司内网共享）与 `wechat-quickcard`（单文件高频红线速查卡，给销售在企业微信/AI 客服里直接上传）；构建器锁定 `git ls-files` 并硬拦截含 `internal-review/`、`draft/` 前缀的文件，打包后自动验证 0 内部断链并生成同源 `README.md` 与 `SHA256SUMS.txt`。

### 迁移示例 2：高校课程教研仓（面向零基础选课学生分发实验资料）
- **研发源仓**：助教仓库同时包含讲义源码、参考答案、自动判题脚本、大体积演示视频与 Docker 评测配置（总计 800 MB）。
- **应用本模式**：用声明式 `dist-profiles.toml` 把「参考答案」「判题脚本」「`.mp4`」列入硬拦截黑名单，输出 `student-lab-starter`（干净实验骨架 + 自洽 `00-开始实验.md`，~3 MB）与 `student-cheatsheet`（单文件命令与排错速查，~60 KB）；每次打课程周次 tag 自动发 Release，避免学生下载错误目录或意外拿到答案。

## 与现有模式的关系

| 关联资产 | 关系说明 | 路径 |
|---|---|---|
| **衍生文件全自动原则** | 互补：本模式第 5 步将其落地到导出目录 `README.md` 与 `SHA256SUMS.txt` 的同源自动生成 | [derived-file-auto-generation.md](derived-file-auto-generation.md) |
| **dry-run 优先** | 互补：本模式检验标准第 1 条要求任何打包写盘前必须先过零写盘预览 | [dry-run-first.md](dry-run-first.md) |
| **批量锚点三闸** | 互补：动态生成离线入口与负向篡改检测共享「门禁不可自证空转」纪律 | [batch-spec-anchor-gate.md](batch-spec-anchor-gate.md) |
| **同源复盘报告（P）** | 实证底座：24 条客观事实与 4 条洞察的完整来源 | [retrospective-non-github-dist-packaging-20261216.md](../../../reports/engineering/feature-development/retrospective-non-github-dist-packaging-20261216.md) |
| **可执行 Skill 门面（K）** | 操作封装：面向 Agent 的触发词、命令步骤与错误处理门面 | [non-github-dist-packaging](../../../../../.agents/skills/non-github-dist-packaging/SKILL.md) |
