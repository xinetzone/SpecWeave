# MAGI-2 事实清单（R 阶段登记）

> 主信源：`mp-article`（数字生命卡兹克公众号文，2026-11-25 07:56）。核验源：`sand-blog`（官方发布博文，2026-11-24）、`sand-preview`（MAGI-2 Preview 博文，2026-08-05）、`sand-research`（官方研究索引页）、`sand-site`（官网首页）、`libtv-site`（LibTV 官网首页）、`libtv-video`（LibTV 官方首发视频简介）、`github-org`（SandAI-org 仓库列表）。
>
> 类型：`page_fact` = 页面客观事实；`author_claim` = 作者判断/实测观察/转述；`verified` = 经官方或官方渠道独立核实的规格；`media_report` = 第三方媒体转述（仅作交叉印证）。

## A. 文章与发布信息

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-001 | 文章标题为《AI视频模型也终于迎来了斩杀线，它的名字，叫MAGI-2。》，公众号「数字生命卡兹克」，署名「卡兹克、AIZ小朱」。 | page_fact | mp-article | 文首 / 文末 | collected |
| F-002 | 文章发布于 2026 年 11 月 25 日 07:56。 | page_fact | mp-article | 文首时间 | collected |
| F-003 | 文章称 Sand.ai 的全新视频模型 MAGI-2「今天凌晨」发布。 | author_claim | mp-article | 第 1 段 | verified1 |
| F-004 | 官方发布博文《MAGI-2: A 480B Frontier Video Generation Model》标注日期 2026-11-24（官方研究页同）。 | verified | sand-blog / sand-research | 文首日期 | verified |
| F-005 | 文章称作者「去年 10 月」写过 Sand.ai 的视频表演模型 GAGA-1。 | author_claim | mp-article | 第 2 段 | single-source |
| F-006 | 文章称 2026 年 2 月 Seedance 发布后，行业半年内没有真正挑战者。 | author_claim | mp-article | 第 3 段 | single-source |
| F-007 | 文章判断：Seedance 2.5 是当前 SOTA，MAGI-2 质量可达 Seedance 2.3 左右水准。 | author_claim | mp-article | 第 5 段 | single-source |
| F-008 | 文章称 1080P 画质下 MAGI-2 价格为每秒 0.5 元，是 Seedance 2.5 的 1/10（便宜 90%），且远低于 Seedance 2.5 Flash。 | author_claim | mp-article | 第 5 段 | verified2 |

> 1 官方博文日期 2026-11-24 与文章「11-25 凌晨」不冲突：官方按太平洋时间发布，北京时间为 11-25 凌晨；教程双口径并列。
> 2 「0.5 元/秒」经官方渠道与媒体多方印证；「1/10」为媒体同口径转述；「远低于 Seedance 2.5 Flash」与 LibTV 首页「SD2.5 单秒最低 0.16 元」的活动价存在口径冲突，降级 single-source。

## B. 模型规格（官方）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-009 | 文章称 MAGI-2 是 480B 全模态视频模型，并称是其已知尺寸最大的视频模型。 | author_claim | mp-article | 「基本信息」段 | verified3 |
| F-010 | 官方：MAGI-2 总参数 480B、激活参数约 28B，较 Preview 扩大 4 倍以上。 | verified | sand-blog | Scaling 小节 | verified |
| F-011 | 官方：预训练数据较 Preview 扩大约 3 倍，达 4T tokens。 | verified | sand-blog | §3 | verified |
| F-012 | 官方：单次原生请求支持最多 20 个多模态参考素材（至多 10 图、5 视频、5 音频）。 | verified | sand-blog | §1 | verified |
| F-013 | 官方：最长 30 秒、1080p、25fps，原生同步生成视频与音频（对白/拟音/环境声/音乐）。 | verified | sand-blog | §1 | verified |
| F-014 | 官方：支持六种画幅、精确时间线与分镜切换控制、对已有视频的局部编辑。 | verified | sand-blog | §1 | verified |
| F-015 | 官方：MAGI-2 Preview 于 2026 年 8 月发布，约 114B 总参、约 6B 激活。 | verified | sand-blog / sand-preview | 首段 | verified |
| F-016 | 官方：Artificial Analysis Video Arena v2.1 四任务平均 Elo 由 998.5 提升至 1150.3（+151.8）。 | verified | sand-blog | 首段图表 | verified |
| F-017 | 官方：骨干为单流 Transformer + Multi-Head Latent MoE，文本/视频/音频 token 在同一连续序列中处理。 | verified | sand-blog | §2 | verified |
| F-018 | 官方：Head Parallel 先按 head 归属静态交换激活切片、再本地做 top-k 路由，跨设备通信量与 top-k 解耦。 | verified | sand-blog | §2 | verified |
| F-019 | 官方：训练栈含 MagiFSDP / MagiMoE / MagiMuon；480B 预训练同等 FLOPs 下较 LatentMoE 约 22% 训练加速。 | verified | sand-blog | §2 | verified |
| F-020 | 官方：8-head 消融在同等参数预算下验证损失低于 Standard MoE、略优于 LatentMoE，约少 23% 计算量。 | verified | sand-blog | §2 图 2 | verified |
| F-021 | 官方：数据管线在三周内完成约 10 亿样本、4T tokens 的标注（平均约 4k tokens/样本）。 | verified | sand-blog | §3 | verified |
| F-022 | 官方：刻意不过度过滤复杂素材，保留多人互动、快切、屏显文字与密集环境声。 | verified | sand-blog | §3 | verified |
| F-023 | 官方：后训练用 RL 提升视觉/声学质感；潜空间时空上采样器在放大阶段回注原始参考图，改善小脸一致性与文字清晰度。 | verified | sand-blog | §4 | verified |
| F-024 | 官方：预训练检查点在关闭 Prompt Enhancement 时仍出现数独求解、隐式叙事补全/自主分镜、跨语种翻译等涌现行为。 | verified | sand-blog | §5 | verified |
| F-025 | 官方：后训练后上述涌现行为更难诱发，团队假设为「对齐税」（aesthetics 微调收窄输出分布）。 | verified | sand-blog | §5 | verified |
| F-026 | 官方列出的局限：极高速运动偶发轨迹/连续性伪影；中远景 2D 动画局部运动过平滑；复杂声景层次与物理真实感不足。 | verified | sand-blog | §6 | verified |
| F-027 | 官方：接下来将开源 MAGI-2 并发布完整技术报告（"we will open-source MAGI-2 and publish a comprehensive technical report"）。 | verified | sand-blog | §6 | verified |

