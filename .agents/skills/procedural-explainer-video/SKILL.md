---
name: procedural-explainer-video
version: 1.0.0
description: "程序化解说视频生产链路：把已校勘的解说词/知识包，用 HTML/CSS/SVG 画面 + Edge TTS 配音 + ffmpeg，做成带字幕的 16:9 解说视频。当用户要「做解说视频」「把文章/知识包做成带配音的视频」「本地生成视频」「不用 AI 视频模型做视频」「视频加字幕配音」「做知识科普视频」「控制旁白节奏与画面排版」时，必须使用此技能。本技能把脚本分句→TTS 实测时间轴→确定性逐帧渲染→转场/字幕/排版验收串成可复跑流程，避免配音越窗、画面文字截断、场景叠影、片头片尾压字幕、响度不合格等静默失效。禁止在无本技能指导下手写几段 HTML 截图拼接后就宣布成片可用。"
argument-hint: "<输出目录> [--stage script|voice|scene|render|verify|all] [--dry-run]"
disable-model-invocation: false
user-invocable: true
paths:
  - ".agents/skills/procedural-explainer-video/**"
title: "程序化解说视频生产链路 (Procedural Explainer Video)"
writes-state: true
origin: local
x-toml-ref: "../../../.meta/toml/.agents/skills/procedural-explainer-video/SKILL.toml"
source: "sc-20261215-daodejing-chapter5（帛书《老子》第五章知识包与 5 分 34 秒配音解说视频；R→I→K→P→M 固定链路，事实 30 条、洞察 5 条）"
---

# 程序化解说视频生产链路

> 把「脚本 + 配音 + 字幕 + 画面 + 验收」做成一条可复跑流水线：**一条实测时间轴，四层同源，帧级抽检**。

## 1. Skill ID

`procedural-explainer-video`

## 2. 功能描述

适用于不调用付费视频生成模型、也不需要实拍素材的解说视频。输入一份已校勘的解说词，输出 16:9 / 1080p / 带配音与字幕的 MP4。

| 段 | 做什么 | 主要产物 | 静默失效 |
|---|---|---|---|
| S 脚本 | 分句、编号、拆分 TTS 文本与屏幕字幕 | `script.json` | 配音与字幕不一致、多音字读错 |
| V 配音 | 逐句 TTS、实测时长、排轴、响度归一 | 逐句 WAV + `timeline.json` | 估算时长导致字幕越窗/画面早切 |
| T 时间轴 | 由实测时长生成句级时间轴，供所有层读取 | `timeline.js` | 多处各写一套时间，改一句全链漂移 |
| R 渲染 | HTML/CSS/SVG 确定性逐帧画面，Playwright 截帧，ffmpeg 管道编码 | `video.html` + MP4 | 文字截断、场景叠影、字幕遮字 |
| Q 验收 | 规格 / 响度 / 抽帧三门 + 转场边界帧 | 验收记录 | 只看中间帧，漏掉转场与片尾问题 |

> **为什么把脚本和渲染拆开？** 先定稿“说什么”和“每句多长”，再决定“怎么画”；反过来先画场景再贴配音，任何一句变长都会引起连锁改版。

## 3. 何时使用

**T0 弱信号**：用户说「做个视频」「把这篇内容视频化」「想配个音」，但未指定必须用 AI 视频模型。

**T1 中信号**：用户给出了分镜、解说词、知识包或文章，要求「生成带配音字幕的 MP4」「做知识科普视频」「做视频论文/解说」。

**T2 强信号**：「用 HTML 做视频」「本地生成解说视频」「不要 AI 视频模型」「按句对齐字幕」「检查转场有没有叠影」——直接进入执行。

**不适用**：

- 用户明确要 AI 生成/图生视频片段 → [ai-video-shot-pipeline](../ai-video-shot-pipeline/SKILL.md)
- 只要音频不要画面 → [tts](../tts/SKILL.md) 或 [local-tts](../local-tts/SKILL.md)
- 只有一句祝福、10 秒竖版节日贺卡 → [classical-festival-video](../classical-festival-video/SKILL.md)
- 只做交付验收 → [procedural-video-delivery-gate](../procedural-video-delivery-gate/SKILL.md)

## 4. 方案选择决策树

```
要把内容做成带配音的视频？
├─ 画面需要真实人物/实拍/复杂运镜，且有视频生成预算？ → 方案一：AI 逐镜生成（ai-video-shot-pipeline）
├─ 已有 ListenHub API Key，且接受外部 API 出片？ → 方案二：ListenHub explainer / tts（云端）
└─ 画面以文字、图表、示意动画、图版为主，要完全可控？ → 方案三：本技能（本地程序化）
      ├─ 需要复杂时间线/组件化？ → 可评估 hyperframes
      └─ 只需要 7–10 个场景、可复跑、零外部视频 API？ → 本技能默认路径
```

