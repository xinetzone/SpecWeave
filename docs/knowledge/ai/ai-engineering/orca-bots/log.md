---
id: "orca-bots-log"
type: Log
title: "Orca Bots 教程更新日志（log）"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/log.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
---

# Orca Bots 教程更新日志（log）

## 2026-12-10

作为首个版本创建本 Orca Bots 教程 bundle（采集会话 `sc-20261210-orca-bots`）。

- **信源**：公众号「AI开源无界」推文《Orca 再次封神！》（`wechat-article`）+ 官方文档站 4 页（`orca-docs` / `orca-docs-bots` / `orca-docs-connectors` / `orca-docs-security`）+ GitHub 仓库与 REST API（`github-repo` / `github-api`）+ 官方 Changelog（`orca-changelog`），共 8 个来源。
- **结构**：bundle 根 `index.md` + `concepts/`（10 篇概念教程）+ `references/`（source-manifest / facts / verification / knowledge-map）+ `examples/`（2 篇）+ `log.md`。
- **事实清单**：F-001~F-137（137 条）——文章断言 49 + 官方核验补充 50 + 安全与权限模型 32 + changelog 时点补充 6。
- **P0 核验**：23 项声明 ✅ 15 / ⚠️ 7 / ❌ 1。❌ 为 F-044「整个链路都留在你自己手里」，与官方 Orca Cloud 中转架构冲突。
- **内容敏感度**：公开（Public）——`mp.weixin.qq.com/s/` 无 token/code/邀请码，按启动协议步骤 2.3 判定。

### 方法论编排（seven-concepts-cmd 场景 4）

按决策树识别为**场景 4 知识沉淀**，链路 R → I → E → V → C：

| 阶段 | 产出 |
|------|------|
| **R** 复盘 | source-manifest.md（8 来源登记）+ facts.md（137 条事实）+ verification.md（23 项 P0 核验） |
| **I** 洞察 | knowledge-map.md：三层结构 + M-1~M-5 机制假设 + I-1~I-5 四元组洞察 + T-1~T-8 可迁移实践 |
| **E** 萃取 | concepts/ 10 篇 + examples/ 2 篇 + bundle index |
| **V** 对抗审查 | 4 视角审查，采纳 6 条修正（见下表） |
| **C** 原子提交 | 本次为首次创建，无前置提交可比对；提交前跑门禁 |

### 对抗审查（V 阶段 · 四视角）

| 视角 | 发现 | 处置 |
|------|------|------|
| 🔴 魔鬼代言人 | F-044「整个链路都留在你自己手里」与官方 Orca Cloud 中转架构冲突；F-022 的 Sentry/Vercel/Datadog 判「文档未列」不等于「不存在」 | 前者判否并单列 V-13；后者新增 V-23，改为「文档未列 + 连接器范围大于文档所列」，正文加「引用前查 changelog」 |
| 🟢 新人 | 术语门槛高：worktree、CLI Agent、MCP、提示注入未解释 | 00 篇补「支持的 Agent」清单与 Gemini CLI 双源说明；01 篇补 worktree 是并发支点的解释；08 篇补提示注入两层区分 |
| 🟠 老板 | 缺成本口径与「值不值得装」的判据 | 05 篇补自主行为的订阅消耗提醒；09 篇补成本口径表、三问速判、四类不建议用 |
| 🔵 未来 | 文档站可能滞后于 changelog，教程会过期 | 新增 V-21（手机群组 post 冲突）、V-22（Gemini CLI 双源）、V-23（连接器范围），facts 补 F-132~F-137；00 篇加「文档站写的就是最新行为」误判行 |

**V 门通过记录**：4 视角覆盖、审查意见 6 条、采纳 6 条修正（全部落到正文或核验表）。

### 机械审计记录

| 审计项 | 方法 | 结果 |
|--------|------|------|
| F 编号连续性 | 脚本解析 facts.md 表格首列，比对区间 | F-001~F-137 连续，**缺号 0** |
| 引用有效性 | 扫描全部 md 的 `[F-xxx]`，比对已登记集合 | **悬空引用 0** |
| 断链 | 解析全部相对链接与 toctree 条目，校验目标存在 | **断链 0** |
| 字符数门 | concepts 逐篇测字符数，对照 500–5000 门（基线：范本最大 4810） | 10 篇全部在门内 |
| 引用语法完整性 | 扫描 `F-xxxF-yyy(` 形式的压缩损坏 | 发现 21 处并全部修复，复验 0 残留 |
| 计数口径一致 | facts 计数表 ↔ 各 index ↔ bundle index ↔ verification 摘要 | 已同步为 137 / 49+50+32+6、23 项核验 |
| 门禁基线 | 先在范本 `dsh-context/` 测 `check-frontmatter.py` | 范本存量 13 错 / 17 警告；本包 21 文件 **0 错 0 警告** |

### 原子化调整（E 阶段后）

初稿 concepts 为 7 篇，其中 5 篇超 5000 字符门。按原子化原则拆分并全量重编号为 10 篇：

| 调整 | 原因 |
|------|------|
| `02-connectors-and-triggers` → `02-connectors` + `03-connector-setup` + `04-triggers-and-schedules` | 单篇 7908 字符，连接器总览、配置细节、调度语法三类内容耦合 |
| `05-security-model` → `07-security-permissions` + `08-security-enforcement` | 单篇 10445 字符；权限授权与「强制 vs 告知」分界是两个独立主题 |
| 上线检查清单从 08 篇移出 | 与 `examples/02-team-bot-security-review.md` 七关审查重复，改为交叉引用 |

### 质量门通过记录

- **G1（事实无因果词）**：facts.md 137 条为客观陈述，因果判断全部下沉 knowledge-map 的 hypothesis 层 ✅
- **G2（四元组洞察）**：I-1~I-5 各含陈述 / 证据（F 编号）/ 反常识 / 行动 ✅
- **G3（模式可迁移）**：T-1~T-8 中立实践，与具体产品解耦；含适用边界与误读提醒 ✅
- **V 门**：4 视角、6 条意见、6 条采纳 ✅
- **可复现性二问**：两问皆 yes → 建 examples/；但未真机实测，examples 只登记步骤与判据，不伪造截图 ✅

### 已知边界

- 未真机安装运行 Orca，全部为信源层核验。
- 版本强时效：核验时点 v1.4.300（2026-12-09），发布节奏接近每日，`stale_after` 设 2027-03-10。
- 文档站存在时点滞后（V-21 / V-23），引用前须同时查文档站与当前 changelog。
- 未评估 Orca Cloud 合规资质、数据驻留区域与 subprocesser 清单。
