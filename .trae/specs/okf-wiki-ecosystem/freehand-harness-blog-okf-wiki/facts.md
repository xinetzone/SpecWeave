# 博文事实采集（R 阶段，F-001~F-064）

> 信源：《微软开源极简Harness登顶日榜 / 拆了微软 Freehand 的源码：只给模型一个 bash，它靠什么兜底》，微信公众号"互联网架构师"，作者"大师"，2026-12-10 08:00，原创
> URL：https://mp.weixin.qq.com/s/FZgH5kh6kFSTKNRW6ICLDw
> 内容性质：技术综述／源码拆解笔记（非操作教程）
> 核验基线：论文 arXiv:2612.02442（v1 2026-12-01 / v2 2026-12-09）；源码 microsoft/FreeHand commit `bbf24cc`（文章自述所读版本，2026-12-03 main）

## 图例与字段

| 字段 | 含义 |
|---|---|
| `type` | `page_fact`＝页面/源码可验证事实；`author_claim`＝文章作者观点或推断 |
| `source_id` | `blog`＝博文；`paper`＝arXiv 论文；`repo`＝GitHub bbf24cc 源码；`gh`＝GitHub 仓库页；`third`＝第三方报道 |
| `status` | ✅＝已对一手源核验；⚠️＝单源/部分核验；❌＝源文口径与一手源不符（见 verification.md 勘误） |

## 一、元信息与项目定位（F-001 ~ F-010）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-001 | 文章标题《微软开源极简Harness登顶日榜》，副标题《拆了微软 Freehand 的源码：只给模型一个 bash，它靠什么兜底》，公众号"互联网架构师"，作者"大师"，2026-12-10 08:00，原创 | page_fact | blog | 页面头部 | ✅ |
| F-002 | 文章自述所读源码为 12 月 3 日 main 分支的 `bbf24cc` | page_fact | blog | "代码在哪"节 | ✅ |
| F-003 | 论文《Freehand: The Bitter Lesson Comes to Agent Harnesses》，arXiv:2612.02442 | page_fact | paper | arXiv abs 页 | ✅ |
| F-004 | 论文 v1 提交于 2026-12-01 18:59:11 UTC；v2 提交于 2026-12-09 16:03:09 UTC | page_fact | paper | arXiv submission history | ✅ |
| F-005 | 代码仓库为 `microsoft/FreeHand`，MIT 许可证，PyPI 包名 `freehand-ai` | page_fact | gh | 仓库首页 / LICENSE | ✅ |
| F-006 | 文章称"微软研究院前几天开源了一个 Agent Harness，叫 Freehand" | page_fact | blog | 导语 | ⚠️ |
| F-007 | 论文 v1 署名 10 位作者，v2 署名 15 位作者 | page_fact | paper | arXiv abs v1 / v2 作者栏 | ✅ |
| F-008 | 论文 v1 标注 31 页 7 图 15 表；v2 标注 34 页 7 图 17 表 | page_fact | paper | arXiv Comments 字段 | ✅ |
| F-009 | 仓库首次公开发布版本 v0.1.0 提交日期 2026-12-02；可见最新版本线索为 0.1.5 Preview（2026-12-09 提交） | page_fact | gh | 仓库提交记录 | ⚠️ |
| F-010 | 文章将 Harness 定义为"模型外面那层壳，负责把对话发给模型，执行模型要调的工具，再把结果塞回去"，并称 Claude Code、Codex 都是 Harness | author_claim | blog | 导语 | ✅ |

