---
id: "ai-compute-and-inference-log"
type: Log
title: "AI 算力栈与推理工程教程 更新日志（log）"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/log.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
---

# AI 算力栈与推理工程教程 更新日志（log）

## 2026-12-11

首版创建（采集会话 `sc-20261211-ai-compute-wiki`）。

- **信源**：微信公众号「屁屁好看走得快」专辑「科技&心智」27 篇（`wechat-album` / `wx-*`），24 篇可读；独立核验源 7 个（`openai-docs`、`openai-pricing`、`llmapi-prices`、`google-cloud-tpu`、`google-cloud-next-26`、`nvidia-cosmos`）。
- **结构**：bundle 根 `index.md` + `concepts/`（16 篇）+ `references/`（4 篇）+ `examples/`（2 篇）+ `log.md`。
- **事实清单**：F-001~F-139（139 条）——`page_fact` 72 + `author_claim` 67；公众号 119 + 独立源 20。
- **P0 核验**：24 项 ✅12 / ⚠️6 / ❌2 / ◻️4。
- **内容敏感度**：公开（Public）——专辑入口为无 token/邀请码的公开页，账号为公开个人号，按启动协议步骤 2.3 判定；产出落 `docs/`。

### 采集过程（R 阶段）

| 步骤 | 结果 |
|---|---|
| 专辑列表 | 公开 JSON 接口 `action=getalbum&f=json` 两页取全 27 条，`continue_flag` 归 0 |
| 静态抓取 | `curl` 全部返回「未知错误」反爬页（2252 字节），改用真实浏览器 |
| 浏览器通道 | Playwright + 本机 Chromium（`chromium-1223`），逐篇渲染后取 `#js_content` 正文 |
| 成功 | 24 篇，合计约 2 万字符，每篇 434~1323 字符，单篇配图 0~2 张 |
| 失败 | 3 篇：第 02 篇「该内容已被发布者删除」；第 15、24 篇「根据作者隐私设置，无法查看该内容」。均 3 次重试 + 裸链（去 `sn`/`chksm`）无效，登记 `not-collected` |

### 方法论编排（seven-concepts-cmd 场景 4）

按决策树识别为**场景 4 知识沉淀**（「全面学习……生成教程」= 沉淀模式），链路 R → I → E → V → C：

| 阶段 | 产出 |
|---|---|
| **R** 复盘 | `source-manifest.md`（24 条来源 + 3 条失败清单）+ `facts.md`（139 条）+ `verification.md`（24 项 P0） |
| **I** 洞察 | `knowledge-map.md`：三层结构 + M-1~M-5 机制假设 + I-1~I-5 四元组洞察 + T-1~T-10 实践 |
| **E** 萃取 | `concepts/` 16 篇 + `examples/` 2 篇 + bundle index |
| **V** 对抗审查 | 4 视角，6 条意见全部采纳（见下表） |
| **C** 交付 | 本次为零入库（用户未要求提交），C 阶段改为**落盘交付**并说明理由：产出为公开知识教程，落 `docs/knowledge/ai/ai-engineering/ai-compute-and-inference/`，待用户确认后再走原子提交 |

### 对抗审查（V 阶段 · 四视角）

| 视角 | 发现 | 处置 |
|------|------|------|
| 🔴 魔鬼代言人 | ① 文章把第八代 TPU 写成在售，与官方「即将推出」冲突；② 「比 CPU 快数千倍」「秒/毫秒/微秒」无基准却写成对照；③ 「Astra 8/40」若不带版本号会与 `GPT-6 Astra`（10/50）混淆 | ① 判 ❌ 并单列 V-13，6 篇涉及页面全部加状态提示；② 标 `single-source/flagged`（F-046），正文改为「数量级直觉」；③ 补 SKU 区分段并登记 F-024/F-025 |
| 🟢 新人 | ① `SIMT`、`Patch`、`HITL`、`KV Cache` 首现未解释；② 「为什么批处理会让单用户更慢」缺机制；③ 记忆三分类看起来像三个等级 | ① 分别在 04/14/13/09 首现处补一句定义；② 08 篇补「摊薄带宽 vs 等最慢请求」两句；③ 12 篇改为「三类内容、三种检索方式」并给反面用法 |
| 🟠 老板 | ① 只有单价没有「每成功任务成本」；② 缺「该不该自建」的可执行判据；③ 24 项核验结论没有一页能直接给决策者看 | ① 10 篇补「成本按每成功任务计」（T-5）与决策流程图；② 10 篇补自建三问；③ bundle index 置顶「三处必读限定」，verification 增「核验结论」汇总表 |
| 🔵 未来 | ① 第八代已从两款扩到四款，文章口径会持续失效；② 价格与型号以周计变化；③ 3 篇缺口若被作者恢复，本包会低估专辑覆盖 | ① 06 篇单列「第八代已经不止两款」并补 8tx/8i Max；② `stale_after` 设 2027-03-11，01 篇与 index 均写「价格是快照」；③ `source-manifest.md` 失败清单写明「若作者恢复则补登记」，F 编号只追加不重编 |