> **为什么默认方案三是“零外部视频 API”？** 解说视频的核心成本是“改一句文案就要重生成整段视频”；程序化画面把修改成本压到“改一行 HTML/JS 再重渲”，并且文字与数字由字体渲染，不会糊。

## 5. 输入参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| out_dir | string | 是 | 产出目录；临时中间物放 `.temp/experiments/<YYYYMMDD>-<topic>/`，最终交付复制到 `docs/` 或用户指定目录 |
| script | string | 是 | 解说词（JSON/Markdown），每句含 `id`、`text`（TTS 用）、`sub`（字幕用） |
| voice | string | 否 | Edge TTS 音色，默认 `zh-CN-YunyangNeural` |
| rate / pitch | string | 否 | 语速/音高，默认 `-4%` / `-2Hz` |
| fps | number | 否 | 默认 24 |
| stage | string | 否 | `script` / `voice` / `scene` / `render` / `verify` / `all` |
| dry_run | boolean | 否 | 只输出分句、预估时长、场景清单与抽帧点，不渲染 |

## 6. 依赖与前置准备

- **Python 3.11+**：`edge-tts`（配音）、`Pillow`（纸张/颗粒纹理）、`numpy`（纹理噪声）、`wave`（拼接 PCM）。
- **Node 24 + playwright-core**：启动系统 Edge/Chromium 无头截帧；`npm install playwright-core` 即可，不必下载整套浏览器。
- **Edge**：Windows 常见路径 `C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe`；启动时显式传 `executablePath`，避免 playwright 缓存版本不匹配。
- **ffmpeg 9.x**：编码、`loudnorm`、`ebur128` 验收。
- **字体**：将 `NotoSerifSC-VF.ttf` / `NotoSansSC-VF.ttf` 等复制到 `assets/fonts/` 并用 `@font-face` 本地引用；不要依赖系统字体名，换机易漂移。
- **预检**：确认磁盘剩余空间 ≥ 成片预估体积的 5 倍；确认 `.temp/AGENTS.md` 的落点规则（若存在）。

> **为什么必须本地拷贝字体？** 无头浏览器在不同机器上的系统字体回退不同，标题的换行与宽度会漂移；本地字体是渲染确定性的前提。

## 7. 核心流程

### S0 预检与 dry-run

1. 明确内容敏感度与最终落点；公开成片入 `docs/`，私密/未公开素材入 `.chaos/out/` 或用户指定目录。
2. 运行 `--dry-run`：列出分句数、TTS 文本与字幕差异、场景清单、每段出点前 0.3s 抽帧点、预计帧数与时长。
3. 预览门：向用户展示“分句 + 场景 + 抽帧点”清单；**未确认不进入全片渲染**。

### S1 脚本分句

- 每句一个 `id`（如 `s1_4`），并同时保存 `text`（TTS 用）与 `sub`（屏幕字幕用）。
- 句子长度以 12–35 个汉字为宜；长句按语义拆开，不按字数硬切。
- 标出多音字/生僻字：在 `text` 中换用同音字或白话替身，在 `sub` 中保留正字。
- 字幕换行用 `\n` 显式控制，每行不超过约 30 个汉字。

> **为什么允许 `text` 与 `sub` 不同？** 配音引擎读的是音，观众看的是字：例如“数穷”的“数”应读 `shuò`，可让 TTS 读“硕穷”，字幕仍写“数穷”；“橐籥”可让旁白说“风箱”，字幕/画面保留原词。两者只在“读音辅助”上不同，不能改成两句话。

### S2 配音与实测时间轴

1. 逐句合成（4 并发即可），失败重试 3 次；落盘后校验文件大小 > 1KB。
2. 逐句转 48 kHz 单声道 WAV，用 `wave` 读帧数得到**实测时长**。
3. 排轴：句间 0.28 s、段间 1.05 s、片头 1.6 s、片尾 3.2 s（可按内容调）。
4. 生成 `timeline.json`：每句 `{id, section, text, sub, start, end, duration}`，每段 `{id, start, end, sentences}`。
5. 生成 `timeline.js`：`window.TIMELINE = {...};` 供页面直接读取，避免 `file://` 下 fetch 被拦。
6. 响度：`loudnorm=I=-16:TP=-1.5:LRA=11` 后测 `ebur128`；若低于 -16 LUFS，按差值补 `volume` 并复测（常见一次 loudnorm 落到 -18.2，需 +2.2 dB）。

> **为什么时间轴必须由音频实测反推？** 字数估算与 TTS 实际语速可差 20% 以上；字幕按估算写，必然在长句越窗、短句多停。改配音后必须重生成 `timeline.js`，画面里所有 `data-at="sX_Y"` 自动跟着新时间走。

### S3 画面与字幕

