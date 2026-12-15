# 天地不仁：帛书《老子》第五章的文本考据与思想洞察

> **包元信息**（本页为 bundle 落地页，按 `check-frontmatter.py` 规范不带 YAML frontmatter，清单信息以本表登记）
>
> | 字段 | 值 |
> |---|---|
> | okf_version | `0.2` |
> | type | `Index` |
> | id | `daodejing-chapter5` |
> | category | `humanities` |
> | title | 天地不仁：帛书《老子》第五章的文本考据与思想洞察（OKF 知识包 + 解说视频） |
> | tags | 帛书老子、马王堆、郭店楚简、不仁、刍狗、橐籥、守中、视频解说 |
> | status | `verified` ｜ maturity `L1` |
> | stale_after | `2028-12-15` |
> | date / last_verified | `2026-12-15` / `2026-12-15` |
> | security_level | `public` |
> | knowledge_type | `conceptual+procedural` |
> | author | SpecWeave Agent（方法论编排 R→F→I→E→V→C，session `sc-20261215-daodejing-chapter5`） |
> | source | 公开古籍与注本 S01–S14，见[信源清单](references/sources.md) |
> | summary | 以帛书甲、乙本、王弼本、郭店楚简四本对勘为基础，辨析“天地不仁”“以万物为刍狗”“圣人不仁”“橐籥”“多闻/多言”“守中”六个关键点；输出 26 条编号事实、4 条四元组洞察、1 个“三层读经法”模式、15 条对抗审查记录，以及 5 分 34 秒带配音与字幕的 1080p 解说视频。 |
> | generated_at | `2026-12-15T13:05:00+08:00` |

> **一句话结论**：**“天地不仁”不是“天地残忍”，而是“天地不偏爱、不邀功、不以人的情感为中心”；“以万物为刍狗”不是“万物低贱”，而是“不永久捧起、也不永久踩下”。** 但“圣人不仁，以百姓为刍狗”有真实的政治危险——不偏爱不等于不把人当人。

## 0. 快速导航

| 我想…… | 去哪里 |
|---|---|
| 直接看视频（5 分 34 秒，1080p，带配音/字幕） | [daodejing-chapter5.mp4](video/daodejing-chapter5.mp4) · 字幕 [SRT](video/daodejing-chapter5.srt) · 封面 [cover.jpg](video/cover.jpg) |
| 先看逐句解说词与时间码 | [解说词](video/script.md) |
| 看分镜、视觉系统与制作/验收参数 | [分镜与制作说明](video/storyboard.md) |
| 弄清帛书、王弼本、郭店简到底差在哪 | [01 · 文本考古](concepts/01-textual-archaeology.md) |
| 弄清“不仁”为什么不等于“残忍” | [02 · 不仁：不是残忍，而是不偏爱](concepts/02-not-benevolent.md) |
| 弄清“刍狗”和“圣人不仁”的危险性 | [03 · 刍狗与圣人：最冷的一刀](concepts/03-straw-dogs-and-sage.md) |
| 弄清“橐籥”和“守中”到底在说什么 | [04 · 橐籥与守中：空，为什么用不完](concepts/04-bellows-and-holding-center.md) |
| 看四条洞察、误读清单与“三层读经法” | [05 · 当代洞察](concepts/05-contemporary-insights.md) |
| 逐条核对事实与出处 | [事实台账 F-001～F-026](references/facts.md) · [信源清单 S01–S14](references/sources.md) |
| 看结论经受了哪些攻击、改了哪些 | [V 对抗审查](references/adversarial-review.md) |
| 看编排过程、质量门与已知缺口 | [生成日志](log.md) |

## 1. 视频

- **成片**：[daodejing-chapter5.mp4](video/daodejing-chapter5.mp4)（16:9 / 1920×1080 / 24fps / 约 05:33.7）
- **纯旁白音轨**：[narration.mp3](video/narration.mp3)
- **配音**：`zh-CN-YunyangNeural`（Edge TTS，rate `-4%`，pitch `-2Hz`），61 句逐句合成、按实测时长排轴
- **字幕**：随片烧录 + 独立 [SRT](video/daodejing-chapter5.srt)
- **画面**：HTML/CSS/SVG 程序化生成（Playwright + ffmpeg），无 AI 图像/视频、无 BGM、无版权图片
- **片尾署名**：底本马王堆帛书甲乙本、王弼本、郭店楚简；注本王弼《老子道德经注》

