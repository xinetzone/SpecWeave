# Seed Audio 1.5 事实登记（facts.md）

> R 阶段双份 F 编号登记之一（另一份为 bundle `references/article-source.md`），两处编号集合必须完全一致（F-001~F-066）。
> status 取值：`verified`（官方原文/官方文档直接确认）、`self-reported`（厂商自宣成效数字，仅厂商单源）、`customer_claim`（客户自述引语）、`media-reported`（第三方媒体转述）、`single-source`（单源不可交叉核验）、`chart-read`（图表读数，未逐点核验）。

## A. 发布与分发

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-001 | 公文标题《Seed Audio 1.5：看懂画面，更懂配音》，公众号「火山引擎」，发布时间戳 `ct=1796022254` → 2026-11-30 15:04（+08:00）。 | page_fact | mp-huo | 文首 | verified |
| F-002 | 字节跳动 Seed 官方博客同文标题《从音频创作走向专业生产｜Seed Audio 1.5 正式发布》，发布日期 2026-11-30，分类「语音智能」。 | verified | seed-blog | 文首日期/分类 | verified |
| F-003 | 官方将升级概括为三方面：全模态参考创作音频、音频要素分轨输出、单次最长 6 分钟且声音编排更精准。 | verified | seed-blog | 开篇 | verified |
| F-004 | 单次生成时长由约 2 分钟提升至最长 6 分钟。 | verified | seed-blog / mp-huo | 开篇 / 第 3 段 | verified |
| F-005 | 最多支持 6 个声音参考（博客原文「支持用户单次输入 6 个音频作为参考素材」）。 | verified | seed-blog | 全模态参考节 | verified |
| F-006 | 支持独立输出人声、音效、环境声等轨道，并可进一步按角色或声音类别拆分。 | verified | seed-blog | 开篇 | verified |
| F-007 | 新增视频模态参考；已具备文本、音频、视频全模态参考能力，支持不同模态灵活组合。 | verified | seed-blog | 开篇 | verified |
| F-008 | 已支持 30 个语种的视频翻配（博客表述为「30 多个语种」，公众号正文同为「30 个语种」与「30 多个语种」并用）。 | verified | seed-blog / mp-huo | 全模态参考节 / 翻配段 | verified |
| F-009 | 时间戳控制由对白扩展到音乐、音效、环境声等全部音频要素。 | verified | seed-blog | 开篇 | verified |
| F-010 | 发布时已上线即梦、剪映等平台；API「将于本周上线火山引擎（方舟）」。 | verified | seed-blog / mp-huo | 开篇 | verified |
| F-011 | 公众号列出已接入的 7 个应用：即梦、剪映、LibTV、TapNow、芒果灵创、北影研究院、跳跃视界。 | page_fact | mp-huo | 第 4 段 | verified |
| F-012 | 项目主页为 `https://seed.bytedance.com/seedaudio1_5`。 | verified | seed-blog | 开篇引用块 | verified |
| F-013 | 体验入口：①即梦网页版-创作-生成-音频生成；②剪映 PC 专业版-轨道音频模块／剪映 Hub 音频生成。 | verified | seed-blog | 开篇引用块 | verified |
| F-014 | 针对文本参考新增「提示词优化 Skill」：保留台词与明确要求，补充可执行的表演、音乐、环境声、音效与时间组织描述。 | verified | seed-blog | 全模态参考节 | verified |
| F-015 | 火山方舟 API 计划 12 月 2 日上线（媒体口径，非官方公告原文）。 | media_report | mp-51allai | 摘要 | media-reported |
| F-016 | 即梦 11-30 至 12-14 会员活动：以 2599 元高级会员年卡折算，视频参考每分钟 1.75 元，其余参考输入每分钟 0.35 元。 | media_report | mp-51allai | 第 3 节 | media-reported |
| F-017 | BytePlus ModelArk 的 ComfyUI 节点支持 Seed Audio 1.5 的 `video to audio` 模式，可返回音频与带生成音轨的视频；翻配可输出字幕文件。 | media_report | mp-51allai | 第 2、3 节 | media-reported |