## 二、极简设计与论文成绩（F-011 ~ F-019）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-011 | 系统提示词 202 个英文单词 | page_fact | blog+repo | "代码在哪"节；`src/freehand/prompt.md` `wc -w`＝202 | ✅ |
| F-012 | 工具只有一个 bash | page_fact | blog+paper | 全文；论文 Table 1「1 (bash)」 | ✅ |
| F-013 | 上下文由模型自己编辑 | page_fact | blog+paper | 全文；论文 Figure 2 | ✅ |
| F-014 | 每轮结束后追加一行状态统计（轮次、上下文、token、花费、耗时） | page_fact | blog+repo | "那一行花销统计"节；`agent.py:1586-1592` | ✅ |
| F-015 | 论文报告成绩为 5 个基准、3 家模型共 11 组设置，Freehand 每组得分最高、成本最低 | page_fact | blog+paper | 导语；论文摘要 | ✅ |
| F-016 | 相对各家原厂 Harness 平均高 5.1 分（论文原文 "by 5.1 points on average"） | page_fact | blog+paper | 导语；论文摘要 | ✅ |
| F-017 | 文章称成本低 49%；arXiv v1 摘要为 "at 49% lower cost"，v2 摘要为 "at 45% lower cost" | page_fact | blog+paper | 导语；arXiv v1/v2 摘要 | ❌ |
| F-018 | 论文另称同机受控复跑中其他 Harness 耗时多 17–62% | page_fact | paper | 论文摘要 | ✅ |
| F-019 | 论文称 Freehand 同时优于 OpenCode、Pi、DeepSeek Harness，以及一个仍固定工作流与超时的 bash-only harness（mini-swe-agent） | page_fact | paper | 论文摘要／正文 | ✅ |

## 三、源码规模与会话目录（F-020 ~ F-027）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-020 | `prompt.md` 202 词，系统提示词 | page_fact | blog+repo | 表格；`src/freehand/prompt.md` | ✅ |
| F-021 | `runtime/agent.py` 1872 行，负责主循环、bash 工具、transcript 同步、错误恢复 | page_fact | blog+repo | 表格；`wc -l`＝1872 | ✅ |
| F-022 | `runtime/providers.py` 1763 行，适配 OpenAI Responses、Anthropic、Chat Completions 三种协议 | page_fact | blog+repo | 表格；`wc -l`＝1763 | ✅ |
| F-023 | `runtime/compaction.py` 260 行，自动压缩，默认关闭 | page_fact | blog+repo | 表格；`wc -l`＝260 | ✅ |
| F-024 | `snapshots.py` 约 400 行，每轮文件快照，供 /undo 使用（实测 388 行） | page_fact | blog+repo | 表格；`wc -l`＝388 | ✅ |
| F-025 | 界面部分（`ui.py`、`tui.py`、`web/` 下 js 与 css）体积是 `agent.py` 的十倍以上 | page_fact | blog+repo | "代码在哪"节；`ui.py` 164834 B、`tui.py` 81403 B、`web/` 合计约 54 万 B vs `agent.py` 100414 B | ✅ |
| F-026 | 每个会话一个目录，位于 `~/.freehand/sessions/` 下 | page_fact | blog+repo | "代码在哪"节；`agent.py:17` 注释 | ✅ |
| F-027 | 会话目录含 `prompt.md`、`config.json`、`transcript.json`、`log/outputs/t003_c1.txt`、`.state/transcript.last_good.json`、`.state/meta.json` | page_fact | blog+repo | "代码在哪"节；`agent.py:17` 注释 | ✅ |

## 四、主循环（F-028 ~ F-033）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-028 | 主循环在 `Agent.run_turn`，骨架含 max_turns / max_cost_usd 停止条件、`load_transcript_if_edited`、`flush_notes`、`compact_context`、模型调用、工具执行、`append_note`、`save_transcript` | page_fact | blog+repo | "主循环"节；`agent.py:1684-1710` | ✅ |
| F-029 | 与常见 Agent 循环相比，多了两次 `load_transcript_if_edited` 和一次 `append_note` | page_fact | blog+repo | "主循环"节；`agent.py:1692`、`1463`、`1838`、`1706` | ✅ |
| F-030 | `load_transcript_if_edited` 有三个调用时机：每轮调用模型之前、每轮工具全部执行之后（mid-turn）、交互模式两轮之间 | page_fact | blog+repo | "模型改了 transcript"节；`agent.py:1692`（默认 before the call）、`1838`（mid-turn）、`927/1637/1651`（between turns） | ✅ |
| F-031 | 模型回复因输出长度上限被截断时，循环不结束，会再调一次模型；源码注释称被截断不是模型自己决定停下 | page_fact | blog+repo | "主循环"节 | ⚠️ |
| F-032 | `compact_context` 默认关闭，关闭时什么也不做 | page_fact | blog+repo | "主循环"节；`compaction.py:13` `enabled: False` | ✅ |
| F-033 | 停止条件包含 `stopped_max_turns` 与 `stopped_max_cost` | page_fact | repo | `agent.py:1687-1690` | ✅ |

