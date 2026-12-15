---
id: "classic-text-video-teardown"
title: "视频号同题双片拆解 → OKF 知识包 + 6 张可复用 Skill 卡"
type: okf-wiki-spec
source: "https://weixin.qq.com/sph/AkhgSxib0f"
created: 2026-12-15
workflow: "process:seven-concepts@R-I-E-V-C"
sensitivity: "public"
session: "sc-20261215-sph-video-teardown"
---

# 视频号同题双片拆解 Spec

## 1. 任务定义

对视频号分享页 `weixin.qq.com/sph/AkhgSxib0f`（账号 @妙高山下的老明）所给的「天地不仁，以万物为刍狗」同题双片对照视频做系统分析与 Skill 萃取，交付一份结构化报告（风格拆解 / 可复用技能清单 / 迁移应用建议 / 案例对照）。

- **内容级别**：公开（Public）——公开发布的视频号分享链接，无 token/code 访问控制参数，无内部域名/企业标识 → 标准工作流，产出入 `docs/knowledge/media/`。
- **场景与链路**：场景 4 知识沉淀，`R → I → E → V → C（入库）`，depth=standard（含 V 强制）。
- **目标包**：`docs/knowledge/media/classic-text-video-teardown/`。

## 2. 证据边界（本次任务的关键约束）

| 层 | 状态 | 处置 |
|---|---|---|
| 文本层（ASR 口播转写 + 屏显 OCR） | 已取得（2026-12-15） | 作 F 组事实（30 条），逐句可复核 |
| 画面层（帧） | 未取得 | 只能推断（D 组 8 条），禁止当事实 |
| 参数层（提示词全文/画幅/时长/音轨/工具链） | 未取得 | 列入 U 组 8 条缺口，不猜不填 |

结论：用户要求的「视觉风格/镜头语言/构图/色彩/生成参数」中，版式与文本设计可证；画面与参数只能给推断或缺口，报告内逐维度标证据级别。

## 3. 三层拆分

| 文件 | 覆盖内容 | 字符数 |
|---|---|---:|
| `index.md` | 摘要、证据边界、快速导航、R 摘要、4 条洞察四元组、6 卡索引、V/C 记录、复核指引 | ~6500 |
| `concepts/01-style-teardown.md` | 七维度拆解（风格/镜头/节奏/构图/色彩/提示词/参数）+ 逆向提示词骨架 | ~4150 |
| `concepts/02-reusable-skills.md` | S1~S6 Skill 卡：适用场景/关键要素/模板/注意/检验/迁移 | ~4160 |
| `concepts/03-migration-playbook.md` | 三判定、7 场景矩阵、六步流程、慎用禁用、8 项验收门 | ~2320 |
| `concepts/04-case-comparison.md` | 功能位逐段对齐、十二维对照、既有知识包对照、对照结论 | ~2750 |
| `references/facts.md` | F/D/U 三组台账 + 口播全文附录 + 计数核对表 | ~5600 |
| `references/adversarial-review.md` | 四视角 12 条攻击、采纳/维持记录 | ~2240 |

## 4. 七概念执行记录（CMD-LOG）

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261215-sph-video-teardown | msg=方法论编排开始：视频号同题双片拆解与 Skill 萃取 | ctx={"scenario":"knowledge","topic":"classic-text-video-teardown","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261215-sph-video-teardown | msg=场景4 知识沉淀（分析+萃取+沉淀） | ctx={"trigger":"拆解/萃取可复用 skills/结构化报告"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2 | event=CHAIN_SELECTED | session=sc-20261215-sph-video-teardown | msg=链路 R→I→E→V→C（入库） | ctx={"v_required":true}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=R1 | event=CONCEPT_COMPLETED | session=sc-20261215-sph-video-teardown | msg=R 完成：F 30 + D 8 + U 8 | ctx={"facts":30,"inferences":8,"unobserved":8}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G1 | event=GATE_PASSED | session=sc-20261215-sph-video-teardown | msg=事实无因果词、可追溯 S01
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=I1 | event=CONCEPT_COMPLETED | session=sc-20261215-sph-video-teardown | msg=I 完成：洞察 4 条四元组
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G2 | event=GATE_PASSED | session=sc-20261215-sph-video-teardown | msg=四元组完整、证据引 F 编号
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=E1 | event=CONCEPT_COMPLETED | session=sc-20261215-sph-video-teardown | msg=E 完成：6 张 Skill 卡，均 L1
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G3 | event=GATE_PASSED | session=sc-20261215-sph-video-teardown | msg=边界/步骤/反模式/检验/迁移齐全
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V1 | event=CONCEPT_COMPLETED | session=sc-20261215-sph-video-teardown | msg=V 完成：12 条攻击，采纳 7 / 部分 3 / 维持 2
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V | event=GATE_PASSED | session=sc-20261215-sph-video-teardown | msg=四视角覆盖、≥5 条实质意见、采纳 ≥2 条并修正
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=C1 | event=CONCEPT_COMPLETED | session=sc-20261215-sph-video-teardown | msg=落盘 docs/knowledge/media/classic-text-video-teardown/ 并双登记
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261215-sph-video-teardown | msg=链路完成
```

## 5. 验收

- 四个交付章节齐备：风格拆解（01）、可复用技能清单（02）、迁移应用建议（03）、案例对照（04）。
- 证据分级：任何视觉结论均标 F/D/U 级别；无 F 编号的结论不得写成断言。
- 知识包结构：index + concepts×4 + references×2；概念页 500~5000 字符；双登记 `media/index.md` 与 `docs/knowledge/index.md`。
- 门禁：链接检查、行尾检查、toctree 检查通过。
