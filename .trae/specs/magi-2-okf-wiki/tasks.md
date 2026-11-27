# MAGI-2 OKF Wiki 教程 - 任务分解（tasks）

> 工作流：`blog-article-to-okf-wiki` v1.0.0 七阶段 + `seven-concepts` 知识沉淀链路（R→I→E→V→C）。

## 阶段 0：内容敏感度预检

- [x] T0-1 判定信源级别：`mp.weixin.qq.com/s/JkZM9...` 无 `share?code=`/`token=`，公开内容 → 标准工作流。
- [x] T0-2 确认产出位置：公开内容 → spec 入 `.trae/specs/magi-2-okf-wiki/`，bundle 入 `projects/awesome-okf-xs/doc/bundles/jishu/ai/models/magi-2/`。

## R 阶段：信源获取与事实登记

- [x] T1-1 微信反爬预判：直接 browser 提取 `#js_content` innerText（5375 字），核对标题/账号/发布时间。
- [x] T1-2 拉取官方一手源：`sand.ai/blog/magi-2/`、`sand.ai/blog/magi-2-preview/`、`sand.ai/research`、`sand.ai/`、`libtv.com`、GitHub 组织仓库页。
- [x] T1-3 登记 F-001~F-045 事实（page_fact / author_claim / verified 三类），双份写入 spec `facts.md` 与 `references/article-source.md`。
- [x] T1-4 P0 核验：参数/时长/素材数/价格/渠道/开源计划/发布时间/榜单共 15 项，逐项落 verification.md。
- [x] T1-5 勘误四张清单：日期版本、成效溯源、口径对照（刊例价 vs 积分年卡）、引文逐字。
- [x] T1-6 受限源记录：platform.sand.ai（WAF）、vidmuse.ai（Cloudflare）、AA 榜单（CSR）标注未直接核验。

## I 阶段：骨架判定与知识拆分

- [x] T2-1 操作可复现性两问：①有可照做的安装/配置/调用流程？无。②流程经作者实测且可复现？仅提示词，无参数/接口。→ 两问均否，**不设 examples/**。
- [x] T2-2 三层知识拆分：事实层（00）→ 机制层（01/02）→ 迁移层（03/04/05）。
- [x] T2-3 归属决策：`jishu/ai/models/`（与 odyssey3 / mainecoon / audiox-turbo / minit2i 同组），不新建分组。
- [x] T2-4 知识地图与 3 条四元组洞察写入 `references/knowledge-map.md`。

## E 阶段：bundle 生成（信源先行）

- [x] T3-1 `references/article-source.md`（博文事实清单，F 双份之一）。
- [x] T3-2 `references/verification.md`（P0 核验 + 勘误 + 口径）。
- [x] T3-3 `references/knowledge-map.md`（三层地图 + 洞察 + 两问判定）。
- [x] T3-4 `concepts/00-overview.md` ~ `05-market-and-pricing.md` 共 6 篇。
- [x] T3-5 各级 `index.md`（bundle 根 / concepts / references）最后写。
- [x] T3-6 `log.md` 记录生成链路与门禁状态。

## V 阶段：对抗审查与索引收尾

- [x] T4-1 四视角审查（事实溯源 / 结构规范 / 读者可用 / 时效边界），采纳修正见 `log.md`。
- [x] T4-2 双份 F 编号正则比对（`^\|\s*F-(\d{3})\s*\|`）。
- [x] T4-3 三级 toctree 完整性 + 条目 Test-Path。
- [x] T4-4 相对链接全量可达性检查；`file:///` 零出现。
- [x] T4-5 四级计数同步：models 13 / ai 316 / jishu 560 / total 758。
- [x] T4-6 UTF-8 严格 roundtrip、敏感路径扫描、frontmatter 必填字段抽查。

## C 阶段：提交（本次不执行）

- [ ] T5-1 子模块 `projects/awesome-okf-xs` 内提交（bundle + 三级索引）。
- [ ] T5-2 主仓提交 spec（`.trae/specs/magi-2-okf-wiki/`）。
- [ ] T5-3 主仓更新子模块指针。

> T5 全部留待用户确认后执行；本次仅落盘，不产生任何 commit。