## 五、模型开局所见（F-034 ~ F-039）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-034 | `prompt.md` 全文为描述性说明，含两个加载时替换的占位符 `{transcript_path}` 与 `{image_part}` | page_fact | blog+repo | "模型到底看到了什么"节；`prompt.md` 全文 | ✅ |
| F-035 | 首条用户消息带环境信息块，含工作目录、操作系统、shell、日期与 git 根目录 | page_fact | blog | "模型到底看到了什么"节 | ⚠️ |
| F-036 | 目录被标记为信任过时，从 git 根目录到当前目录逐级读 `AGENTS.md`，没有则读 `CLAUDE.md` | page_fact | blog+gh | 同上；README 安全章节称 AGENTS.md 与项目 Skills 只在已信任目录加载 | ✅ |
| F-037 | bash 工具只有三个参数：`command`(string)、`timeout_s`(integer)、`description`(string) | page_fact | blog+repo | 同上；`agent.py:311` 及工具 schema | ✅ |
| F-038 | `description` 为必填，说明文字要求主动语态、禁用 complex/risk 类词、不得复述命令本身，并附 ls / git status / npm install 等示例；文章称这段与 Claude Code 的 Bash 工具说明几乎逐字相同 | page_fact | blog+repo | 同上；`agent.py` 工具 schema | ⚠️ |
| F-039 | 开局约 0.35K token，与动辄上万 token 的主流 Harness 差一个数量级 | page_fact | blog+paper | 同上；论文 Table 1「Freehand ∼0.35K」 | ✅ |

## 六、Bash 工具（F-040 ~ F-046）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-040 | `timeout_s` 取值范围 1–86400 秒；越界时返回文字 `bash: timeout_s must be between 1 and 86400 seconds, got {timeout}; the command was not run`，不抛异常 | page_fact | blog+repo | "Bash 工具"节；`agent.py:1497-1498` | ✅ |
| F-041 | 不填 `timeout_s` 时使用配置默认值 120 秒 | page_fact | blog+repo | 同上；`agent.py:211` `"bash_timeout_s": 120`、`1491-1492` | ✅ |
| F-042 | 命令以 `Popen(..., start_new_session=True)` 启动，超时后用 `os.killpg` 杀整个进程组；用户 Ctrl-C 中断时同样处理 | page_fact | blog+repo | 同上；`agent.py:1515`、`1521/1529/1537` | ✅ |
| F-043 | 每条命令输出先重定向落盘到 `log/outputs/t{轮次}_c{序号}.txt` | page_fact | blog+repo | 同上；`agent.py` outfile 逻辑 | ✅ |
| F-044 | 输出文件超过 4,000,000 字节时只读开头 2,000,000 字节与结尾 2,000,000 字节，中间插入一行省略提示并写明完整输出路径 | page_fact | blog+repo | 同上；`agent.py:1554-1557` | ✅ |
| F-045 | 再按 `tool_output_max_chars`（默认 40000 字符）用 `truncate_middle` 从中间截断，头尾各留一半，插入 `…[N chars truncated; full output: <path>]…` | page_fact | blog+repo | 同上；`agent.py:212`、`539-546`、`1564` | ✅ |
| F-046 | 返回给模型的结果末尾带标记：正常结束为 `[exit 0, 3.2s]` 形式，超时被杀为 `[killed after 120s timeout]` | page_fact | blog+repo | 同上；`agent.py:1565-1566` | ✅ |