> 若需要竖版 60 秒切片，可在现有分镜基础上另剪；本包暂未包含。

## 2. 文本速览

| 版本 | 关键文字 |
|---|---|
| 王弼本（通行本代表） | 天地不仁，以万物为刍狗；圣人不仁，以百姓为刍狗。天地之间，其犹橐籥乎？虚而不屈，动而愈出。**多言**数穷，不**如**守中。 |
| 马王堆帛书甲本（校订） | 天地不仁，以万物为刍狗；**声**（圣）人不仁，以**百省**（姓）为刍狗。天地之间，其犹橐籥**与**？虚而不**淈**（屈），**踵**（动）而**俞**（愈）出。**多闻**数穷，不**若**守**于**中。 |
| 马王堆帛书乙本（校订） | 天地不仁，以万物为刍狗；**𦔻**（圣）人不仁，以百姓为刍狗。天地之间，其犹橐龠**与**？虚而不**淈**（屈），**勭**（动）而**俞**（愈）出。**多闻**数穷，不**若**守**于**中。 |
| 郭店楚简甲本（现存） | 天地之间，其犹橐籥与？虚而不屈，动而愈出。 |

**三点必须说清**：

1. 帛书并非“把天地不仁改掉了”；它主要改的是“多言/多闻”“不如/不若”“守中/守于中”等。
2. 郭店楚简仅存中段两句；但郭店《老子》是节选本，**缺载不等于晚出**。
3. 帛书更早，**更早不等于更正确**；甲、乙本彼此也有差异；王弼、河上公对“刍狗”还有“刍/狗分读”的另一条注释传统。

## 3. R 阶段：26 条事实的骨架

- 完整清单见[事实台账](references/facts.md)。
- 版本层：1973 年马王堆三号汉墓出土甲乙本；甲本用“邦”、乙本改“国”；两本均未避“恒”；均德经在前；第五章属道经。
- 文本层：王弼本“多言/不如/守中”；帛书“多闻/不若/守于中”；郭店仅存中段。
- 注本层：王弼“天地任自然，无为无造”；河上公“不以仁恩，任自然”；王弼“橐籥而守数中，则无穷尽”；王弼/河上公“刍/狗分读”。
- 互证层：《老子》第三十八章（失道而后德）、第六十七章（三宝之慈）、第五十一章（生而不有）、第五十七章（我无为而民自化）、第十一章（无之以为用）、第四十章（反者道之动）。

## 4. I 阶段：四条四元组洞察

| # | 洞察陈述 | 反常识点 | 行动指向 |
|---|---|---|---|
| I-1 | “不仁”否定的是有对象、有偏爱的施恩，而不是一切慈爱 | 我们习惯把“仁”当无条件好词、把“不仁”当道德谴责 | 遇到“不仁”，先问它否定的是哪一种“仁” |
| I-2 | “刍狗”说的是位置性价值，不是“低贱” | 读成“草芥”会虚无化，读成“一视同仁”会磨平“用后即弃”的刺痛 | 同时保留“不偏爱”与“不永久”两层含义 |
| I-3 | “圣人不仁”是双刃剑：既限制父权式治理，也可为冷漠开脱 | 同一句话既能限制权力，也能为权力开脱 | 引用时必须同时说明危险读法，不把“不偏爱”偷换成“不把人当人” |
| I-4 | “守中”是空出轴心，不是和稀泥；空是生成的条件 | “多闻”不总是美德；“守中”不是躺平 | 在信息过载中保留不被立刻填满的空隙 |

完整四元组（陈述/证据/反常识/行动）见[05 · 当代洞察](concepts/05-contemporary-insights.md)。

## 5. E 阶段：可迁移模式

**三层读经法**：版本层（先看异文）→ 字义层（回到语境义）→ 结构层（放回全书）→ 危险层（主动构造最坏用法并设边界）。

