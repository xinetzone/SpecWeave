---
id: "gemini-official-skills-wiki-02-frontend-design"
type: Concept
title: "02 gemini-frontend-design：用「禁止清单」把页面从 AI 模板里拽出来"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/02-frontend-design.toml"
status: "draft"
stale_after: "2027-03-15"
generated: "2026-12-15"
source: "https://github.com/google-gemini/demolab | https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ"
sources:
    - id: github-demolab
    - id: wechat-article
category: "ai"
tags: ["Gemini Skills", "gemini-frontend-design", "前端设计", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
summary: "gemini-frontend-design 的 5 节规范、反模板禁令清单、条件式生图与截图自检；说明文章三处表述与仓库原文的差异。"
---

# 02 gemini-frontend-design

> **一句话**：它的有效部分不是「教你配色」，而是一整页**禁止项**——不许胶囊标签、不许 50/50 分栏、不许每屏一个强调色 CTA、不许用装饰性 kicker——把模型从默认模板里拽出来，最后再要求「工具可用时」截图自检。

- 归属：`google-gemini/demolab`（Apache-2.0）｜`skills/gemini-frontend-design/SKILL.md`
- 实测：245 行、15,982 字节、5 节（F-043）
- 官方评测：对比无 Skill 偏好率 67%，对比流行第三方前端设计 Skill 75%（F-040，厂商自评）
- 同仓库另有 `nano-banana-parallax`（2026-12-08 新增，面向 Nano Banana 3 的视差站），文章未提（F-037）

## 1. 五节骨架：每节在拦什么

| 节 | 要求 | 拦住的默认反射 |
|---|---|---|
| §1 视觉方向 | 有明确风格就照做；没有就从主题的真实材料/环境/受众提取配色与版式节奏；**不要自动落到**暖米色+铁锈红、或深蓝灰+霓虹紫；桌面导航保持单行且品牌字样强于菜单项 | 「一提到手作/温暖就米色赤陶」的套路配色；多行导航 |
| §2 首屏格式 | 新闻/博客/文档/搜索/工具类**直接进内容**，不放大横幅；只有品牌/产品/活动类才做 hero；hero 不做 50/50 分栏，不放 3–4 列 KPI 数据条；支持文案克制（≤1–2 行） | 「任何页面都先来一块 100vh banner」；数据条塞底 |
| §3 图像与动效 | 图像能加分且**存在生图工具（如 `generate_image`）**时：生成并存项目内相对路径、每项一个独特视觉、匹配宽高比；**没有生图工具**就用内联 SVG/CSS/Canvas 或用户素材，不许猜外链、不许写本机绝对路径 | 用外链图或 emoji 凑数；一图多用 |
| §4 UI 与文案反模式 | 不堆装饰性胶囊/徽章/标签；不以 `01`/`02` 或罗马数字做标题前缀；不用假的 `LIVE`/`SCROLL` 装饰；标题讲利益点而非参数；正文与列表同一字号（最多 2 字族、正文最多 3 字号档，hero 与品牌词例在外） | 每屏一个圆角胶囊标签、大数字、em dash |
| §5 交付清单与整页审查 | 交付前逐项打勾；**"When browser or screenshot tools are available"** 起本地服务，截桌面首屏 + 滚动到折叠线以下 + `390x844` 移动端，直接看截图，修完再交 | 写完不渲染就交付；只看桌面不看手机 |

## 2. 文章说对了什么、说过头了什么

| 文章说法 | 仓库原文 | 结论 |
|---|---|---|
| 「最后一步强制整页视觉验收，必须起服务截图」 | "When browser or screenshot tools are available... capture... and inspect"（F-045） | **有条件通过**：动作一致，但限定词是「工具可用时」，不是「强制」 |
| 「会自动调用 Nano Banana 2 生图」+ 英文工具说明 | 三个仓库均无该句与「调用 Nano Banana」规则；第 3 节只写「如 `generate_image`」的条件式动作（F-044、F-057） | **单源／未核验**：那是 Antigravity 宿主内置工具的描述，不是本 Skill 规范 |
| 「生成了 8 张配图（龙门石窟、白马寺…）」 | 无对应记录（F-031 属作者自述） | **作者实测**，不可复核 |
| 盲测 67% / 75% | README 原文一致（F-040） | **通过** |

## 3. 怎么用（把它的判据喂给提示词）

1. **先说清页面目的与受众**：是落地页、工具还是文档？这决定 §2 是否该做 hero。
2. **给一个明确的风格约束**（若你有品牌色/字体/年代/克制度）；不给时它会从主题材料里推，但仍建议给 1 个反面约束（如「不要米色赤陶」）。
3. **只给真实素材**：图片、文案、产品资料；没有的让它按 §3 走内联 SVG 或生图，不要塞占位外链。
4. **接受「交付前审查」这一步**：如果宿主支持截图/浏览器工具（如 Antigravity 内置浏览器），它会把首屏、滚动区、手机端都看一遍；在无截图工具的宿主里，这一步会退化为文本清单——此时建议人工补看。
5. **和 modern-web-guidance 搭配**：前者定视觉方向、后者管交互写法（`<dialog>`、Popover 等），冲突时各管一半（F-028）。

## 4. 边界与反模式

- **不适用于**：纯后端、纯数据脚本、CI 配置——没有界面可审。
- **最常见误用**：只装 Skill 不给任务上下文，期待它凭空产生「高级感」；它给的是约束与检查表，不是审美品味的替代品。
- **注意竞品与宿主**：官方评测是 Gemini 4 上的偏好率；换模型或换宿主的收益未核验（F-040）。