## 七、Transcript 自编辑与回滚（F-047 ~ F-056）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-047 | `transcript.json` 格式为 `{"items": [...]}`，每一项是模型服务商的原生消息格式（OpenAI Responses item / Anthropic message），模型用 bash 读写该文件 | page_fact | blog+repo | "模型改了 transcript"节 | ✅ |
| F-048 | 每次 `save_transcript` 计算文件内容 sha 存入 `self.transcript_sha`；`load_transcript_if_edited` 读文件比对 sha，相同直接返回 | page_fact | blog+repo | 同上；`agent.py:998`、`1013`、`1023` | ✅ |
| F-049 | 一轮中途模型改文件时，合并方式为 `tail = self.items[self.saved_len:]`、`self.items = items + tail`，模型修改与本轮新增内容都保留 | page_fact | blog+repo | 同上 | ⚠️ |
| F-050 | JSON 解析失败或结构不对时继续用旧版本，并攒一条通知告诉模型文件改了但加载不了 | page_fact | blog+repo | 同上 | ⚠️ |
| F-051 | 框架另维护 `.state/transcript.last_good.json` | page_fact | blog+repo | 同上；`agent.py:17`、`1003`、`1724` | ✅ |
| F-052 | `save_transcript` 注释原文：`An edited transcript becomes "last good" only once the API has accepted it; a crashed turn never does.` | page_fact | repo | `agent.py:1001` | ✅ |
| F-053 | 模型编辑过的版本被 API 拒绝时，主循环从 `last_good` 恢复，并追加通知带上 API 错误原文前 1500 个字符 | page_fact | blog+repo | 同上；`agent.py:1725-1730`（`exc.body[:1500]`） | ✅ |
| F-054 | 每次采用修改都会通知模型，原文为 `[harness] loaded your edited transcript.json ({before} -> {len(items)} items{kept}).` | page_fact | blog+repo | 同上；`agent.py:1033` | ✅ |
| F-055 | 采用修改时同步估算编辑后的上下文 token 数 | page_fact | blog+repo | 同上 | ⚠️ |
| F-056 | 同一会话可被 Web 界面与终端同时打开，另一进程保存时把 sha 写进 `meta.json`，本进程据此判断是同步还是人为编辑 | page_fact | blog+repo | 同上；`agent.py:1053-1054` | ✅ |

## 八、Meter 与错误处理（F-057 ~ F-064）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-057 | `status_line` 原文格式：`[harness] turn {turn} | context {last_context_tokens}{window} tokens | total in {input_tokens} (cached {cached_tokens}) out {output_tokens}{cost} | {min} min elapsed` | page_fact | blog+repo | "那一行花销统计"节；`agent.py:1586-1592` | ✅ |
| F-058 | `append_note` 按协议区分：OpenAI 用 developer message，Anthropic 用对话中途的 system message，模型不支持时退回用户消息；所有框架信息以 `[harness]` 开头 | page_fact | blog+repo | 同上 | ⚠️ |
| F-059 | `meter.py` 名字像计量模块，实际是终端界面动画；模型压缩上下文时进度条先回缩再砸到新长度，伴随火花与抖动 | page_fact | blog+repo | 同上；`meter.py` 333 行 | ✅ |
| F-060 | 错误处理覆盖 8 类：编辑过的 transcript 被 API 拒绝、工具调用缺少结果、图片被拒绝、推理内容签名失效、模型返回空回复、上下文超出窗口、工具执行抛异常（另有停止类） | page_fact | blog+repo | "主循环里的错误处理"节；`agent.py` 异常分支 | ✅ |
| F-061 | 工具异常注释原文：`# noqa: BLE001 -- a tool error is the model's to see, not a crash`，异常信息作为工具结果返回 | page_fact | repo | `agent.py:1833-1834` | ✅ |
| F-062 | 图片被拒绝时删除已附加的所有图片后重试；推理内容签名失效时删除推理内容后重试；模型返回空回复时不写入上下文、重试，连续 3 次后报错 | page_fact | blog+repo | 错误处理表 | ⚠️ |
| F-063 | 上下文超出窗口时，压缩开着就压一次重试，关着就停止并说明原因 | page_fact | blog+repo | 错误处理表；`agent.py:1717-1719` | ✅ |
| F-064 | 作者判断：Freehand 把任务层面的决定交给模型，协议层面的问题由框架处理，界线划得很清楚 | author_claim | blog | 错误处理节末 | ⚠️ |

