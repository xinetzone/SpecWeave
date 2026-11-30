---
okf_version: "0.2"
type: Log
id: "doubao-work-cost-wiki-log"
title: "豆包工作成本知识包生成日志"
category: "platform"
description: "本知识包的生成记录：输入、采集、复算、洞察、萃取、对抗审查、落盘与校验；含未采集清单、幂等重跑规则与已知缺口。"
tags: [log, OKF, seven-concepts, 幂等]
status: "draft"
stale_after: "2027-02-27"
date: "2026-11-27"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（session sc-20261127-doubao-work-cost）"
source: "https://mp.weixin.qq.com/s/iJj4iGo6811C3RcYvRpg-g"
summary: "记录 2026-11-27 一次 R→I→E→V 生成：30 条事实、6 条洞察、1 个模式、10 项复算、8 条对抗意见；官方价格未取得，全部价格标 single-source，状态保持 draft。"
generated_at: "2026-11-27T16:50:00+08:00"
---

# 豆包工作成本知识包生成日志

## 1. 任务

- **用户请求**：`/七概念 全面学习+洞察 <公众号文章>，生成 okf wiki 教程`
- **场景判定**：知识沉淀（R→I→E→V）；未涉及代码变更，C 阶段（原子提交）待用户确认后执行
- **内容敏感度**：公开（公开文章 + 公开官网），产出落 `docs/knowledge/platform/`
- **session**：`sc-20261127-doubao-work-cost`

## 2. 时间线（2026-11-27，Asia/Shanghai）

| 时间 | 动作 | 结果 |
|---|---|---|
| 16:26 | `web_fetch` 抓取源文 | 取得正文（约 4.7KB 文本）；账号"差评X.PIN"、署名"世超" |
| 16:27 | 读取仓库 `AGENTS.md`、`wechat-public-okf`、`seven-concepts-cmd`、`frontmatter` 规范 | 确定 R→I→E→V 链路与 OKF v0.2 字段 |
| 16:28 | `web_fetch` 豆包工作官网、豆包主站 | 均 HTTP 200 但为 JS 空壳，仅得标题 → `not-collected` |
| 16:29 | 浏览器打开 `doubao.com/work` 尝试取正文 | 快照为空（需登录/JS），关闭标签页，不绕过 |
| 16:32 | 复算 10 项声明 | 成立 3、量级/尾差 2、内部张力 2、口径冲突 1、未证实 2 |
| 16:40 | 洞察与模式萃取 | I-01～I-06 + 「任务级成本三拆核算法」 |
| 16:45 | 对抗审查 | 8 条意见全部采纳，返工 5 个文件 |
| 16:50 | 落盘 11 个文档 + 索引登记 | 完成，状态 draft |

## 3. 产出清单

| 文件 | 作用 |
|---|---|
| `index.md` | 结论、导航、六条洞察、证据边界 |
| `concepts/01-agent-cost-anatomy.md` | Agent 为什么烧 token；平方级成本公式；四个放大器 |
| `concepts/02-pricing-decomposition.md` | 三层计费；四案例复算；0.01 vs 10% 冲突；免费三来源 |
| `concepts/03-reading-benchmark-articles.md` | 五个口径、七个软文信号、三级证据表 |
| `concepts/04-selection-and-budget.md` | 任务画像、月度预算、补贴台账、迁移成本、五类风险 |
| `concepts/05-patterns-and-antipatterns.md` | 模式卡、8 条反模式、一页清单 |
| `references/facts.md` | F-001～F-030 |
| `references/source-inventory.md` | S01～S04 与未采集清单 |
| `references/verification.md` | V-01～V-10 |
| `references/adversarial-review.md` | 8 条攻击与回归 |
| `log.md` | 本文件 |

## 4. 校验

- `check-links.py --path docs/knowledge/platform/doubao-work-cost-wiki --check-frontmatter-paths`：**通过**——11 个 Markdown 文件、25 条本地引用全部存在、11 个文件的 frontmatter 路径字段有效；7 条散文化 `source` 描述按规则跳过（非路径形态）。
- 脚本运行备注：本机 Python 处于隔离模式（`PYTHONPATH` 不生效），需用 `runpy` 注入 `.agents/scripts` 与 `lib` 后执行；不影响校验结果。
- Frontmatter：11 个文件 YAML 均可解析，均含 `type`。
- 计数：11 个 Markdown 文件（1 index + 5 concepts + 4 references + 1 log）；F 30 条（F-001～F-030，无重复）、I 6 条、V 10 条、A 8 条。

## 5. 已知缺口

1. **官方价格不可达**：S03/S04 为 JS 渲染，未取得 68 元/9000 积分的原始页面；所有价格 `single-source`。
2. **对比对象匿名**：同类 Agent 价格无法复核，只能作"作者估算"引用。
3. **福利条款未证实**：30 天体验、签到 200、累计 8800 均以官方活动页为准，且默认随时到期。
4. **签到算术不闭合**：$200 \times 30 = 6000 < 8800$，文章未解释差额来源（V-03 附注）。
5. **未做平台实测**：本包不含任何自跑账单，方法可复用但数字需读者自测。

## 6. 幂等重跑规则

1. 先读本 `log.md` 与 `references/facts.md`，按 canonical URL 与 F 编号匹配。
2. 新增事实追加编号（从 F-031 起），**不得重排**既有 F。
3. 价格更新时：改 `facts.md` 对应行 + `verification.md` 对应 V 行 + index 摘要，三处同步；`log.md` 追加一行。
4. 若取得官方 P0 价格：升级相关事实级别，重跑 V-01～V-05，通过后可把 `status` 升为 `verified` 并更新 `last_verified`。
5. 索引登记不重复追加：`docs/knowledge/index.md` 与 `platform/index.md` 各只保留一行。

## 7. 下一步（建议，未执行）

- 用个人账号跑 3 个同验收任务，记录积分明细，补齐 P0 证据；
- 若拿到账单，替换第 5 节的"未做平台实测"缺口，并把 02 的复算升级为实测；
- 决定是否执行 C 阶段原子提交（当前未提交，等待用户确认）。
