---
name: lark-doc-to-okf-wiki
version: 1.1.0
description: "把飞书/Lark 云文档连同其画板（whiteboard）、截图、视频、评论与附件一起，转化为可溯源的 OKF v0.2 知识包。流程：敏感度预检分流 → 信源形态判定（画板型/截图型/视频型）→ lark-cli 取正文与评论 → 画板导出结构化节点与预览图 / 截图逐张判读 / 视频抽帧与字幕判读 → F 编号事实台账 → 七件套结构与原子化写作 → 链接/计数双门验收。当用户给出 larkoffice 或 feishu 的 docx/wiki 链接并要求转知识包、生成 OKF wiki、拆解文档结构、学习其写作法或画板，或说『把这篇飞书文档做成教程/知识库』时必须使用此技能。不用于公开网页文章（用 blog-article-to-okf-wiki）、公众号文章（用 wechat-public-okf）、扫描书（用 scanned-book-to-okf-wiki）、加密 PDF（用 private-encrypted-pdf-to-okf-wiki）、源码（用 source-code-to-okf-wiki）。"
argument-hint: "<飞书文档 URL 或 token> [输出目录]"
user-invocable: true
disable-model-invocation: false
paths:
  - ".chaos/out/**"
  - "docs/knowledge/**"
source: "会话 sc-20261116-trae-camp-01-writing-wiki 里程碑复盘萃取（首例含 6 块画板与 32 条评论）；v1.1.0 补齐截图型与视频型路径，萃取自 sc-20261209-ruliu-writer-ai-tutorial 三轮实践复盘"
x-toml-ref: "../../../.meta/toml/.agents/skills/lark-doc-to-okf-wiki/SKILL.toml"
writes-state: false
---

# 飞书文档 + 画板 / 截图 / 视频 → OKF 知识包

飞书文档的价值往往不在正文，而在**富媒体**：正文给动机与细节，画板给骨架与范围，截图给字段与操作步骤，视频给讲解者口述的判断标准。只抓正文会丢掉一半信息，所以本技能把"多源判读"设为强制步骤，并按信源形态（画板型 / 截图型 / 视频型）分派判读路径。

## 1. 适用边界

适用于：飞书 docx / wiki 文档（含 whiteboard、评论、附件、多媒体）的转化、结构拆解与写作法萃取。

不适用于：公开网页文章（`blog-article-to-okf-wiki`）、公众号文章（`wechat-public-okf`）、扫描书与加密 PDF（`scanned-book-to-okf-wiki` / `private-encrypted-pdf-to-okf-wiki`）、源码项目（`source-code-to-okf-wiki`）、纯格式转换（用 lark-cli 直接导出即可）。

> **为什么必须先判断技能边界？** 飞书文档常同时具备"私域 + 富媒体 + 评论"三个特征，而相邻技能各自假设了不同的信源形态与落盘位置；选错会导致产物进了公开 `docs/` 或漏掉画板。

## 2. 决策树：先分流，再判定信源形态，最后采集

```text
第一步：内容敏感度（启动协议步骤 2.3）
├─ 企业内域名 / 需登录 / 内部培训材料 → 私域：跳过 .trae/specs/，产物入 .chaos/out/<主题>/（或用户指定目录）
└─ 公开可访问的无访问控制文档      → 公开：Spec 目录 + 产物入 docs/

第二步：信源形态（可并存，按块类型分别走对应判读路径）
├─ 含 whiteboard 块 → 画板型：raw 节点 + preview 图双源判读
├─ 媒体块 ≥10 且正文无字段清单 → 截图型：逐张判读，不可裁剪
└─ 含 video/source 块 → 视频型：先估成本，再抽帧 + 字幕判读

第三步：任务形态
├─ 要"学习它的写法/画板" → 产出写作法知识包（结构分析型）
├─ 要"提炼它的内容"       → 产出主题知识包（知识总结型）
└─ 两者都要               → 双包：主包存内容，写作法单独成包并回链
```

判定为私域时，产出物 frontmatter 标 `sensitivity: private`；不建公共索引。

> **为什么先判敏感度再采集？** 采集本身会把全文落到本地临时文件；先分流能避免私域内容在错误的目录里留下副本。
> **为什么信源形态要单独判一步？** 画板、截图、视频的判读方法互不通用：画板靠节点坐标还原阅读顺序，截图靠逐张读字，视频靠抽帧与字幕。**用错方法会得到看似合理实则漏掉一半的台账**——例如对截图型信源只抽 3 张样图，会漏掉只出现一次的操作步骤。

## 3. 七步流水线