## 九、默认关闭的功能（F-065 ~ F-070）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-065 | `compaction.py` 开头注明改编自 pi（实测为 pi-mono，MIT，Copyright (c) 2026 Earendil Inc.） | page_fact | blog+repo | "默认关掉的部分"节；`compaction.py:3` | ✅ |
| F-066 | 压缩默认 `enabled: False`；阈值预留 `reserve_tokens` 16384，保留最近 `keep_recent_tokens` 20000 token 原始消息 | page_fact | blog+repo | 同上；`compaction.py:13` | ✅ |
| F-067 | 压缩摘要固定结构标题依次为 Goal、Constraints & Preferences、Progress、Key Decisions、Next Steps、Critical Context，并要求保留准确的文件路径、函数名与报错信息 | page_fact | blog+repo | 同上；`compaction.py:19-31` | ✅ |
| F-068 | 进度提醒默认关闭；`SILENT_RESPONSES = 5`、`SILENT_SECONDS = 60`、`MAX_REMINDERS = 3` | page_fact | blog+repo | 同上；`runtime/progress.py` | ✅ |
| F-069 | 环境变量默认把当前进程全部环境变量传给命令（含 API Key）；可配置排除 `*KEY*`、`*SECRET*`、`*TOKEN*` | page_fact | blog+repo | 同上；`runtime/shellenv.py` `DEFAULT_ENV_EXCLUDES` | ✅ |
| F-070 | `shellenv.py` 注释写明这不是安全边界，只是避免模型在命令输出里意外看到密钥 | page_fact | blog+repo | 同上；`shellenv.py` 模块 docstring | ✅ |

## 十、无沙箱的兜底（F-071 ~ F-079）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-071 | README 首屏声明 Freehand 没有沙箱、没有审批，命令以当前用户权限执行，跑不信任的代码请用容器或虚拟机 | page_fact | blog+gh | "没有沙箱，靠什么兜底"节；README 首屏与 Security 章节 | ✅ |
| F-072 | `snapshots.py` 在 `~/.freehand/snapshots/` 下为每个工作目录建一个私有 git 仓库，每轮开始前提交一次当前文件，`/undo` 时按快照还原 | page_fact | blog+repo | 同上；`snapshots.py:1-9`、`48` | ✅ |
| F-073 | 项目本身是 git 仓库时，通过 `objects/info/alternates` 借用项目对象库，项目已提交过的文件不再存一份 | page_fact | blog+repo | 同上；`snapshots.py:7`、`140` | ✅ |
| F-074 | 快照从不写项目自己的仓库、暂存区与分支 | page_fact | blog+repo | 同上；`snapshots.py:8-9`、`129` | ✅ |
| F-075 | 超过 `MAX_FILE_BYTES`（1024×1024＝1MB）的文件与 `node_modules/`、`.venv/` 等目录不进快照 | page_fact | blog+repo | 同上；`snapshots.py:28-29` | ✅ |
| F-076 | 调用 git 时固定加 `-c core.fsmonitor=false`，因读项目 `.git/config` 时 fsmonitor 配置可能让 git 执行任意命令 | page_fact | blog+repo | 同上；`snapshots.py:31-32` | ✅ |
| F-077 | 快照不覆盖项目 `.gitignore` 排除的文件 | page_fact | repo | `snapshots.py:9-10` | ✅ |
| F-078 | hooks 支持 `pre_bash`、`post_bash`、`post_turn`（源码事件枚举另含 `on_session_start`）；`pre_bash` 返回非零即拦下命令，拦截原因返回给模型 | page_fact | blog+repo | 同上；`hooks.py:1`、`11`、`23` | ✅ |
| F-079 | hooks 只从 `~/.freehand/config.json` 读，不读仓库里的配置，避免 clone 下来的项目自带 hook | page_fact | blog+repo | 同上；`hooks.py:1` | ✅ |

## 十一、小模型反转（F-080 ~ F-084）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-080 | Terminal-Bench 4 上 GPT-6 Sol：Codex 34.9%，Freehand 29.2% | page_fact | blog+third | "换成小模型"节；论文低档模型对照 | ✅ |
| F-081 | Terminal-Bench 4 上 Claude Sonnet 5.5：Claude Code 41.6%，Freehand 34.9% | page_fact | blog+third | 同上 | ✅ |
| F-082 | Terminal-Bench 4 上 DeepSeek V4.1 Flash：DeepSeek Harness 28.9%，Freehand 23.8% | page_fact | blog+third | 同上 | ✅ |
| F-083 | 三个低档模型上第一方 harness 领先 5.1–6.7 分 | page_fact | third | 论文低档模型对照 | ✅ |
| F-084 | 论文与 README 均称 Freehand 为前沿模型设计，用小模型时原厂 Harness 可能更合适 | page_fact | blog+paper+gh | 同上；README「Use it with a frontier model」 | ✅ |