- 画面用静态 HTML 场景 + `window.renderAt(t)` 逐帧计算样式；所有入场元素用 `data-at="<sentence-id>"` 绑定句 ID，禁止写死秒数。
- 字幕层与画面层读取同一 `timeline`：按当前 `t` 找活跃句，透明度随句首尾淡入淡出；字幕遮罩层只随字幕出现，不常驻压暗画面。
- 竖排卷轴/多行文本不要写 `white-space: nowrap`（否则不换行、溢出被裁）；用固定高度 + 正常换行验证行数。
- 浅色场景要切换顶部导航为深色；片尾前把旧场景元素全部淡出，再由不透明 endcard 入场。

> **为什么画面元素绑句 ID 而不绑秒数？** 改一句文案后只需重跑配音与 timeline；若绑秒数，就要人工改十几处延迟，必然漏改。

### S4 转场（最容易翻车）

- **透明场景之间禁止直接交叉淡化**：两场景叠加会出现文字/图形 double exposure（重影），即使每条 opacity 都“正确”。
- 默认采用**淡出至统一墨底 → 淡入下一场**：上一场在边界前 0.55 s 开始淡出、边界时归零；下一场从边界时刻开始 0.55 s 淡入。
- 场景内部明暗切换（如浅色纸面 → 深色警示）也要先清场再入下一层；片尾 endcard 必须等旧元素淡出后再出现。
- 下一场元素不要提前入场；`data-at="scene"` 的入场起点设为“场景开始 + 0.04s + delay”。

> **为什么标准 crossfade 会翻车？** 视觉上“平滑”的前提是两层都是不透明图像；文字层是透明的，交叉淡化等于把两页文字叠在一起。对文字型解说视频，干净切到墨底比“连续叠化”更重要。

### S5 渲染

1. 先渲 10 秒预览，检查帧率、体积、首帧与字幕；预览通过后再全片。
2. 页面通过本地 HTTP 服务加载（不要 `file://`）；Playwright `chromium.launch({headless:true, executablePath: EDGE})`。
3. 逐帧 `await page.evaluate(t => window.renderAt(t), t)` → `page.screenshot({type:'jpeg', quality:95})` → 写入 ffmpeg stdin。
4. 编码参数：`-c:v libx264 -preset medium -crf 20 -tune animation -maxrate 12M -bufsize 24M -pix_fmt yuv420p -r 24`；音频 `-c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart`。
5. 帧数 = `ceil(duration * fps)`；首版 8008 帧、19.5 fps 约 7 分钟，属正常量级。

> **为什么用 JPEG 管道而不是落盘 PNG？** 8000 帧 PNG 可达 18GB；JPEG 95 管道省磁盘、省 IO，对最终 H.264 的观感损失可忽略。先跑 10 秒预览可在 13 秒内验证整条管道。

### S6 验收与交付

- 三门验收（详见 [procedural-video-delivery-gate](../procedural-video-delivery-gate/SKILL.md)）：G-V 规格、G-A 响度/采样率、G-F 抽帧排版。
- **抽帧点必须包含**：每段出点前 0.3s、每个转场边界前后各 1 帧、片尾落版、片头标题。
- 成片与源文件哈希比对；复制到 docs 后 `ffprobe` 复核；运行 `check-links.py` 与 `check-frontmatter.py`。
- 交付物：MP4、SRT、封面、纯旁白音轨、逐句脚本、分镜/制作说明；若落 docs，补 12 个 TOML 镜像与 `x-toml-ref`，再更新索引。

> **为什么数据/规格过了还要看转场帧？** 规格与响度是容器级指标，转场叠影只在像素层出现；只抽中间帧会漏掉边界前后 0.5 秒的全部问题。抽帧点要按失效模式设计，而不是按时间均匀采样。

## 8. 六条硬规则

1. **禁止估算时间轴**：所有 start/end 必须来自实测音频；改一句就重排。
2. **禁止双时间轴**：字幕、场景、动画、QA 全部读同一份 `timeline`。
3. **禁止透明场景叠化**：转场先清场，边界帧必查。
4. **禁止只抽中间帧**：每段出点前 0.3s + 每个转场点。
5. **禁止 TTS 文本与字幕混用**：只允许读音辅助替换，不允许语义改写。
6. **禁止跳过预览门**：10 秒预览通过后再全片渲染。

## 9. 安全检查清单

