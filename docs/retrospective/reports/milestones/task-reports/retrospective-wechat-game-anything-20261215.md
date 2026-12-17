---
type: Report
id: "retrospective-wechat-game-anything-20261215"
title: "公众号文章 → OKF 知识包 + 两个可复用技能全链路复盘（Game-Anything）"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-wechat-game-anything-20261215.toml"
status: draft
stale_after: "2027-06-15"
source: "sc-20261215-game-anything-wiki"
sources:
    - id: wechat-article
    - id: game-anything-wiki
    - id: teaching-game-design-gate
    - id: human-agent-shared-env
---

# 公众号文章 → OKF 知识包 + 两个可复用技能全链路复盘（Game-Anything）

> **报告元信息**
>
> - **任务名称**：全面学习 + 洞察一篇公众号文章，生成 OKF wiki 教程、萃取可复用技能、导出报告
> - **方法论编排**：`seven-concepts-cmd` 场景 4（知识沉淀），链路 R → I → E → V
> - **采集会话**：`sc-20261215-game-anything-wiki`
> - **执行日期**：2026-12-15
> - **内容敏感度**：公开（Public）→ 产出落根 `docs/`
> - **交付物**：知识包 [game-anything-wiki](../../../../knowledge/dev/tech/game-anything-wiki/index.md)、技能 [teaching-game-design-gate](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/teaching-game-design-gate/SKILL.md) 与 [human-agent-shared-env](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/human-agent-shared-env/SKILL.md)、本报告

## 一、R：事实层（任务执行事实）

| # | 事实 | 证据 |
|---|------|------|
| 1 | 源文章为 `mp.weixin.qq.com/s/jlVTMIUIWgIARFRjVXRi_w`，公众号「开源日记」，发布 2026-12-08 15:31:45（+08） | 页面内嵌 `ct=1796715105` 换算 |
| 2 | URL 无 code/token/邀请码，未登录可读 → 判定公开内容 | 抓取实测 |
| 3 | `WebFetch` 返回 `local crawler returned empty content`（公众号需特殊处理） | 首次抓取结果 |
| 4 | `Invoke-WebRequest` + 桌面 Chrome UA 返回 HTTP 200、3,940,063 字节 HTML | 抓取记录 |
| 5 | 正则定位 `id="js_content"` 抽取正文 3,358 字、15 个图片指针、0 表格、唯一分节标题「写在最后」 | `body.md` |
| 6 | GitHub API：`HKUDS/Game-Anything`，MIT，主语言 JavaScript，创建 2026-12-06T05:12Z，7,510 stars / 708 forks / 24 open issues，体积 363,219 KB，homepage `agx.cool` | `api.github.com/repos/HKUDS/Game-Anything` |
| 7 | `raw.githubusercontent.com` 直取 README 超时（40s），改走 Contents API（`Accept: application/vnd.github.raw`）成功取回 54,210 字节 | 两次抓取记录 |
| 8 | 仓库文件树 4,933 条：`games/` 21 个目录；`modes/guided/templates/` 31 个题材模板 + `_shared` | Trees API recursive |
| 9 | npm `game-anything` 的 `latest`=0.1.3，registry 中仅 `0.0.0-stage` 与 `0.1.3` 两个版本号 | registry.npmjs.org |
| 10 | HKUDS 组织显示名「✨Data Intelligence Lab@HKU✨」，94 个公开仓库；LightRAG 41,179 stars、RAG-Anything 25,676 stars | orgs / repos API |
| 11 | 源文 19 项可核验声明逐条比对：✅11 / ⚠️6 / ❓2 / ❌0 | `verification.md` |
| 12 | 事实台账 50 条（F-001～F-050），按 `page_fact` / `author_claim` / `external_check` 三型分离 | `facts.md` |
| 13 | 知识包产出 12 个 Markdown + 12 个 TOML 镜像 | 目录清单 |
| 14 | 链接门：135 个本地引用全部有效；12 个 frontmatter 路径字段全部有效；跳过 12 条散文化 source | `check-links.py --path … --check-frontmatter-paths` |
| 15 | 首次链接门报 1 处断链：`log.md` 的 `x-toml-ref` 多退一层（6 级 vs 5 级），修正后通过 | 修复前后对比 |
| 16 | frontmatter `--strict`：12/12 报「`category, date, tags` 应移至 TOML」；既有包 `hundred-x-prompt` 22/22 同样命中 | 两次实跑 |
| 17 | 两个技能质量门均 100/100（首次 85，唯一失分项是缺 dry-run/预览机制） | `check-skill-quality.py --score` |
| 18 | 技能登记面：`count_drift=0`、`cross_surface=0`、`changelog_missing=0`、`toml_missing_native=0` | `check-skill-registration.py` |
| 19 | 登记面同时报出**非本次**缺口：`unregistered_native=2`（`skill-restraint-authoring`、`urgency-order-funnel`）、`orphan_mirror=1` | 同上 |
| 20 | 与本会话并行写入的会话在 README/registry 的表格中留下空行，导致本次两行落在表外、解析器统计不到（声明 87 / 实际 84） | `audit_surface_counts.js --json` 复算 |
| 21 | 删除该空行后 README 与 registry 的完整 Skill 表均解析到 86 行，与表头一致 | 修复后复跑 |
| 22 | CHANGELOG 出现两个 v1.112（并行会话先占用），本会话条目改号 v1.114 并上移消解 | `check-skill-registration.py` 重复版本 1→0 |
| 23 | 仓库级 toctree 门禁存量报 704 处不可达（如 `listenhub-api-*` 等旧条目），非本次引入 | `scripts/docs/check-toctrees.py` |