## B. 机制（官方叙述）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-018 | 模型据参考视频画面定位发声事件：口部运动↔对白区间，物体接触↔瞬态音效，场景切换↔环境声与潜在的音乐转变。 | verified | seed-blog | 全模态参考节 | verified |
| F-019 | 文本补充画面无法确定的信息，如旁白、画外音。 | verified | seed-blog | 全模态参考节 | verified |
| F-020 | 参考音频被编码为声学条件，控制「谁说哪句话、使用哪种声音」。 | verified | seed-blog | 全模态参考节 | verified |
| F-021 | 将视频表征与文本、音频表征融合到统一条件空间，并在同一时间轴上完成跨模态对齐，使模型既理解全局也能定位局部事件。 | verified | seed-blog | 全模态参考节 | verified |
| F-022 | 基于压缩后的声学表征进行长序列建模，将单次输出从约 2 分钟扩展至最长 6 分钟。 | verified | seed-blog | 6 分钟节 | verified |
| F-023 | 分轨将输入音频与文本指令融合为统一的联合表征，让文本指令直接参与音频内容的识别与拆分。 | verified | seed-blog | 分轨节 | verified |
| F-024 | 可按指令提取单个角色语音、某个具体音效，或「人声+音效」「音效+音乐」等组合；区别于只能提取预设单一类别的常见分轨。 | verified | seed-blog | 分轨节 | verified |
| F-025 | 分轨后多条轨道重组时，在角色音色、事件位置、响度关系、空间感上彼此对齐，并与完整混音一致。 | verified | seed-blog | 分轨节 | verified |
| F-026 | 翻配流程：先理解视频中目标语言的整体表达，再按原视频说话区间调整句长与停顿，同时还原音色、情绪、呼吸、笑声等副语言特征，最终沿用原视频时间线输出。 | verified | seed-blog | 翻配节 | verified |
| F-027 | 官方称 1.5 进一步增强了声音的细节、层次与空间感，近远关系更清晰、声场更具纵深。 | self_reported | mp-huo | 第 6 段 | self-reported |

## C. 评测（厂商自述）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-028 | 评测为**主观评测**，覆盖全模态参考、视频翻配、音频分轨输出、时间戳控制四个维度。 | verified | seed-blog | 评测结果节 | verified |
| F-029 | TV2A 与 TAV2A 任务「保持高可用率」；官方图为可用率柱状图，读数落在 98%~99% 区间。 | self_reported | seed-blog | 评测图 (a) | chart-read |
| F-030 | T2A 与 TA2A 任务上，中/英/多语种输出相较 Seed Audio 1.0 明显提升（官方图为 CMOS 柱状图）。 | self_reported | seed-blog | 评测图 (b) | self-reported |
| F-031 | 相比 1.0，在 13 个高优语种上均有提升，指令遵循与人声自然度呈稳定增长。 | self_reported | seed-blog | 多语种评测段 | self-reported |
| F-032 | 视频翻配对比 11Labs，在翻译质量、音频质量、音画同步三方面均表现明显优势。 | self_reported | seed-blog / fal-news | 翻配评测段 | self-reported |
| F-033 | 纯人声分轨可用率超过 96%；人声/音乐/音效共存复杂音频下可用率与优良率均明显高于其他模型。 | self_reported | seed-blog | 分轨评测段 | self-reported |
| F-034 | 时间戳控制在 T2A/TA2A/TV2A/TAV2A 四任务上可用率均超 85%，优良率均超 73%。 | self_reported | seed-blog | 时间戳评测段 | self-reported |
| F-035 | 官方自述局限：①长时复杂音频仍可能出现少量指令遵循遗漏；②低资源语种及口音需更多高质量数据改善韵律与文化语境；③分轨仍可能存在少量声音泄漏；④复杂时间戳的精确遵循需持续优化。 | verified | seed-blog | 写在最后 | verified |
| F-036 | 路线图：后续上线视频配音 Agent（上传视频+简述要求即出完整音频）；有声剧端到端方案（原文解析→电影化剧本编排→角色音色设计→生成→质检与衔接→章节级/全书级交付）。 | verified | seed-blog | 写在最后 | verified |