| 步 | 动作 | 产物 | 门 |
|---|---|---|---|
| S0 | 敏感度预检 + 变体判定（公开/私域、内容型/结构型） | 分流结论 | 启动协议 2.3 |
| S1 | 拉正文与评论 | `raw.md` | 确认字节数与行数 |
| S2 | 导出全部画板 | `raw` JSON + `preview` 图 | 画板数量与正文 token 数一致 |
| S3 | 判读画板 | 每块图的类型、主标题、要素清单 | 每块能用一个问句概括 |
| S4 | 建 F 编号事实台账 | `_spec/facts.md` | 事实 ≥20、无因果词 |
| S5 | 搭七件套并原子化写作 | `index/quickstart/concepts/examples/references/_spec/assets` | 每篇单一主题 |
| S6 | 双门验收 | 链接门 0 断链 + 计数机械比对 | 全部通过 |

详细命令与参数见 [references/pipeline-commands.md](references/pipeline-commands.md)。

## 4. S1 采集：正文 + 评论

```bash
lark-cli docs +fetch \
  --doc "<doc-url-or-token>" \
  --doc-format markdown > raw.md
```

要点：

- 用 `--doc-format markdown` 取可读文本；返回体含 `reference_map.comments`（评论 sidecar），**评论是读者摩擦点的第一手证据**，不要丢。
- 需要定位块级结构时改 `--doc-format xml --detail with-ids`；`markdown` 与 `with-ids` 不兼容（会给出告警）。
- 记录 `document_id` 与 `revision_id`，写进知识包 frontmatter，用于版本锚定。

## 5. S2 画板：结构化节点 + 预览图双源

```bash
# 结构化节点（文本 + 坐标 + 类型）
lark-cli whiteboard +export --whiteboard-token <token> --output-type raw

# 预览图（扩展名必须与返回格式一致）
lark-cli whiteboard +export --whiteboard-token <token> \
  --output-type preview --output ./wb01.jpg --overwrite
```

判读方法：

1. **节点取文案**：按 `(y, x)` 排序后抽取 `text.text`，得到"阅读顺序近似"的文本序列，可用于引用原文短句。
2. **计数做密度**：非空文本节点数 = 该图信息密度，可用于横向比较哪块图信息最重。
3. **预览看版式**：颜色分区、同构卡片、箭头与虚线、图例位置，只能从预览图读。
4. **归类**：地图图（导航）/ 解剖图（结构）/ 操作图（执行），每块图必须能用一句问句概括。

节点字段结构、抽取命令与判读清单见 [references/whiteboard-reading.md](references/whiteboard-reading.md)。

> **为什么必须双源？** 只看文本会把"户型图"读成一张清单，丢掉分区与流向；只看预览图会把颜色当装饰，读不出"红格是唯一例外"这类设计意图。

## 6. S2 截图型：逐张判读（不可裁剪）

判据：**媒体块 ≥10 且正文无字段清单**。成立时逐张判读，不抽样。

每张图建判读记录：文件名、类型（入口/操作/变量/结果）、可见文字逐字抄录、批注原文（与产品界面分开记）、元素方位。

三条硬纪律：

1. **引文照实抄录**：输入框末尾的截断符号照实抄（可能是冒号、可能根本没有符号），**不补自造的省略号**。
2. **跨图对比前先核一致性**：核对版本/模型档位、账号、会话状态。同一用法的两张图档位不一致，说明不是同一次连续操作，跨图结构对比被混淆。
3. **分布规律是事实，解释是推断**：某元素在 N 张图出现、M 张图不出现，建分布表；规律的解释若原文未说明，标为推断。

完整判读纪律、隐私面处置与自检清单见 [references/screenshot-reading.md](references/screenshot-reading.md)。

> **为什么逐张不可裁剪？** 截图型信源里，操作步骤常只出现一次（步骤 1–4 分散在 4 张图上，各只出现一次）。抽样会漏掉它们，而台账里的步骤链一旦断裂，后来者无法复原完整流程。

## 7. S2 视频型：成本估算 → 抽帧 → 字幕

**先估成本再决定范围**：字节数 ÷ 带宽 = 下载耗时；时长 ÷ 抽帧间隔 × 单帧判读成本 = 工作量。

```bash
lark-cli docs +media-download --as user --token <source 块的 token 属性>
ffprobe -v error -show_streams -show_format <file>
```

校验两条：字节数与 XML 声明**逐字节一致**（不一致则判读全部作废）；分辨率**以 ffprobe 实测为准**（XML 的 `origin-width` 可能与实际不符）。

抽帧用均匀采样（避开片头片尾），拼 contact sheet 并打时间戳标签。字幕烧录在画面底部时，用 `crop` 裁出底部条带后**纵向堆叠**（不是网格），保持时间顺序；字幕**照实抄录不润色**。

