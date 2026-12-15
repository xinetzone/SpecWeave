---
type: Report
id: "retro-20261215-gemini-official-skills-export"
title: "Gemini 官方 4 个 Skills 文章的知识沉淀复盘：写法解剖、声明核验与克制式 Skill 设计（OKF 知识包）"
scenario: milestone
methodology: "seven-concepts R→I→E→V→C"
session: sc-20261215-gemini-official-skills-wiki
scope: project
status: archived
topic: gemini-official-skills
source: "事件：对一篇公众号文章《官方点名，Gemini 的 4 个神级 Skill。》（S01）执行「全面学习+洞察+生成 OKF wiki 教程、萃取可复用 Skill、导出报告」任务；采集 1 篇公开文章 + 3 个官方 GitHub 仓库（README / SKILL.md / API 读数）+ 1 份发布前 README 快照，落盘为 OKF v0.2 知识包（60 条编号事实三组分账、4 条四元组洞察、1 个 L1 模式「克制式 Skill 写法」、8 篇原子教程 + 5 篇 reference），并萃取原生 Skill skill-restraint-authoring。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/exported/gemini-official-skills-milestone-retrospective-20261215-v1.0.toml"
---

# Gemini 官方 4 个 Skills 文章的知识沉淀复盘：写法解剖、声明核验与克制式 Skill 设计

## 执行摘要

任务范围：从用户给出的一篇公众号文章（`https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ`，标题《官方点名，Gemini 的 4 个神级 Skill。》，2026-12-08 15:12）出发，到 OKF v0.2 知识包 `docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/` 落盘（18 个 md），再到萃取原生 Skill `skill-restraint-authoring` 并完成四处登记、导出本报告与原子提交的完整闭环。

本次产出 **60 条客观事实**（29 页面事实 + 7 作者主张 + 24 官方核验）、**4 条四元组洞察**、**1 个可复用技能（原生 Skill，v1.0.0）**、**1 个可迁移模式（L1-draft）**、**17 项文章声明核验（通过 10 / 有条件通过 4 / 单源 3）**、**12 条对抗审查意见（采纳 10、部分采纳 1、驳回 1）**。

> **核心结论**：这篇文章的价值不在于「又多了 4 个可装的 Skill」，而在于四个 Skill 共同示范了一个写法——**常驻最小、事实外置、默认失败模式写成禁令、再用有/无对照验收**。文章对仓库归属、主要评测数字、安装命令基本说得对；但三处转述发生层级滑移：把宿主内置生图工具说明写成「Skill 会自动调用 Nano Banana 2 生图」（三仓无此句）、把「工具可用时截图」写成「强制视觉验收」、把 Skill Pack 描述层标称的 205 tokens 写成「常驻 SKILL.md 只有 205 Token」（同名文件实为 8,956 字节）。

方法论链路：场景 4 知识沉淀（"全面学习+洞察"+"生成教程"，非复盘、非故障、非重构），链路 `R → I → E → V → C`，`depth=standard`；V 作为横切加固门强制执行，C 为落盘交付 + 索引登记 + 原子提交。

> 本报告所有数字均为 **2026-12-15 现跑快照**。仓库特性数、评测行、Star 数会随一次版本发布变化（v1.0.4→v1.0.5），引用须带日期与版本。

---

## 1. 客观事实清单（R 阶段）

> 全部为可复核的客观陈述，不含因果推断与主观评价。三类严格分账：A 组 `page_fact` 只描述 S01 页面文本；B 组 `author_claim` 只描述作者自述的测试观察与判断（未独立复现）；C 组 `external_fact` 只描述官方仓库、README、SKILL.md 与 GitHub API 读数。逐条定位见知识包 [references/facts.md](../../../../../docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/references/facts.md)。

| 类型 | 条数 | 编号区间 | 含义 |
|---|---|---|---|
| `page_fact`（A 组） | 29 | F-001～F-029 | 打开 S01 页面即可核对的文本、数字与结构 |
| `author_claim`（B 组） | 7 | F-030～F-036 | 作者自述实测与价值判断（单源） |
| `external_fact`（C 组） | 24 | F-037～F-060 | 三个官方仓库 README / SKILL.md 原文、API 读数与对比 |
| **合计** | **60** | | |