## D. 前代 Seed Audio 1.0

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-037 | Seed Audio 1.0 发布博客发布于 2026-07-20，标题《从"会说"走向"会创作"｜ Seed Audio 1.0 音频创作模型发布》。 | verified | seed-blog-1-0 | 文首日期 | verified |
| F-038 | 1.0 面向完整声音场景，在统一框架下联合建模人声、音效、环境声，端到端完成影视级音频创作。 | verified | seed-blog-1-0 | 开篇 | verified |
| F-039 | 1.0 训练通用声学编码器，将各类音频要素映射到统一声学表征，而非按任务独立编码。 | verified | seed-blog-1-0 | 核心思路段 | verified |
| F-040 | 1.0 先将创作意图拆解为结构化时间线（角色、台词、情绪、音效的进入时机），时间控制支持 100ms 间隔精度。 | verified | seed-blog-1-0 | 时间控制段 | verified |
| F-041 | 1.0 单次可生成约 2 分钟音频，可在此基础上继续延长，并保持角色音色与表达一致；支持零样本生成与参考音频引导。 | verified | seed-blog-1-0 | 长音频段 | verified |
| F-042 | 1.0 覆盖 20+ 语种（含中、英、日、韩、西班牙、印尼、德、法、泰、越等）。 | verified | seed-blog-1-0 / seed-page-1-0 | 多语种段 | verified |
| F-043 | 1.0 支持「单音色、多角色」：同一音色通过差异化演绎塑造不同人物。 | verified | seed-blog-1-0 | 音色段 | verified |
| F-044 | 1.0 官方评测：多场景音频生成多数场景可用率已达 90% 以上；多语种自然度大部分语言 MOS 超 4 分，指令遵循除越南语外其余语言 MOS 高于 3.5 分。 | self_reported | seed-blog-1-0 | 评测结果节 | self-reported |
| F-045 | 1.0 博客「写在最后」提出后续方向：支持视频参考等更多模态输入、满足长音频与分轨等更复杂需求。 | verified | seed-blog-1-0 | 写在最后 | verified |

## E. 现行接口契约（seed-audio-1.0，非 1.5 口径）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-046 | 音频生成 HTTP 接口：`POST https://openspeech.bytedance.com/api/v3/tts/create`，新版控制台用 `X-Api-Key` 单头鉴权（旧版为 `X-Api-App-Id` + `X-Api-Access-Key` 双头）。 | verified | volc-api | 请求头节 | verified |
| F-047 | 截至 2026-12-01，该接口 `model` 字段**仅支持 `seed-audio-1.0`**，未列 `seed-audio-1.5`；文档声明「单次最长可生成 120 秒音频」。 | verified | volc-api | model 参数/开篇 | verified |
| F-048 | `text_prompt` 最大 3000 字符；参考音频通过 `@音频N` 引用，上传顺序须与编号严格对应。 | verified | volc-api | text_prompt 节 | verified |
| F-049 | 参考音频最多 3 条，单条时长 ≤30 秒、大小 ≤10MB（wav/mp3/pcm/ogg_opus）；参考图片最多 1 张、≤10MB（jpeg/png/webp）；图片参考与音频参考不可混用。 | verified | volc-api | references 节 | verified |
| F-050 | 响应 `original_duration` 上限 120 秒，为计费依据；`url` 为带 2 小时有效期的音频地址。 | verified | volc-api | 响应体 | verified |
| F-051 | `audio_config` 支持 `format`(wav/mp3/pcm/ogg_opus)、`sample_rate`、`speech_rate`[-50,100]、`loudness_rate`[-50,100]、`pitch_rate`[-12,12]、`enable_subtitle`（开启后返回字级时间戳）。 | verified | volc-api | audio_config 节 | verified |
| F-052 | 支持显式水印 `aigc_watermark` 与隐式元数据水印 `aigc_metadata`，并可填 `content_producer`/`produce_id`/`content_propagator`/`propagate_id`。 | verified | volc-api | watermark/metadata 节 | verified |
| F-053 | 该接口文本参考生成时 `model` 支持 17 个语种（中、英、日、韩、墨西哥-西班牙、西班牙、德、法、巴西-葡萄牙、泰、越、马来、印尼、菲律宾、意大利、俄、荷兰、波兰、瑞典、土耳其）。 | verified | volc-api | model 语种列表 | verified |

## F. 客户自述（公众号图内引文）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-054 | LibTV：结合视频参考可更快完成人声、音效与配乐生成，声音与画面贴合度更高。 | customer_claim | mp-huo | 图 3 引文 | customer_claim |
| F-055 | TapNow：对画面的理解可直接用起来，拆音轨给用户更多可调空间，实际使用非常实用。 | customer_claim | mp-huo | 图 4 引文 | customer_claim |
| F-056 | 芒果灵创：音色参考数量增加，可驾驭 AI 剧多角色对话；6 分钟直出免分段拼接，后期可按内容类型/角色拆分单独调整。 | customer_claim | mp-huo | 图 5 引文 | customer_claim |
| F-057 | 北影研究院：6 分钟超长直出与更多音频参考方式，让长剧集声音表达更自然、更有影视质感。 | customer_claim | mp-huo | 图 6 引文 | customer_claim |
| F-058 | 跳跃视界（麦芽旗下一站式 AI 视频生产平台）：全网首发接入，在画布音频节点实现配音、翻配、音效与配乐一站生成，并支持独立分轨输出。 | customer_claim | mp-huo | 图 7 引文 | customer_claim |
| F-059 | 案例：《神的遗迹》3 分钟预告片为欧逸文化出品、孙喆导演的 AIGC 作品，经 1.5 重配后强调配乐张力与爆炸、鸣笛等战争音效。 | self_reported | mp-huo | 第 9 段 | self-reported |

