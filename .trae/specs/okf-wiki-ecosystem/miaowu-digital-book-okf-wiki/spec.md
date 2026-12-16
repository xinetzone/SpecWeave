---
name: "miaowu-digital-book-okf-wiki"
status: "completed"
created: "2026-12-16"
mode: "seven-concepts"
---

# Spec：秒悟 Meoo 数字图书 Skill 教程 → OKF Wiki + Skill + 报告

## 目标

以微信公众号「秒悟Meoo」2026-11-26 公开文章《满屏文字的电子书，还能这样读？》为唯一事实源，执行 `seven-concepts-cmd`（知识沉淀场景 R→I→E→V→C）：

1. 产出一个 OKF v0.2 知识包（`status: draft`，单源厂商教程）；
2. 萃取可复用原生 Skill（`.agents/skills/book-to-interactive-reading/`）并完成四处登记；
3. 导出复盘报告与索引登记；
4. 落盘 spec 四件套并同步全量索引计数。

## 内容敏感度预检（步骤 2.3）

- 来源：`https://mp.weixin.qq.com/s/rHffnvDh6qf3h6XVFFzHcg` — 公开微信公众号文章，无 `share?code=`/`token=` 等访问控制参数，非企业内网。
- 判定：**公开内容（Public）** → 标准工作流；Spec 目录 `.trae/specs/okf-wiki-ecosystem/miaowu-digital-book-okf-wiki/`，产出物入根 `docs/` 与 `projects/awesome-okf-xs/` 既有知识包区。

## 原文与核验口径

| 项 | 值 |
|---|---|
| 标题 | 满屏文字的电子书，还能这样读？ |
| 账号 | 秒悟Meoo（`gh_56db2b150d94`，alias `Ali_Meoo`） |
| 发布时间 | 2026-11-26 18:08（`ct=1795687715`，UTC+8） |
| 体量 | 约 1,825 字符 / 33 段 / 11 图；无 h1–h3 标题；无作者署名 / 广告标注 |
| 信源 | S1（文章，唯一事实源）+ S2–S5（Meoo 官方文档：skills / skill-marketplace / web-apps / pricing）+ S6（同库 product-guide）+ S7（Global Storybooks《数数动物》CC BY 3.0） |
| 核心结论 | 三款数字图书 Skill（少儿绘本 / 文学名著伴读 / 人文社科图书）；示例《数数动物》听读 / 知识卡 / 小游戏三层同源；七步流程（选书型 Skill → 附资料 → 一句需求 → 按页序/章节整理 → 素材生成与登记 → 预览前缺项检查 → 预览三查）；体验壳复用只换内容 |
| 核验结果 | 20 项 P0：**12✅ 8⚠️ 0❌**（三款 Skill 名称未见官方文档；图书 Skill 机制仅源文；阅读原文为跟踪域名；手册需扫码获取；模型未披露；材料规则仅源文；交互仅截图；授权提醒仅一句） |

## 交付物清单

| 类型 | 路径 |
|---|---|
| OKF 知识包 | `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-digital-book-guide/`（index/log/insights/patterns + concepts 6 篇 + references 3 篇 + 两级 index，共 15 文件；不设 `examples/`） |
| 原生 Skill | `.agents/skills/book-to-interactive-reading/SKILL.md` + `.meta/toml/.agents/skills/book-to-interactive-reading/SKILL.toml` |
| Skill 四处登记 | `.agents/skills/README.md`、`.agents/contract/capability-registry/02-skills.md`、`.agents/skills/CHANGELOG.md`、`.meta/toml/.../SKILL.toml` |
| 复盘报告 | `docs/retrospective/reports/research/knowledge-content/retrospective-meoo-digital-book-20261216.md` + 伴生 TOML + 同目录 `README.md` / `index.md` 登记 |
| 索引同步 | 子模块 5 级索引（`miaowu` / `ecosystems` / `jishu/ai` / `jishu` / `bundles/index`）+ `doc/index.md` + `README.md` + `doc/bundles-knowledge-system.md` + `doc/_search/okf-userdict.txt` |
| spec 四件套 | 本目录 `spec.md` / `facts.md` / `review.md` / `tasks.md` |

## 验收标准

1. 60 条事实编号连续、可回指原文；每篇概念文档中的 `F-` 引用存在于台账；核验表 20 项；
2. 知识包 15 文件齐备，frontmatter 带 `generated`/`verified`/`stale_after`/`sources`；`concepts/index.md` 与 `references/index.md` 引用 6+3 文件；
3. 子模块四项门禁通过（check-bundles-index / check-toctrees / check-utf8 / check-asset-baseline）；
4. Skill 质量门 100/100（`--score --threshold 100`）且登记面通过（`check-skill-registration.py`）；
5. 链接门通过（`check-links.py --path <bundle> --check-frontmatter-paths`）；
6. 报告与索引入口正确、相对链接可达；
7. 按共享工作树策略提交：只提交本任务产出，不扫入并行会话的在途改动。

## 非目标

- 不实测 Meoo 平台账号侧能力（需登录）；不把源文未给的效果/成本/耗时写成结论；
- 不把模式独立入方法论模式库（本轮仅在 bundle `patterns.md` 交付，L1-draft）；
- 不修改并行会话正在编辑的文件内容，不触碰其他会话的产出。