## 二、I：洞察（四元组）

### I-1：抓取链的第一跳仍会失败，但第二跳已有确定解

| 项 | 内容 |
|---|---|
| 现象 | `WebFetch` 对公众号返回空（事实 3），换 `Invoke-WebRequest` + Chrome UA 一次成功（事实 4）；README 直链超时，换 Contents API 成功（事实 7） |
| 根因 | 两类「反爬 + 大文件」场景需要的不是更强工具，而是**换通道**：公众号要带 UA 的 HTML，GitHub raw 大文件要走 API 通道 |
| 影响 | 若无第二跳预案，容易被判为「不可采集」而放弃；两次失败往返约多花 1–2 分钟 |
| 建议 | 采集任务开工先声明「三条通道」：通用抓取 → 带 UA 直取 → 平台 API；每跳设一次超时上限，失败即换，不重试同一通道 |

### I-2：把「主观质量」拆成可判定项，是这类文章最有迁移价值的部分

| 项 | 内容 |
|---|---|
| 现象 | 六检里的「有趣」被拆成结果分布、难度、盲玩、支配性捷径、覆盖度（F-022）；「教学成立」被拆成反事实（抽掉规则结果是否变） |
| 根因 | 主观质量无法直接判定，但可以拆成可观测代理；一旦拆到「做一次实验就能看出差异」的层级，就能被自动化 |
| 影响 | 这条比「AI 能生成游戏」更可复用：任何内容/工具验收都能套「代理指标 + 反例样本」 |
| 建议 | 萃取技能时优先抽「判定结构」，而不是抽取产品功能清单（本次两个技能都以判定结构为主干） |

### I-3：源文的四类偏差是可枚举的，不是随机噪声

| 项 | 内容 |
|---|---|
| 现象 | 19 项里 6 项偏移，全部落在四类：时点快照当现值（V-01）、机构名意译（V-03）、宿主对但主题错（V-13）、流程压缩到失真（V-17） |
| 根因 | 公众号写作的目标是「可读 + 可传播」，而核验的目标是「可复核」，两者的压缩策略不同：标题要数字、介绍要顺口、流程要短、案例要具体 |
| 影响 | 把这四类做成固定检查表，可以在 10 分钟内定位大部分偏差，而不必逐句怀疑 |
| 建议 | 同类文章的核验顺序固定为：数字带不带时点 → 专名是否官方 → 案例是否已发布 → 流程是否可执行 |