视频判读后建**独立台账**，编号与正文台账分账（如 `V-xxx` 与 `F-xxx`）；两套空间若有同名编号，引用时必须加前缀区分。

完整命令、三个 ffmpeg 坑（`drawtext` 冒号是选项分隔符 / `fontfile` 路径冒号 / 新版已移除 `-filter_complex_script`）与自检清单见 [references/video-capture.md](references/video-capture.md)。

> **为什么不能凭内容想象跳过视频？** 「它是附件、非图文主体」这类理由是**对从未查看过的内容下内容判断**。先估成本：若下载与判读成本可接受，就做；成本不可接受时，把「未覆盖」连同成本估算一起登记，而不是写成内容判断。

## 8. S5 结构：OKF 七件套

```text
<package>/
├── index.md              # Bundle frontmatter + 阅读路径 + 洞察/结论 + toctree
├── quickstart.md         # 5 分钟速查：骨架 / 清单 / 五个坑
├── concepts/             # N 篇，每篇一个模式或主题，index.md 做索引
├── examples/             # 可直接套用的模板、对照、蓝图
├── references/           # 原文结构台账 + 核验口径
├── _spec/                # facts.md（R 阶段工作稿）+ log.md（链路与质量门）
└── assets/               # 画板预览图等本地素材
```

写作纪律：

- 每篇单一主题，首段给"事实底座：F-xxx"回链。
- 结论性判断集中在 `index.md` 的洞察段，四元组齐全（陈述/证据/反常识/行动）。
- 不复制整段原文，只摘短句并标注来源。
- 派生产物 frontmatter 必带 `source` 与 `sensitivity`。

模板与 frontmatter 样例见 [references/okf-structure.md](references/okf-structure.md)。

## 9. S4 事实台账与 S6 门禁

**F 编号规则**

- 一行一条，客观陈述，禁用"因为/导致/所以/错误"等因果或判断词。
- 每条标注核验来源：正文 / 画板（📐）/ 评论（💬）。
- 文件末尾放**计数核对表**：标题数、画板块数、表格数、代码块数、媒体数、事实条数。

**双门**

```bash
python .agents/scripts/docs-metadata/check-links.py --path <package-dir>
# 关键计数逐项机械比对：正文 / 索引 / 事实台账三处必须一致
```

> **为什么计数要单列一张表？** 结构分析类文档最常错的不是观点而是数字（章节数、图数、行数）；三处口径漂移会让审查退化成逐字挑错，结论不可复核。

## 10. Gotchas（陷阱与反直觉行为）

1. `--output-type source` 只对含 Mermaid/PlantUML 代码块的画板有效；纯原生画板返回 `no code blocks found`，此时改用 `raw`，不要以为导出失败。
2. 预览图实际返回 `.jpg`；输出路径写 `.png` 会报 `failed_precondition` 并中断批量导出。
3. `--doc-format markdown` 与 `--detail with-ids` 不兼容，传了也只会拿到 markdown 并附告警。
4. 画板 raw 节点的 `y` 坐标单位与 `width/height` 不一致，排序可用但不能当像素布局。
5. 评论 sidecar 里的图片与用户名属于读者个人信息，引用时只保留现象，去掉昵称。
6. `playground/` 独立仓库的 `.gitignore` 忽略全部图片；知识包引用的画板图默认不入库，交付时须显式说明（或经批准调整忽略规则）。
7. 私域文档的 URL 与 revision 会变；知识包必须写死 `revision_id` 并在 references 里给复核触发条件。
8. 同一份文档可能同时支持"内容型"与"结构型"两个知识包，但不要混装在一个包里——读者与检索意图完全不同。
9. 评论里的报错（如 404/401）是读者单方陈述，可作"摩擦点存在"的证据，不能当根因结论。
10. 画板块在正文中的位置（章节开头 vs 章节结尾）本身就是设计信号，采集时按出现顺序记录，不要事后重排。
11. **截图型信源抽样会断链**：操作步骤常分散在多张图上、各只出现一次，抽样后步骤链断裂且无法复原。逐张判读不可裁剪。
12. **给引文统一补省略号是自造标记**：输入框末尾可能无任何截断符号。照实抄录到可见末字符，自造标记必须为零。
13. **跨图对比前未核档位/账号/会话**：同一用法的两张图可能来自不同次操作，模型档位或账号不同，此时结构差异被混淆，结论不成立。
14. **「无法判断」多数是未穷举**：写下「无法判断差异来自 A 还是 B」前，先确认判据所需证据是否已在包内且可读。证据可读却未读，这句话是未完成项而非结论。方法论见模式 `bp-assertion-layer-verification`（[断言层核查](../../../docs/retrospective/patterns/methodology-patterns/assertion-layer-verification.md)）。
15. **标为「已核实」的断言必须脚本复算**：自查用记忆判断下的「已核实」会终止后续所有复核。强断言配机械验证，尤其是被标记为已核实的。同上模式。
16. **自建校验脚本首次报红先验判据**：正则作用域（缺行首锚定）、捕获组取值都会产生假阳性。用最小反例验证判据本身，再决定改产物还是改判据。
17. **登记缺口时未写解除条件与最小动作**：若最小动作只是「读某张图 / 跑一次脚本」，当轮就做，不登记。登记会把可立即执行的工作推迟成技术债。
18. **预执行隐私脱敏**：截图含账号信息是事实，打不打码是用户决策。决策前先脱敏会制造跨文档漂移，且把待决问题变成既成事实。
19. **两套台账编号空间同名**：正文台账与视频台账可能都有 `F-020` 这类编号。引用时必须加前缀区分，否则产生幽灵引用。
20. **私域产物落 `playground/`**：该目录已随历史迁移废止，现役私域产出落 `.chaos/out/<主题>/`（操练场协议 §4.1）。