| 编号 | 事实摘要 | 类型 | 源 |
|---|---|---|---|
| F-001 | 页面标题《官方点名，Gemini 的 4 个神级 Skill。》，账号「沉默王二」，原创，2026-12-08 15:12，属地 河南 | page_fact | S01 |
| F-005 | 文章引用 "Nano Banana 2: Used by the generative image tool..." 并称 gemini-frontend-design 会调用 Nano Banana 生图 | page_fact | S01 |
| F-007 | 文章称官方盲测：装 gemini-frontend-design 对比不装偏好率 67%，对比第三方前端 Skill 75% | page_fact | S01 |
| F-012 | 文章称 deep-research 的 SKILL.md 只有 21 行、正文 5 条规则；官方盲测 >90% 评审更喜欢 | page_fact | S01 |
| F-020 | 文章称 modern-web-guidance 收录 280 特性与 210 指南，常驻 SKILL.md 约 205 Token | page_fact | S01 |
| F-021 | 文章称 229 任务评测：antigravity_cli 55%→98%、claude_code 54%→93%、codex_cli 49%→85% | page_fact | S01 |
| F-024 | 文章称 gemini-api-dev 准确率在 Gemini 3.1 Pro 上达 96% | page_fact | S01 |
| F-025 | 文章称 gemini-api-dev 开头写「知识过时」，禁用 1.5/2.0/2.5，底部 50 多篇文档链接 | page_fact | S01 |
| F-026 | 文章称 Interactions 默认服务端保存会话，合规需设 `store=False` | page_fact | S01 |
| F-032 | 作者自述 deep-research：没装 8 分多钟/20 万 Token，装了 14 分钟/28 万 Token | author_claim | S01 |
| F-034 | 作者自述 gemini-api-dev：没装搜 9 次网页，装了查 27 次官方文档 | author_claim | S01 |
| F-035 | 作者自述 modern-web-guidance：耗时 3 分半→8 分钟，Token 8.5 万→18 万 | author_claim | S01 |
| F-037 | demolab README：3 个 Skill（deep-research、gemini-frontend-design、nano-banana-parallax），Apache 2.0 | external_fact | S02 |
| F-039 | demolab README：deep-research "hundreds of blind evaluations... more than 90% of the time" | external_fact | S02 |
| F-040 | demolab README：gemini-frontend-design 偏好率 67%（无 Skill）/ 75%（第三方） | external_fact | S02 |
| F-041 | deep-research/SKILL.md 实测 21 行、2,200 字节、5 条编号规则 | external_fact | S02 |
| F-043 | gemini-frontend-design/SKILL.md 实测 245 行、15,982 字节、5 节 | external_fact | S02 |
| F-045 | 第 5 节："When browser or screenshot tools are available..."; 无「强制」、无 Nano Banana | external_fact | S02 |
| F-046 | gemini-skills README：87%（Gemini 3 Flash）与 96%（Gemini 3.1 Pro） | external_fact | S03 |
| F-047 | gemini-api-dev/SKILL.md 实测 637 行、35,258 字节；"Your knowledge is outdated."；67 个唯一 URL | external_fact | S03 |
| F-048 | Interactions 默认存储；付费 55 天/免费 1 天；`store=False` 禁用 `previous_interaction_id` 与 `background=True` | external_fact | S03 |
| F-051 | modern-web-guidance：v1.0.4 README 280/210，v1.0.5 README 284/212 | external_fact | S04、S06 |
| F-052 | README 标 modern-web-guidance Skill Pack ~205 tokens；同名 SKILL.md 83 行、8,956 字节 | external_fact | S04 |
| F-053 | 评测表 v1.0.4 含 Dec 6 三行与文章一致；当前新增 Dec 9 行（57%→97%、55%→92%） | external_fact | S04、S06 |
| F-057 | 三仓 SKILL.md/README 均无 "Nano Banana 2: Used by the generative image tool..." 与调用规则 | external_fact | S02、S03、S04 |
| F-058 | 三仓 Star 文章时点 5113/29593/5148 → 采集时点 7796/30697/5338 | external_fact | S01、S05 |

其余 34 条（F-002～F-004、F-006、F-008～F-011、F-013～F-019、F-022、F-023、F-027～F-031、F-033、F-036、F-038、F-042、F-044、F-049、F-050、F-054～F-056、F-059、F-060）见知识包事实台账。

### 1.1 P0 核验摘要（17 项）

| 结论 | 条数 | 条目 |
|---|---|---|
| 通过 | 10 | V-01～V-05、V-09～V-13 |
| 有条件通过 | 4 | V-06（96% 漏 87%）、V-07（280/210 现 284/212）、V-08（205 tokens 指描述层）、V-14（「强制」原文为条件句） |
| 单源 | 3 | V-15（Nano Banana 2 引文与调用）、V-16（作者实测数字）、V-17（停掉卡住 Sub-agent） |