- 触发场景：读一句被广泛引用的经典/名言，想避免“金句化”。
- 反模式：只看通行本；把“不仁”直接等同于残忍；把“刍狗”浪漫化；引用“圣人不仁”却不提危险；把“守中”当和稀泥。
- 迁移：读《论语》的“仁”、读《庄子》的“至仁无亲”、审查现代管理话语中的“我们是一家人”或“对事不对人”。

## 6. V 阶段：对抗审查摘要

四视角共 15 条批评，采纳并落地 10 条、部分采纳/保留边界 5 条、未采纳 0 条。关键修正：

- 不把“不仁”洗白成温情平等，保留“祭后即弃”的刺痛；
- 补入王弼、河上公“刍/狗分读”的注释分歧；
- 郭店缺载改为“现存未见 + 节选本 + 缺载不等于晚出”；
- 修正“数穷”读音（shuò qióng）；
- 修复浅色场景导航可读性、字幕遮罩、片尾署名与场景转场空档。

详见[V 对抗审查](references/adversarial-review.md)。

## 7. 已知限制与未决问题

1. **纸本未复核**：帛书释文与王弼注以公开网络整理本为入口，正式论文引用应核对高明《帛书老子校注》、楼宇烈《王弼集校释》等纸本。
2. **年代仍有讨论**：甲、乙本抄写年代、郭店简的绝对年代学界有不同意见；本包只采用“约公元前 300 年”“汉初”等谨慎表述。
3. **“刍狗”读法分歧**：主流“草扎祭狗”说依据《庄子·天运》；王弼、河上公的“刍/狗分读”在正文中并列，视频未展开。
4. **“不仁”的诠释空间**：去拟人化/不偏爱说是主线，但不排除其他哲学史读法；本包不把“不偏爱”当作唯一学术定论。
5. **危险读法**：对“圣人不仁”的政治批评是现代视角，不是《老子》文本的直接结论；正文以“双刃剑”呈现，不提供制度方案。
6. **视频限制**：16:9 横版、5 分 34 秒；未做竖版切片；配音为合成语音；无 BGM；“数穷”等读音用同音字替换，正式出版建议真人复配。

## 8. 版权与引用

- 原文（帛书、王弼本、郭店简、《庄子》）属公共领域；本包只引用短句并标注出处。
- 画面全部为程序化生成（HTML/CSS/SVG + Pillow 纹理），无第三方图片、无 AI 生成图像/视频、无 BGM。
- 转载或引用本包时，请保留信源键与本页链接；涉及学术论证请回到纸本核校。

## 9. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/01-textual-archaeology
concepts/02-not-benevolent
concepts/03-straw-dogs-and-sage
concepts/04-bellows-and-holding-center
concepts/05-contemporary-insights
references/facts
references/sources
references/adversarial-review
video/script
video/storyboard
log
```

## 10. CMD-LOG（摘要）

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261215-daodejing-chapter5 | msg=方法论编排开始：帛书《老子》第五章全面学习+洞察+解说视频 | ctx={"scenario":"knowledge","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261215-daodejing-chapter5 | msg=场景4 知识沉淀（叠加 F 第一性原理与 V 对抗审查）
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2 | event=CHAIN_SELECTED | session=sc-20261215-daodejing-chapter5 | msg=链路 R→F→I→E→V→C（C 为落盘交付与索引接入）
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=R | event=CONCEPT_COMPLETED | session=sc-20261215-daodejing-chapter5 | msg=26 条事实（F-001~F-026），G1 PASS
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=I | event=CONCEPT_COMPLETED | session=sc-20261215-daodejing-chapter5 | msg=4 条四元组洞察（I-1~I-4），G2 PASS
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=E | event=CONCEPT_COMPLETED | session=sc-20261215-daodejing-chapter5 | msg=1 个模式「三层读经法」，G3 PASS
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V | event=GATE_PASSED | session=sc-20261215-daodejing-chapter5 | msg=四视角 15 条批评，10 采纳、5 部分采纳，V 门 PASS
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261215-daodejing-chapter5 | msg=交付：5 篇教程 + 3 份 reference + 视频/脚本/分镜/字幕 + 日志
```
