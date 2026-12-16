---
status: "completed"
version: "1.0"
---

# 事实台账（摘要）

> 完整台账（含逐条回指与放弃核验清单）见知识包 [references/source-ledger.md](../../../../projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-xiaohongshu-minitool-packaging/references/source-ledger.md)。

## 源文元数据

| 项 | 值 |
|---|---|
| 标题 | （邀测中～）用 Meoo 一键发布小红书小工具！ |
| 账号 | 微信公众号「秒悟Meoo」（`biz=Mzk2NDYyNzEyMw==`） |
| 发布时间 | 2026-11-15 08:11 UTC+8（`ct=1794701460`） |
| URL | https://mp.weixin.qq.com/s/PFuhblOZMXxInsk3Y3Hpuw |
| 体量 | 1,336 字符 / 33 段 / 20 图（20 条 alt 非空）/ 0 条正文链接 |
| 结构 | 导语 + 5 个编号小节（01–05）+ 尾段 |

## 事实分型

| 类型 | 条数 | 编号 |
|---|---|---|
| page_fact | 12 | F-001–F-012 |
| author_claim | 36 | F-013–F-048 |
| 构造物 | 10 | T-001–T-010 |

## 关键主张（F 抽样）

- F-014–F-017：四项前置约束（PC/移动端兼容并分别预览、仅静态网页、ZIP ≤ 10 MB、运行时暂不支持外部服务或数据库）；
- F-019–F-021：首次发布需先完成应用发布再在「已发布」面板点「发布至小红书」；已发布直接在「发布」面板点；
- F-025–F-031：打包弹窗二选一（在当前应用打包 / 复制应用并打包 → 新项目「xxx · 小工具」）；
- F-033–F-035：ZIP 文件卡片下载；可选「生成材料」生成笔记草稿与提审材料；
- F-037–F-045：PC 端小红书创作服务平台 → Builder Hub → 小工具 → 上传并部署代码；填名称/简介/图标/封面/权限；手机扫码预览；提交审核；审核通过后发笔记添加；
- F-047–F-048：笔记卡片「用一用」进入；功能仍在测试，后台留言「小红书小工具」开通测试权限。

## 核验（18 项 P0）

10 ✅（元数据、忠实度、受限沙箱纯 Web 与不能直连外网、Builder Hub → 小工具入口、字段规格、扫码预览等）/ 8 ⚠️（10 MB 单源、打包入口现行文档未载、打包方式二选一、生成材料、按钮名逐字口径、「用一用」文案、邀测方式、示例未实跑）/ 0 ❌。详见知识包 [references/verification.md](../../../../projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-xiaohongshu-minitool-packaging/references/verification.md)。