逐条证据与计数自证见 [P0 核验报告](../../../../../docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/references/verification.md)。

---

## 2. 洞察（I 阶段）

| 编号 | 陈述 | 证据 | 反常识 | 行动 |
|---|---|---|---|---|
| IN-01 | Skill 的增量来自「拦住默认反射」，不是「告诉模型更多」 | F-044、F-045、F-047、F-056；F-039、F-040、F-046 | 不是知识百科，而是禁令/顺序约束在掰采样分布 | 先列 3–5 个默认失败模式，再配禁令 |
| IN-02 | 常驻 Token 与知识新鲜度靠「按需检索 + 权威外链」解耦 | F-041、F-047、F-052；F-051、F-053 | 「塞进 SKILL.md 更保险」是反的：一次发布就过期 | 常驻只留路由；事实外链；版本锚集中一处 |
| IN-03 | 收益以时间/Token 为代价，所以「拒绝域 + 有无对照」是 Skill 的一部分 | F-042、F-056；F-032、F-035（单源）、F-039、F-040、F-046、F-053 | 「能装就全开」会把成本藏起来 | 写正向触发+不适用；同任务有/无对照 |
| IN-04 | 二手转述存在层级滑移：宿主运行时行为被写成 Skill 规范 | F-057、F-045、F-052、F-046；F-051、F-058 | 「官方点名+实测截图」不等于可照抄规格 | 四层口径标注，规范只认 SKILL.md 原文 |

完整四元组与事实→洞察→模式映射见 [知识地图](../../../../../docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/references/knowledge-map.md)。

---

## 3. 模式与可复用技能（E 阶段）

### 模式：克制式 Skill 写法（Restraint Skill Authoring，L1）

| 要素 | 摘要 |
|---|---|
| 六步 | ① 触发与拒绝域 → ② 常驻最小化（描述 ~200 tokens 量级） → ③ 按需检索/外链（search→retrieve→verify；写前必抓文档） → ④ 版本与失效护栏（当前模型/SDK/禁用清单/替换规则） → ⑤ 反反射清单+交付前自检 → ⑥ 有/无对照+版本锚 |
| 七反模式 | 百科全书式 SKILL.md／只写正面不写禁令／没有拒绝域／示例写死旧模型旧 SDK／只测有不测无／不锁版本不复检／把宿主行为写成规范 |
| 四问检验 | description 能否独立判断触发？删正文靠检索还能用吗？上游升级只改一处够吗？有无对照可复跑吗？ |
| 迁移 | Agent 接快速演进第三方系统；团队内规范 Skill；UI/前端视觉规范；合规审查清单 |
| 成熟度 | **L1**（单篇文章 + 三仓写法观察，无独立复现）。升级 L2 条件：≥2 个独立 Skill 完成有/无对照并复现收益 |

### 原生 Skill：`skill-restraint-authoring`

- 路径：`.agents/skills/skill-restraint-authoring/SKILL.md`（v1.0.0，writes-state: false，只输出建议与命令，不安装、不改本机配置）。
- 四模式：写 / 审 / 压 / 测；含决策树、六步模板、7 条 Gotchas、7 项安全清单、错误处理与变更记录。
- 质量门：`check-skill-quality.py --path .agents/skills/skill-restraint-authoring --score --threshold 100` → **100/100，exit 0**。

---

## 4. 对抗审查（V 阶段）

四视角（魔鬼代言人 3 / 新人 3 / 老板 3 / 未来 2 + 驳回 1）：12 条，**采纳 10、部分采纳 1、驳回 1**；V 门 PASS。

主要修正：
1. 评测统一写「官方公开评测（厂商自评）」并注明无第三方复现（A-01）；
2. 模式定义从「短」改为「常驻最小 + 事实外置」，补两类 Skill 对比（A-02）；
3. 作者实测数字统一标单源（A-03）；
4. 00 增术语表、01 独立成安装与宿主矩阵页、index 增口径图例（A-04/A-05/A-06）；
5. 05 增「企业落点」（存储副作用），04 增遥测与关闭方法（A-07）；
6. 07 增评测覆盖边界、官方措辞边界与许可（A-08/A-09）；
7. 06 增保鲜机制，全部 frontmatter 设 `stale_after: 2027-03-15`（A-10/A-11）；
8. 驳回「必须本机安装实测」：本包定位知识沉淀与写法解剖，不安装未验证工具（A-12）。