- [ ] 已确认内容敏感度与最终落点（公开 docs / 私密 .chaos/out / 用户指定目录）
- [ ] 已生成并展示 dry-run 清单（分句、场景、抽帧点、预计时长）
- [ ] `text` 与 `sub` 已区分；多音字/生僻字已标注并有替换策略
- [ ] 每句配音文件存在且大小 > 1KB；61 句等句数与时间轴条数已核对
- [ ] `timeline.json` 与 `timeline.js` 已由同一份音频实测生成
- [ ] 场景元素均绑定句 ID，无写死秒数
- [ ] 浅色场景导航已切深色；字幕遮罩随字幕显隐
- [ ] 转场已按“淡出至底→淡入”实现；旧场景/旧元素在片尾前清场
- [ ] 已先跑 10 秒预览并确认通过
- [ ] 成片已过 G-V / G-A / G-F 三门
- [ ] 已抽帧检查每段出点前 0.3s 与转场边界，无截断/遮挡/叠影/错字
- [ ] 已比对成片与文档副本 SHA-256；链接与 frontmatter 门通过
- [ ] 未执行 git commit；提交授权已交还用户

## 10. 常见错误处理

| 现象 | 可能原因 | 处置 |
|---|---|---|
| 字幕比语音多停约 2 秒 | 用字数估算而非实测时长 | 用 WAV 帧数重排时间轴 |
| 改一句后字幕整体错位 | 字幕/画面各有独立时间表 | 统一读 `timeline.js`，禁止复制时间 |
| 场景切换出现重影 | 透明场景提前淡入 | 改为淡出至底→淡入；检查边界帧 |
| 卷轴/长文本被截断 | 竖排容器 `white-space: nowrap` | 去掉 nowrap，固定高度并验证换行 |
| 浅色场景导航看不见 | 顶部导航颜色固定为浅色 | 按场景切换 `light-chrome` 深色样式 |
| 片尾旧内容透出 | endcard 在旧元素未淡出时入场 | 旧元素加 `data-until`，endcard 延后 |
| 旁白 -18.2 LUFS 而非 -16 | 单次 loudnorm 动态模式未达目标 | 测差值后补 `volume`，再复测 |
| `No module named 'constants'` | 校验脚本的 `sys.path` 缺 `.agents/scripts` | 用 `runpy` 注入 `.agents/scripts` 与 `lib` 后运行 |
| Playwright 找不到浏览器 | playwright-core 与缓存版本不匹配 | 传 `executablePath` 指向系统 Edge |

## 11. Gotchas

1. **文案定稿 ≠ 配音定稿**：TTS 是第一次“朗读校验”，多音字、生僻字、字幕/旁白不一致都在这里暴露。
2. **TTS 文本要能读，字幕要能看**：两者分离，但只允许读音辅助，不允许改句意。
3. **透明层的 crossfade 是视觉陷阱**：文字层交叉淡化 = 叠字；先清场再入场。
4. **每段出点前 0.3s 是黄金抽帧点**：动画末段才暴露排版截断、遮挡与时间不足。
5. **常驻字幕渐变会吃掉片尾**：让遮罩随字幕一起淡出；片尾署名不被压暗。
6. **浅色场景要换导航配色**：`light-chrome` 不是装饰，是边界情况。
7. **卷轴竖排最怕 nowrap**：固定高度 + 自动换行，渲染后必须抽帧数行数。
8. **全片重渲很便宜，改文案很贵**：先把脚本、配音、timeline 定稿，再进入全片渲染；每次改 TTS 后自动重排全链。
9. **文件存在不等于成片可用**：用 ffprobe/ebur128/抽帧三重物理量验收。
10. **文档落盘还有第二道门**：x-toml-ref、TOML 镜像、链接、frontmatter、索引；视频过了不等于文档包过了。

## 12. 关键参考

| 目标 | 路径 |
|---|---|
| 程序化视频交付验收门 | [procedural-video-delivery-gate](../procedural-video-delivery-gate/SKILL.md) |
| AI 逐镜视频合成 | [ai-video-shot-pipeline](../ai-video-shot-pipeline/SKILL.md) |
| HTML 视频框架 | [hyperframes](../hyperframes/SKILL.md) |
| TTS 配音 | [tts](../tts/SKILL.md) / [local-tts](../local-tts/SKILL.md) |
| 古典底本短视频 | [classical-festival-video](../classical-festival-video/SKILL.md) |
| 案例知识包 | [天地不仁：帛书《老子》第五章](../../../docs/knowledge/humanities/daodejing-chapter5/index.md) |
| 四个登记面写入器 | [skill-registration-writer](../skill-registration-writer/SKILL.md) |

## 13. Changelog

- **v1.0.0** (2026-12-15): 初始版本。萃取自 session `sc-20261215-daodejing-chapter5`（帛书《老子》第五章知识包 + 5 分 34 秒配音解说视频，R→I→K→P→M；30 条事实、5 条洞察）。核心贡献：把“脚本分句 → TTS 实测时间轴 → 确定性逐帧渲染 → 转场/字幕/排版验收”固化为一条同轴流水线，并记录透明场景叠影、TTS 多音字、竖排 nowrap、常驻字幕遮罩等静默失效的检测与处置。成熟度 L1 单案例待验证；未捆绑 scripts。