## G. 生态、定价与竞争口径（第三方）

| F | claim | type | source_id | locator | status |
|---|-------|------|-----------|----------|--------|
| F-060 | 官方英译对比图数值（英→多语）：整体 MOS 1.73 vs 11Labs 1.49；翻译质量 1.70 vs 1.42；音频质量 1.54 vs 1.23；音画同步 1.99 vs 1.84；中→多语整体 1.73 vs 1.53、翻译质量 1.66 vs 1.48。 | self_reported | fal-news / seed-blog | 对比图表 | self-reported |
| F-061 | 第三方报道称 Seed Audio 1.5 已在 fal 上线四类端点：整段视频翻译配音（含字幕）$0.90/分钟、按时间轴重演台词 $0.60/分钟、文本或图片生成语音音乐音效 $0.15/分钟、从成品混音拆轨 $0.05/分钟；并称 ElevenLabs Dubbing v2 为 $2.20/分钟。 | media_report | fal-news | 定价段 | media-reported |
| F-062 | 同一报道称 ElevenLabs 支持 92 种语言翻配，Seed Audio 1.5 为 30 种，其更便宜的 v1 配音为 $0.50/分钟。 | media_report | fal-news | 段末 | media-reported |
| F-063 | 该报道称 Seed Audio 1.5 于 2026-11-30 宣布，可通过文本、音频、图片或视频参考生成声音，亦可在 CapCut（剪映）与 Dreamina（即梦）内使用，方舟 API「本周」上线。 | media_report | fal-news | 摘要段 | media-reported |
| F-064 | 第三方转售平台列出：视频参考 4–360 秒、最高 1080p、可叠加 0–6 段参考音频、1 张参考图；分轨可按提示词指定目标 stem；翻配支持 30 语种与双语字幕、术语表规则。 | single-source | xinyu | 能力页 | single-source |
| F-065 | 公众号图内按区域列出翻配语种标签共 **31 个**：亚洲 9（中文、日语、韩语、泰语、印尼语、越南语、马来语、菲律宾语、印地语）；欧洲 18（英语、德语、法语、意大利语、西班牙语、葡萄牙语、荷兰语、俄语、波兰语、土耳其语、瑞典语、芬兰语、丹麦语、挪威语、捷克语、匈牙利语、希腊语、罗马尼亚语）；美洲 3（墨西哥西班牙语、巴葡、西班牙语）；中东 1（阿拉伯语）。西班牙语在欧、美各出现一次，标签数与官方「30 种」口径不完全对应。 | page_fact | mp-huo | 图 #02 | verified |
| F-066 | Seed Audio 1.0 系列把**文本、音频、图片**作为输入，可一次生成含对白、音效、音乐在内的目标音频（图片参考在现行 API 中对应 `image_url`/`image_data`，见 F-049）。 | verified | mp-huo / volc-api | 第 2 段 / references 节 | verified |

## 口径冲突与勘误

1. **语种口径**：官方博客并用「30 个语种」与「30 多个语种」；第三方一律写 30。正文按「30 种目标语言」表述，并注明官方另有「30 多个」的说法。
2. **参考音频数量**：1.5 支持 6 段参考音频，**现行 1.0 API 限 3 条**——两者不可混写，正文必须标注版本。
3. **单次时长**：1.5 为 6 分钟，**现行 1.0 API `original_duration` 上限 120 秒**——同上，必须标注版本。
4. **API 上线时点**：11-30 官方口径「本周上线」，媒体口径「计划 12 月 2 日上线」，而 12-01 官方 API 文档仍只列 `seed-audio-1.0` → 判定为**尚未上线**，正文按「上线窗口内」处理。
5. **1.0 发布日**：Seed 官方博客为 2026-07-20；另有百科口径称火山引擎 FORCE 大会 2026-06-23 发布 `Doubao-Seed-Audio 1.0` 并开启邀测。二者为不同发布面（Seed 团队模型发布 vs 火山引擎产品化/邀测），无佐证不合并。
6. **图表读数**：TV2A/TAV2A 可用率 98%~99% 系官方柱状图的目视读数，官方正文只写「高可用率」，故降级为 `chart-read`，正文不得当作精确数字引用。