> 3 「480B」为官方规格；「尺寸最大的视频模型」为作者判断，无公开横向排名支撑，正文按作者观点呈现。

## C. 作者实测观察

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-028 | 作者称音频效果一般，约 Seedance 2.0 音频水平，接近当前 AI 短剧观感。 | author_claim | mp-article | 「基本信息」段 | single-source |
| F-029 | 作者称画面质感逊于 Seedance 2.5，但运镜表现、提示词遵循、物理表现强，废片率极低。 | author_claim | mp-article | 「基本信息」段 | single-source |
| F-030 | 运镜 case：作者用「iPhone 侧面跟拍—绕后—升至头顶—回落近景—后撤高位远景、一镜到底」提示词，称一次成功、运镜利索大胆。 | author_claim | mp-article | §1 运镜 | single-source |
| F-031 | 纸飞机多场景 case：作者称空间连贯与结构准确性好；楼梯间场景各模型均难正确呈现，改为「敞开窗户」后稳定。 | author_claim | mp-article | §1 运镜 | single-source |
| F-032 | 物理 case：单条提示词串联踹雪、糖果罐爆裂、泳池滑倒、可乐喷射、彩粉气球五个场景；作者称雪与泳池片段近乎无瑕疵。 | author_claim | mp-article | §2 物理 | single-source |
| F-033 | 作者指可乐喷射片段液体颜色错误（应为深色可乐）。 | author_claim | mp-article | §2 物理 | single-source |
| F-034 | 作者称糖果罐碎片段部分糖果出现碎裂/模糊；同场景 Seedance 2.5 除可乐瓶外整体略强。 | author_claim | mp-article | §2 物理 | single-source |
| F-035 | 剪纸风格 case：作者称模型「克制」，风格稳定、不漂移为 3D 渲染或平滑 CG。 | author_claim | mp-article | §3 风格化 | single-source |
| F-036 | 油画风格 case：厚涂颜料 + 刮刀肌理提示词，作者称效果不错。 | author_claim | mp-article | §3 风格化 | single-source |
| F-037 | 多模态参考 case：以 X 平台 @antrofrog_ 片段 + GPT 生成的角色/道具/场景参考图连线生成，作者称一致性与稳定性很好。 | author_claim | mp-article | §4 进阶场景 | single-source |
| F-038 | 科普短片 case：作者称画面自然、切镜合理，但人物配音「AI 味太重」。 | author_claim | mp-article | 写在最后 | single-source |
| F-039 | 文章称 MAGI-2 目前独家上线 LibTV。 | author_claim | mp-article | 写在最后 | verified4 |
| F-040 | 文章称 Sand.ai 表示接下来会直接开源 MAGI-2。 | author_claim | mp-article | 写在最后 | verified5 |

> 4 LibTV 官网首页挂「MAGI-2 独家首发」，LibTV 官方首发视频标题为「LibTV × SandAI 独家首发」；sand.ai 官网同时列出国际侧「Try on VidMuse · Official Partner」，故「独家」应限定为国内首发渠道。
> 5 官方原文为「将开源」的计划态（future），不是已开源；GitHub 组织页当前可检索到 MAGI-1、MAGI-2-preview，未见 MAGI-2 权重仓库。

## D. 分发、定价与生态（官方渠道/第三方）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-041 | sand.ai 官网首页提供「Try on VidMuse」入口并标注 VidMuse 为 Official Partner。 | verified | sand-site | 首页 Hero | verified |
| F-042 | LibTV 官网首页标注「MAGI-2 独家首发 · 低至 12 积分/秒」，限时活动同时标注「年卡每秒最低 5 分钱、月卡 0.24 元」「SD2.5 单秒最低 0.16 元」。 | page_fact | libtv-site | 首页 Banner | verified |
| F-043 | LibTV 官方首发视频简介称：复杂脚本毫秒级精控、SOTA 级指令遵循、抽卡成功率超 90%、最多 20 份图/视/音素材。 | page_fact | libtv-video | 视频简介 | verified6 |
| F-044 | 第三方媒体（搜狐/码荟）报道口径：480B、原生 30 秒 1080P 音视频、0.5 元/秒、约为同规格顶级模型 1/10、将尽快开放权重、发布当日 LibTV 独家首发。 | media_report | media-sohu | 检索快照 | verified7 |
| F-045 | 官方研究页与 GitHub：MAGI-1 的推理代码与权重于 2025-04-21 开源（3.8k stars）；MAGI-2 Preview 仓库公开（836 stars）。 | verified | sand-research / github-org | 研究页 / 仓库列表 | verified |

> 6 「抽卡成功率超 90%」为 LibTV 官方宣发口径，未附测试方法与样本量，按「渠道自述」引用。
> 7 搜狐/码荟为芯片与 AI 产业媒体，属厂商生态侧转述；正文仅作交叉印证，不作为独立第三方复测。检索快照未保留直达 URL，故不入 frontmatter sources。