完整 12 条见 [V 审查记录](../../../../../docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/references/adversarial-review.md)。

---

## 5. 交付物与登记（C 阶段）

| 项 | 路径 | 数量 |
|---|---|---|
| OKF 知识包 | `docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/` | 18 个 md：index + README + log + 概念 8 篇 + 概念 README + references 5 篇 + references README |
| 原生 Skill | `.agents/skills/skill-restraint-authoring/SKILL.md` | 1 个（v1.0.0） |
| Skill TOML 镜像 | `.meta/toml/.agents/skills/skill-restraint-authoring/SKILL.toml` | 1 |
| 知识包 TOML 镜像 | `.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/` | 15 个（8 概念 + 5 reference + index + log；README 不镜像） |
| 源报告 | `docs/retrospective/reports/research/knowledge-content/retrospective-gemini-official-skills-20261215.md` | 1 |
| 导出副本 | `docs/retrospective/reports/research/exported/gemini-official-skills-milestone-retrospective-20261215-v1.0.md` | 1 |
| 导出清单 | `docs/retrospective/reports/research/exported/export-manifest-gemini-official-skills-20261215.txt` | 1 |
| 报告 TOML | `.meta/toml/docs/retrospective/reports/research/{knowledge-content,exported}/...` | 2 |
| 知识索引 | `docs/knowledge/index.md` 首页行；`docs/knowledge/ai/ai-engineering/index.md` 列表行 + toctree | 2 处 |
| 报告索引 | `knowledge-content/index.md`、`knowledge-content/README.md`、`exported/index.md` | 3 处 |
| Skill 登记 | `README.md`、`02-skills.md` 各 1 行 + 计数；`CHANGELOG.md` 条目；TOML | 4 面 |

---

## 6. 导出与登记

- 导出副本：[gemini-official-skills-milestone-retrospective-20261215-v1.0.md](../exported/gemini-official-skills-milestone-retrospective-20261215-v1.0.md)（frontmatter 的 `id` 与 `x-toml-ref` 重绑到导出绑定，正文与源报告一致，末尾附导出说明）
- 导出清单：[export-manifest-gemini-official-skills-20261215.txt](../exported/export-manifest-gemini-official-skills-20261215.txt)
- 相对链接调整数：0（源报告与导出副本同为 `reports/research/` 下的兄弟目录）

---

## 7. 自检

- G1：60 条事实逐条保持信源原义；因果/评价表述改写为「称／主张／写道」；因果推断只出现在第 2 节。
- G2：IN-01～IN-04 每条含陈述／证据／反常识／行动／强度（机制层标 `[官方相证]` 或 `[单源假设]`）。
- G3：P-01 含触发场景／六步／七反模式／四问检验／迁移表／成熟度；Skill 含四模式、Gotchas、安全清单。
- G4：知识包 18 个 md；概念页均在 2,986～4,297 字符原子化门内；索引双登记；四处 Skill 登记。
- V：四视角 12 条全部裁决并回写。
- UTF-8 无 BOM、纯 LF；frontmatter 按禁止字段表裁剪。

---

## 8. 结论与未闭合项

- 本任务以「1 篇公开文章 + 3 个官方仓库 + 1 份发布前快照」落盘为 OKF v0.2 知识包：60 条事实三组分账、4 条洞察、1 个 L1 模式、8 篇原子教程、1 个原生 Skill、17 项声明核验。
- 真实增量不是「知道了有 4 个 Skill」，而是两条判据：**写法比 Skill 本身更可迁移**（常驻最小 + 事实外置 + 有无对照），**二手转述必须分四层**（官方 README / SKILL.md 原文 / 宿主运行时 / 作者实测）。
- 未闭合项：① Antigravity 内置生图工具说明原文未取到（F-057）；② 「512K vs 1M」上下文文档矛盾未核验（F-014）；③ 跨宿主（Qoder/Pi Agent）效果未核验；④ 官方博客正文未打开（S07）；⑤ 本包未安装实测四个 Skill；⑥ 模式与 Skill 为 L1 单案例推导，无独立复现。以上保持原状，不以补写推测内容的方式「做绿」。

---

> **导出说明**：本文件是导出副本。frontmatter 的 `id` 与 `x-toml-ref` 重绑到导出绑定；正文与源报告逐字一致（源报告：`docs/retrospective/reports/research/knowledge-content/retrospective-gemini-official-skills-20261215.md`）。导出时间 2026-12-15，版本 1.0，清单见同目录 `export-manifest-gemini-official-skills-20261215.txt`。
