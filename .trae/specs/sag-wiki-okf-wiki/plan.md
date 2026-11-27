# 计划：SAG2 / SAG-Wiki 博文 → OKF 知识包

## 任务

用户请求：`/七概念 全面学习+洞察 <微信文章>，生成 okf wiki 教程`。

- 信源：`https://mp.weixin.qq.com/s/ehM-VehwK1fD4XaCRaTakw`
- 场景识别：七概念「知识沉淀」流程 R→I→E→V→C（附 F 第一性原理追问「为什么砍掉向量反而更准」）
- Skill：`blog-article-to-okf-wiki`

## 阶段 0：预检

- 公开博文（无 code/token/邀请码、无内网域名）→ 标准工作流。
- 产出位置：`projects/awesome-okf-xs/doc/bundles/jishu/ai/products/sag-wiki/`。

## 阶段 R：事实与核验

1. 微信反爬 → browser 取 `#js_content` innerText，全文约 7.6k 字。
2. 登记 F-001~F-059，区分事实/作者观点/厂商自述。
3. 信源距离：第三方评述 + 厂商产品介绍 → 成效数字全部按 P0 处理。
4. 权威源：arXiv 2610.22588 HTML v2（下载全文做表格核对）、GitHub README-CN、CLI/API/MCP 三份中文文档、npm registry、release v0.4.6 资产列表、Karpathy gist、论文参考文献（Almeida 2026）。
5. 结果：20 项 P0 → 15 ✅ / 1 ⚠️ / 4 ❌；7 条勘误。

## 阶段 I：骨架判定

| 两问 | 结论 |
|------|------|
| 有读者可照做的安装/配置/调用流程？ | 是（桌面端安装、npm CLI、`sag` 命令、API 调用） |
| 有版本、输入输出、步骤顺序？ | 是（Node 18+、v0.4.6、命令与退出码、JSON 字段） |
| → 设 `examples/` | 是，三篇（桌面/CLI+Agent/Linux+API） |

归属判定：主线实体是「SAG-Wiki 产品」，落 `jishu/ai/products/`（既有 43 束产品型知识包，名称与语义均匹配）。不新建分组。

## 阶段 E：bundle 生成

顺序：references → concepts → examples → 根 index → 子 index → log。

## 阶段 V：审查与门禁

- 四视角：事实溯源（每条数字挂 F）、结构规范（OKF v0.2 + toctree）、读者可用性（链接逐个 Test-Path）、时效边界（2027-03-31）。
- 机械门禁：手动等效清单 8 项（环境无 `.[doc]` 依赖，不声称 gates 通过）。
- 计数同步：products 43→44、ai 315→316、bundles 757→758 / jishu 559→560 / ai 315→316。

## 阶段 C：提交

1. 子模块 `projects/awesome-okf-xs`：bundle 14 个 md + products/index.md + ai/index.md + bundles/index.md。
2. 主仓库：spec 两文件 + 子模块指针。

## 风险与对策

| 风险 | 对策 |
|------|------|
| 微信反爬取不到正文 | 直接 browser，13/13 经验；取后核对字数 |
| 厂商自报数据当事实 | 正文标「厂商自述/论文自报」，基准章单列可信度评级 |
| 源文硬错误被固化 | 4 条 ❌ 全部在正文改正确值 + 勘误表 |
| API/MCP 设计文档 ≠ 实现 | 正文标注「以安装版本为准」，MCP 单列勘误 |
| 示例未实跑 | 明确标注「可照做流程，未逐条实跑」 |
