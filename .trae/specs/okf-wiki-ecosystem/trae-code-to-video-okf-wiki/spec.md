---
status: "in_progress"
version: "1.0"
---

# TRAE 官方教程《CodeToVideo：如何用 TRAE 生成视频》→ OKF Wiki 教程 Spec

## Why

微信公众号「TRAE.ai」2026-12-16 20:09 UTC+8 发布原创文章《CodeToVideo：如何用 TRAE 生成视频》（`ct=1797422940`），正文 7,187 字符 / 130 个非空段落 / 27 张图 / 3 张表格，作者署名「小菠，TRAE 用户运营」。文章给出：① Code-To-Video 定义与和视频模型的对比（火车进站晚一秒例子）；② 六类可做视频（知识讲解、数据可视化、产品演示与界面动效、场景模拟与还原、叙事动画短片、音乐视觉与创意动效）；③ TRAE 中三种生成方式（提示词生成 30 秒产品介绍片 / 剪映插件三平台竖屏版 / 漫剧创作工具短剧）；④ 五条提效技巧与三款 Skill；⑤ 第五期官方训练营信息。

按 `seven-concepts-cmd`（R→I→E→V→C 知识沉淀链路）转化为 OKF v0.2 知识包，归入 `jishu/ai/ecosystems/trae/` 分组，并萃取可复用 Skill 与模式、导出复盘报告。

## 内容敏感度预检

**结论：公开内容（Public）**。信源为公开发布的微信公众号文章，URL 不含 `share?code=`/`token=` 等访问控制参数，无登录墙；Python `urllib` + 浏览器 UA 取到完整正文（HTTP 200，正文 7,187 字符）。→ 标准工作流，spec 位于 `.trae/specs/okf-wiki-ecosystem/`，产出物位于 `projects/awesome-okf-xs/doc/bundles/`、`.agents/skills/`、`docs/retrospective/`。

## 归属判定

**结论：`jishu/ai/ecosystems/trae/trae-code-to-video/`**（⚙️ 技术域 / AI 与大模型 / 厂商与开源社区生态 / TRAE Community 生态）

| 候选位置 | 判定 | 理由 |
|---|---|---|
| `jishu/ai/ecosystems/trae/trae-code-to-video/` | ✅ 采纳 | 同分组已有 TRAE 官方教程/资讯束（trae-one-click-deploy、trae-weekly-update-20261115、trae-agent-camp-01/02）；本文是 TRAE 官方视频生成教程 |
| `jishu/ai/practice/` | ❌ 排除 | 该处为工程实践与行业洞察；本文是单平台教程文拆解 |
| `jishu/ai/products/` | ❌ 排除 | 该处为面向终端任务的 AI 产品工具 |
| 新建分组 | ❌ 禁止 | 单篇教程文不允许新建分组 |

### 同主题查重

全库检索 `CodeToVideo|Code-To-Video|代码生成视频|Remotion|HyperFrames`：无同名或同主题束；同分组有 `trae-agent-camp-01/02`（往期训练营笔记）、`trae-one-click-deploy`（部署公告）、`trae-weekly-update-20261115`（周报），`miaowu-vibe-video-playbook`（Meoo Vibe 视频指南）与 `miaowu-remix-video`（二创短视频分时段提示词）在视频主题上互补（它们偏 Meoo 平台内视频/二创，本束偏「代码渲染 vs 视频模型」与 TRAE 三路线）→ 新建 bundle。

## 骨架判定（操作可复现性两问）

1. 源文是否有读者可照做的安装/配置/代码/实测流程？→ **部分**：有 4 段自然语言提示词、1 道测试题与插件点击流程，无可运行代码/命令/配置文件。
2. 这些流程是否经作者实测、具备可复现性？→ **否**：示例页面链接抓取超时、成片未提供公开链接、27 张图未 OCR、插件未实机走查。

第 2 问为「否」→ **不设 `examples/`**。骨架：`index.md + log.md + insights.md + patterns.md + concepts/（7 篇 + index）+ references/（article-source / verification / knowledge-map + index）`，共 16 文件。

## 事实与核验口径

- 59 条编号事实（page_fact 14 / author_claim 45），F-001–F-059；12 条构造物 T-001–T-012；
- 25 项 P0 核验：17 ✅ / 8 ⚠️ / 0 ❌；
- 外部旁证覆盖 Manim/3Blue1Brown、Remotion、HyperFrames、Seedance 2.5、Simon Willison 鹈鹕测试、4 个案例作品与训练营星期；插件上架与功能清单、示例页面/成片、热度数字、训练营报名细节为源文单源或未采集（核验项 18–25 ⚠️）；
- `status: draft`（厂商官方教程 + 插件功能单源 + 示例未实跑）；`stale_after: 2027-03-16`。

## 交付物

| 类型 | 位置 |
|---|---|
| OKF 知识包 | `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/`（16 文件） |
| 原生 Skill | `.agents/skills/code-to-video-route-gate/SKILL.md`（v1.0.0，质量门 100/100，四处登记 + TOML 镜像） |
| 模式 | `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/patterns.md`（L1-draft） |
| 复盘报告 | `docs/retrospective/reports/research/knowledge-content/retrospective-trae-code-to-video-20261217.md` + TOML 镜像 |
| Spec | `.trae/specs/okf-wiki-ecosystem/trae-code-to-video-okf-wiki/`（spec / facts / tasks / review） |