**V 门通过记录**：4 视角覆盖、意见 6 条、采纳 6 条（全部落到正文、核验表或边界声明）。

### 机械审计记录

| 审计项 | 方法 | 结果 |
|---|---|---|
| F 编号连续性 | 脚本解析 `facts.md` 表格首列，比对 1..N | F-001~F-139 连续，**缺号 0、重号 0** |
| 引用有效性 | 扫描全 bundle 的 `F-xxx`，比对已登记集合 | **悬空引用 0** |
| 断链 | 解析全部相对链接 + toctree 条目，校验目标存在 | 初检 **8 处**（`09-kv-cache-and-vram.md` 应为 `09-kv-cache.md`）+ 1 处 toctree 指向尚未创建的 `log`；修复后复检 **0** |
| 字符数门 | concepts 逐篇去 frontmatter 测字符数，对照 500–5000 | 16 篇 + index 全部在门内（1937~3254） |
| 计数口径一致 | facts 头段区间 ↔ 计数对账表 ↔ knowledge-map 事实层 ↔ bundle index ↔ log | 五处统一为 139 / 72+67 / 119+20 / 73+62+4 |
| 源覆盖 | 统计 `facts.md` 中 `wx-` 来源去重数 | **24 个**，与可读篇数一致，无「登记未用」或「读了未登记」 |
| TOML 镜像 | 逐 md 生成同名 toml 并回验 `x-toml-ref` 目标存在 | 27 md ↔ **27 toml**，悬空 0 |
| title 与 H1 | 逐篇比对 frontmatter `title` 与首个 `#` 标题是否逐字一致（`--strict` 会拦） | 初检 **8 处不一致**（均为 index / references 的 H1 用了简称）；对齐后复检 **0** |
| 行尾 | 字节级统计 `\r\n` 出现次数 | **0**，全 LF |
| 项目门禁 | `check-links.py` / `check-toctrees.py` / `check-utf8.py` / `check-line-form.py` | 全部通过：346 个本地引用 0 断链、toctree 全可达、27 文件 UTF-8 有效、行形态 0 命中 |

### 门禁基线比对（存量 vs 本包）

| 门禁 | 本包 | 存量基线（同目录 `orca-bots` / `anthropic-agent-13-steps`） | 差额 | 结论 |
|---|---|---|---|---|
| `check-frontmatter.py` | 4 处：`index.md` × 4（bundle / concepts / references / examples）「子目录 index.md 不应有 frontmatter」 | 同样是 4 处、同样四个文件、同一条规则 | **0** | 非本包引入，属 OKF 包范式（index 需 `okf_version`/`type: bundle`）与该门禁规则的结构性冲突，待仓库层统一；本包保持与参考范本一致 |
| `check-links.py` | 通过 | 通过 | 0 | — |
| `check-toctrees.py` | 通过 | 通过 | 0 | — |

> **两个工具陷阱已实测记录**（供后续复跑者）：
> 1. `check-line-form.py` 默认只扫 git 已跟踪变更，对**未跟踪的新文件**报「0 个文件 / 0 条命中」并显示 PASS——这是假通过。必须加 `--no-git` 才会扫全量（加后本包为 27 文件 / 0 命中）。
> 2. 在 Git Bash 的 heredoc 里传 Python 正则，`\s`、`\x2d` 等反斜杠转义会被 MSYS 改写成 `/s`，正则静默失配（退出码仍 0）。审计脚本改用文件落盘后再执行，`x-toml-ref` 的 27 处「缺失」误报随之消失。

### 质量门通过记录

- **G1（事实无因果词）**：`facts.md` 139 条为客观陈述与「文章称……」，因果判断全部下沉 `knowledge-map.md` 的 M 层 ✅
- **G2（四元组洞察）**：I-1~I-5 各含陈述 / 证据（F 编号）/ 反常识 / 行动 ✅
- **G3（模式可迁移）**：T-1~T-10 与具体产品解耦，含触发条件、验收标准、反模式；另附 1 个跨领域迁移示例（知识库问答）✅
- **V 门**：4 视角、6 条意见、6 条采纳 ✅
- **可复现性二问**：两问皆 yes → 建 `examples/`；但本包未实测任何推理服务，examples 只给步骤与判据，不伪造数据 ✅

### 已知边界

- 未运行推理服务、未接触 GPU/TPU 硬件，性能与显存数字均为信源值。
- 作者为公开个人号，多篇标注 `Source: ByteByteGO`，属信息图改写型科普；因果表述按 `author_claim` 登记，不升级为研究事实。
- 3 篇缺口（第 02、15、24 篇）不做内容推测；涉及主题不在本包覆盖范围。
- 4 条单源事实（F-034、F-046、F-126、F-127）引用时必须带限定语。
- 价格、产品代次、Plus 额度类信息强时效，2027-03-11 前须复核。

### 幂等重跑约定

再次采集时：先读本 `log.md`、`source-manifest.md` 与 F 登记，按 canonical URL 匹配；新事实**只追加**、不重编既有编号；索引行不重复添加；本次重跑另起日期小节。