### I-4：并行会话会以「空行」这种极轻的方式破坏登记面

| 项 | 内容 |
|---|---|
| 现象 | 我的两行在表格内、内容正确，但被前一行的空行隔开，解析器统计不到（事实 20–21）；同时表头被并发抬到 87、CHANGELOG 版本被并发占用（事实 22） |
| 根因 | Markdown 表格以空行终止，而「追加行」的直觉写法常在前面留空行；登记面又是多会话共享的公共资源 |
| 影响 | 表现为「登记了但门禁说没登记」，极易误判为门禁 bug，进而改错方向 |
| 建议 | 共享表追加必须三查：查行前无空行、查表头计数、查 CHANGELOG 是否已被占用；写完立即用解析器（`audit_surface_counts.js --json`）复核而不是肉眼 |

### I-5：门禁不同源会产生「文件合格但门禁报错」

| 项 | 内容 |
|---|---|
| 现象 | `check-frontmatter.py --strict` 要求 `category/date/tags` 放 TOML，而全仓所有知识包（含既有 22 篇）都写在 YAML（事实 16） |
| 根因 | 元数据分层规范（YAML 面向阅读、TOML 面向机器）与实际语料演进不同步，门禁先行于语料迁移 |
| 影响 | 该门禁长期为红，红的可信度被稀释；新产物无论多规范都会被判不合格 |
| 建议 | 要么迁移语料、要么把该检查降为 warn 并登记债务；不应让新产物单方面偏离同侪写法 |

## 三、E：萃取产出

| 产出 | 位置 | 说明 |
|---|---|---|
| OKF 知识包 | [game-anything-wiki](../../../../knowledge/dev/tech/game-anything-wiki/index.md) | 12 个 md（index + 5 concepts + 5 references + log）、50 条事实、19 项核验、5 条洞察、1 个「知识→规则→六检」模式、8 条对抗意见 |
| 技能 1 | [teaching-game-design-gate](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/teaching-game-design-gate/SKILL.md) | 设计门：决策句 → 三轴解耦 → 八维评审 → 四条否决 → 六检 + 门禁自证；质量门 100/100 |
| 技能 2 | [human-agent-shared-env](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/human-agent-shared-env/SKILL.md) | 环境门：四件套 → 双通道 → 训练/留出分离 → 四档基线 → 结果三坐标；质量门 100/100 |
| 本报告 | 当前文件 | R/I/E/V/C 全链路与并行会话冲突处置 |

**为什么是两个技能而不是一个**：设计与验收解决「做得对不对」，环境契约解决「能不能被人以外的东西复用」；两者触发词、失败模式、交付物都不同，合并会让 description 失去触发精度。

## 四、V：对抗审查（四视角）

| 视角 | 攻击点 | 处置 |
|------|-------|------|
| 🔴 魔鬼代言人 | 「7,510 stars」写进正文会立刻过期 | 全部规模数字带采集时点，index 设「先看时点」限定 |
| 🔴 魔鬼代言人 | 「游戏更好学」是源文隐含主张，本包无证据 | 机制层 I-1 标 `假设`；迁移层末尾声明「不成立的部分」；报告正文不出现该结论 |
| 🔴 魔鬼代言人 | 把六检写成行业最佳实践属过度背书 | 03 开头划界「这是一个项目的验收契约」，并给出改写成本 |
| 🟢 新人 | greybox / blind play / dominance / held-out 未解释 | 03 与 04 各加术语对照表 |
| 🟠 老板 | 没说清上手成本 | 02 增「真实前置成本」表（Chromium/Python/FFmpeg/磁盘） |
| 🟠 老板 | 门禁看起来能自动化，但它自己会误报 | I-2 与 03 增「门禁自证：必败样本」要求 |
| 🔵 未来 | 日更项目，半年后命令失效 | `stale_after=2027-06-15`；命令表标注「以 `ga help --all` 为准」 |
| 🔵 未来 | 平台侧数据会腐烂 | 一律降级 `author_claim` + `❓ 单源`，verification 单列「不可裁决项」 |