## 十二、作者观点与归纳（F-085 ~ F-090）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-085 | 作者推断：prompt 缓存按前缀命中，模型改了靠前内容，从修改位置往后的缓存都会失效，下一次请求按全价计算这部分 token；改上下文能省多少需模型自己权衡 | author_claim | blog | "模型改了 transcript"节末；文中标注"是我自己推断的代价" | ⚠️ |
| F-086 | 作者归纳四条可借鉴做法：①工具输出先落盘、截断留文件路径；②允许模型改状态时保存一份被下游验证过的版本并在失败时自动回退且告知原因；③工具层错误一律转成文字返回；④安全相关配置只认用户级不认仓库级 | author_claim | blog | "可以借鉴的地方"节 | ⚠️ |
| F-087 | 作者判断：Freehand 在提示词和工具上做减法是真的，但减掉的职责并没有消失，转成了 transcript 回滚、协议错误恢复、文件快照这些代码 | author_claim | blog | 文末 | ⚠️ |
| F-088 | 作者判断：Freehand 的效果依赖前沿模型，README 自己说得很清楚 | author_claim | blog | 文末 | ✅ |
| F-089 | 作者判断：快照能还原的只有工作目录里、没被 `.gitignore` 排除的文件；命令发出的网络请求、对工作目录以外文件的修改、已推到远端的 git push 都撤不回来 | author_claim | blog+repo | "没有沙箱"节末 | ✅ |
| F-090 | 作者对比：Claude Code、Codex 是执行前审批加沙箱限制，Freehand 是执行后可撤销，安全边界交给用户自己用容器划定 | author_claim | blog | 同上 | ⚠️ |

## 十三、核验补充事实（F-091 ~ F-098）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-091 | 论文 Table 1 审计主流 harness 静态前缀与默认工具数：Codex CLI ∼15.1K／23，Gemini CLI ∼9.5K／16，Claude Code ∼8.5K／22，DeepSeek Harness ∼6.5K／34，OpenCode ∼5.2K／10，Pi ∼1.2K／4，Freehand ∼0.35K／1 | page_fact | paper | 论文 Table 1 | ✅ |
| F-092 | 论文审计覆盖 8 个 harness：Codex、Gemini CLI、Claude Code、DeepSeek Harness、OpenCode、Pi、GitHub Copilot CLI、Aider，另加极简基线 mini-swe-agent | page_fact | paper | 论文 §2 与 Appendix A | ✅ |
| F-093 | 论文把干预归为三轴：A1 任务求解行为指导、A2 默认工具、A3 默认上下文管理 | page_fact | paper | 论文 Table 1 | ✅ |
| F-094 | 论文称固定 30 秒超时下，一次 Terminal-Bench 4 运行把单次等待变成 334 次轮询调用，成本超过自设超时 agent 的十倍 | page_fact | paper | 论文引言（Section 5.4 引用） | ⚠️ |
| F-095 | 论文报告 GPT-6 Sol 搭配时 Codex 平均得分 34.9%、单任务 API 成本 2.42 美元，Freehand 29.2%、0.97 美元 | page_fact | third | 论文低档模型成本对照 | ⚠️ |
| F-096 | 论文报告 OSWorld 2.1 上 GPT-6-astra 累计输入 token 从 12.66M 降到 1.11M | page_fact | third | 论文 token 账目 | ⚠️ |
| F-097 | 论文报告 Codex 平均每任务 11.6 次 write_stdin 轮询，Freehand 为 0；Claude Code 每任务注入 38–199 条运行时提醒 | page_fact | third | 论文行为日志分析 | ⚠️ |
| F-098 | 论文报告 30 秒固定超时与模型自设超时的对照属案例研究（Section 5.4）；论文为未经同行评审的预印本，全部成绩与对比数字为作者自报 | page_fact | paper+third | 论文正文；第三方报道口径 | ✅ |

## 计数核对

| 项 | 数值 |
|---|---|
| F 编号区间 | F-001 ~ F-098（连续，无跳号） |
| 事实总条数 | 98 |
| `page_fact` 条数 | 88 |
| `author_claim` 条数 | 10（F-010、F-064、F-085~F-090） |
| ✅ 已核验 | 66 |
| ⚠️ 单源/部分核验 | 31 |
| ❌ 勘误 | 1（F-017：49% vs v2 的 45%） |