## 11. 安全检查清单

- [ ] 已完成敏感度预检，产出路径与级别匹配（私域→`.chaos/out/<主题>/`）
- [ ] 已记录 `document_id`、`revision_id` 与采集时间
- [ ] 信源形态已判定（画板型/截图型/视频型），各形态走对应判读路径
- [ ] 画板数量与正文中的 whiteboard 块数量一致，无漏导
- [ ] 每块画板同时拿到 `raw` 与 `preview`，且 preview 扩展名正确
- [ ] 截图型：每张图都有判读记录，无抽样；引文截断符照实抄录
- [ ] 截图型：跨图对比前已核版本/模型档位、账号、会话一致性
- [ ] 视频型：范围决策前已做成本估算；字节数与 XML 声明逐字节一致；分辨率以 ffprobe 实测为准
- [ ] 视频型：字幕已裁出纵向堆叠并照实抄录；视频台账与正文台账编号分账
- [ ] 事实台账无因果词，且每条可追溯到正文/画板/截图/视频/评论
- [ ] 标为「已核实」的断言已脚本复算；自建校验脚本首次报红已先验判据
- [ ] 登记的缺口均带解除条件与最小动作；最小动作可当轮执行的未登记为缺口
- [ ] 评论引用已去昵称与个人信息，截图类证据未直接嵌入
- [ ] 隐私面只登记事实，处置已交用户决策，未预执行脱敏
- [ ] 未复制整段原文，仅摘短句并标注来源
- [ ] 链接门 0 断链，计数核对表三处一致
- [ ] 图片是否入库已明确处理并在交付报告中说明

## 12. 参考文件

| 文件 | 何时读 |
|---|---|
| [references/pipeline-commands.md](references/pipeline-commands.md) | 执行 S1/S2，需要完整命令、参数与输出样例时 |
| [references/whiteboard-reading.md](references/whiteboard-reading.md) | 判读画板节点、抽取文案、归类与自检时 |
| [references/screenshot-reading.md](references/screenshot-reading.md) | 判定为截图型信源，逐张判读、跨图一致性核对与隐私面处置时 |
| [references/video-capture.md](references/video-capture.md) | 判定含视频块，估算成本、抽帧、字幕裁切与建视频台账时 |
| [references/okf-structure.md](references/okf-structure.md) | 搭七件套、写 frontmatter、建事实台账时 |
| [evals/evals.json](evals/evals.json) | 回归测试触发与产出结构时 |

## 13. Changelog

- **v1.1.0** (2026-12-10)：补齐截图型与视频型两条判读路径——原版只覆盖画板型，遇到「媒体块 ≥10 且正文无字段清单」的信源会漏掉一半信息。新增决策树的信源形态维度、第 6/7 两节、两个 references（截图逐张判读纪律、视频补采管线）；Gotchas 由 10 条扩至 20 条（新增抽样断链、自造截断符、跨图未核档位、「无法判断」未穷举、已核实断言未复算、校验器假阳性、缺口登记缺解除条件、预执行脱敏、编号空间同名、私域落点废止）；安全清单由 9 项扩至 18 项。修正私域落点 `playground/` → `.chaos/out/<主题>/`（该目录已废止）。萃取自 `sc-20261209-ruliu-writer-ai-tutorial` 三轮实践复盘。
- **v1.0.0** (2026-11-16)：初始版本。七步流水线、画板双源判读、F 编号台账与双门验收，萃取自 `sc-20261116-trae-camp-01-writing-wiki` 里程碑复盘（首例含 6 块画板与 32 条评论）。