**采纳记录**：8 条全部落到正文；无一条以「原文如此」豁免。

## 五、C：原子提交候选面

| # | 变更面 | 文件数 | 单一职责 |
|---|-------|:---:|---------|
| 1 | 知识包（12 md + 12 TOML 镜像） | 24 | 学习成果落盘 |
| 2 | 父级索引登记（`dev/tech/index.md` toctree + `docs/knowledge/index.md` 精选行） | 2 | 导航可达性 |
| 3 | 两个技能（SKILL.md ×2 + TOML ×2 + README 行 + registry 行 + CHANGELOG 条目） | 7 | 可复用能力登记 |
| 4 | 本报告（md + TOML 镜像）与 task-reports README 再生成 | 3 | 复盘归档 |

> 按仓库约定，**提交动作需用户明确授权**；本轮未暂存、未提交。

## 六、并行会话冲突与遗留缺口

| # | 现象 | 处置 | 状态 |
|---|---|---|---|
| 1 | README/registry 表被并发插入行后留下空行，本次两行落在表外 | 用脚本删除该空行（幂等），复跑解析器确认 86 行与表头一致 | 已关闭 |
| 2 | CHANGELOG 出现两个 v1.112 | 本次条目改号 v1.114 并上移；`重复版本` 由 1 → 0 | 已关闭 |
| 3 | 表头一度为 87、实际行 84（并发在途） | 不修改他人行；复跑至 `count_drift=0`、`cross_surface=0` | 已关闭（对方补齐后自然一致） |
| 4 | `unregistered_native=2`：`skill-restraint-authoring`、`urgency-order-funnel` | 属并行会话在途产物，**不代为补行** | 遗留（已报出） |
| 5 | `orphan_mirror=1`：`skill-restraint-authoring` | 同上，不代为删除 | 遗留（已报出） |
| 6 | 仓库级 toctree 门禁存量 704 处不可达 | 非本次引入，未处理 | 遗留（存量债务） |
| 7 | `check-frontmatter --strict` 与全仓语料口径冲突 | 不偏离同侪写法，登记为门禁债务 | 遗留（口径问题） |
| 8 | 未在本机安装或运行 Game-Anything | 任务未要求安装；所有「能跑通」表述均为项目方口径 | 已知边界 |

## 七、复跑方法

1. **采集**：`WebFetch` 先试一次；失败改 `Invoke-WebRequest -UserAgent <桌面 Chrome>`，正则取 `msg_title / nickname / author / ct`，再定位 `id="js_content"` 抽正文；
2. **核对**：仓库元数据 → README（Contents API，`Accept: application/vnd.github.raw`）→ 文件树（`recursive=1` 数 `games/*` 与 `templates/*`）→ npm registry → 组织与关联仓库；
3. **核验**：按「数字带时点 / 专名回官方 / 案例查是否已发布 / 流程查是否可执行」四类逐条判定，单源项标 `❓` 并单列「不可裁决」；
4. **落盘后置门**：`check-links.py --path <bundle> --check-frontmatter-paths` → `check-source-traceability.py --path <bundle>`；`check-frontmatter.py --strict` 先与既有包对照再下结论；
5. **技能双门**：`check-skill-quality.py --path <skill> --score`（100/100）→ `check-links.py --path <skill> --check-frontmatter-paths`；
6. **登记面**：`check-skill-registration.py` 按 `count_drift / cross_surface / unregistered_native / orphan_mirror / changelog_missing` **分别**看，不合并成一个「通过」；写入后立即用 `audit_surface_counts.js --json` 复核解析结果；
7. **报告**：写入后重跑 `generate-readme.py --update --target-dir docs/retrospective/reports/milestones/task-reports` 刷新索引。
