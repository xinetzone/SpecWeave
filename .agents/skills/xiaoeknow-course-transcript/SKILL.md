---
name: xiaoeknow-course-transcript
version: 1.0.0
description: "小鹅通付费课程的转写工作流（登录态接管→课节枚举→音轨地址提取→ASR 转写→精读稿）。当用户提到「小鹅通」「xiaoeknow」「课程音频」「课程转写」「付费课程逐字稿」「视频转文字」「课程回放学习」「学习这门课」「把课转成文字」「course transcript」时，必须使用此技能，即使没有明说「用 skill」。提供 CDP 直连本机 Chromium 的零依赖脚本、DRM 视频的独立音轨提取与转写失真防护；仅限本人已购课程的个人学习用途，不解密、不分发。"
argument-hint: "<课程页 URL> [--day N] [--transcribe] [--head]"
disable-model-invocation: false
user-invocable: true
paths:
  - ".agents/skills/xiaoeknow-course-transcript/scripts/**"
title: "小鹅通课程转写：CDP 直连与独立音轨提取工作流"
x-toml-ref: "../../../.meta/toml/.agents/skills/xiaoeknow-course-transcript/SKILL.toml"
writes-state: false
---

# 小鹅通课程转写（Xiaoeknow Course Transcript）

## 0. 合规前提（不满足即停止）

本技能只做一件事：**让已购买课程的学习者，用平台播放器本来就会下发给自己的音轨，做个人学习用途的转写。** 开始前逐条确认：

- [ ] 当前浏览器登录的是**本人账号**，且该账号对本课程有学习权限（登录态由本人扫码/验证获得，技能不代登录、不代过人机验证）
- [ ] 产物只用于**个人学习笔记**，不二次分发、不上传公开仓库、不做课程转售
- [ ] **不解密 DRM**：视频流加密就不碰视频流；只使用接口下发给本账号的明文音轨
- [ ] 不把签名 URL、cookie、resource_id 写进任何会入库的文件（它们是账号凭据的等价物）
- [ ] 平台若在本地区/本账号不提供独立音轨，**如实登记为「音轨不可得」并停止**，不升级到录屏、抽帧破解等规避手段

> **为什么把合规放在第 0 节？** 这条链路之所以成立，是因为平台为后台播放/音频模式在详情接口里单独暴露了 mp3，它下发给的是有权限的账号——这与「绕过付费墙」有本质区别。一旦使用者的账号没有购买权限，或产物被公开分发，性质就变了；所以合规前提不是附录，而是工作流的第一道门。

## 1. Skill ID

`xiaoeknow-course-transcript`

## 2. 功能描述

提供**三方案支持**，由技能根据环境自动选择，也可由用户指定：

| 方案 | 推荐场景 | 优势 |
|------|---------|------|
| **A. CDP 直连本机 Chromium** | ⭐ 本机装有 Edge/Chrome，用户在场可扫码 | 零依赖（Node 22 内置模块）、20 秒内可读页面、可抓接口响应 |
| **B. `agent-browser` CLI** | ⭐ 网络可达 `storage.googleapis.com`，或目标是无登录墙的公开页 | 封装好、上手快；但自带内核下载在大陆网络常超时 |
| **C. 用户提供回放文件** | ⭐ 用户已自行下载 mp4/mp3 或导出逐字稿 | 不碰浏览器，直接进 S5 转写 |

核心功能：① 以独立配置目录启动带调试端口的浏览器；② 枚举课程页可见课节；③ 抓取播放页详情接口里的独立音轨地址；④ 下载音轨并转写；⑤ 产出带时间码的精读稿与覆盖声明。

> **为什么默认是方案 A 而不是现成的 CLI 工具？** 萃取自 2026-12-03 的实测：`agent-browser --auto-connect` 对系统浏览器实例连续 4 轮挂起且不可诊断，其自带 Chrome 内核下载三次因 `storage.googleapis.com` 超时失败；改为 190 行零依赖 CDP 客户端后首轮即读到正文。封装层省掉的是「写 60 行协议代码」，付出的是「出错时看不见 stderr、也换不了实现」的代价。

## 3. 何时使用本技能

当用户提到以下任何内容时触发：
- "小鹅通"、"xiaoeknow"、"小鹅通课程"、"小鹅通回放"
- "课程音频"、"课程转写"、"把课转成文字"、"付费课程逐字稿"
- "视频转文字"、"回放学习"、"这门课讲了什么"、"学习这门课"、"全面学习 <课程链接>"
- 任何以 `*.h5.xiaoeknow.com/p/course/` 或 `*.h5.xiaoeknow.com/v1/goods/` 开头的链接

> **关于触发**：只要任务对象是小鹅通课程页就必须用本技能，不要手动拼 curl——课程页是 JS 渲染空壳，匿名直取只得到标题；本技能封装了登录态接管、接口抓包与合规边界。

## 4. 方案选择决策树

```
需要取得小鹅通课程内容？
├─ 用户手里已有回放 mp4/mp3 或逐字稿？ → 方案 C（直接进 S5）
├─ 本机有 Edge/Chrome 且用户在场？ → 方案 A（§6）
│   └─ 同一命令挂起 2 次 → 强制降级：直接读协议层（§10 Gotcha 2）
└─ 网络可达 storage.googleapis.com 且页面无需登录？ → 方案 B（§7）
```

**写操作原则**：下载与转写均先做**预检**（HEAD 探测 + `extract_audio_urls.py` 不带 `--head` 的 dry-run 列表），确认文件名、时长、地址都对再落盘；落盘前检查同名文件已存在且字节数一致即跳过（幂等）。

> **为什么 dry-run 是最重要的安全防线？** 音轨地址是带签名的临时 URL，一次误下载可能拉回错误的课节或过期页面；先用不落盘的方式列出「将要下载什么」，是成本最低的防误操作手段。

## 5. 输入参数

| 参数 | 类型 | 必填 | 默认 | 说明 |
|------|------|------|------|------|
| course_url | string | 是 | - | 课程页 URL（`/p/course/ecourse/<id>` 或 `/v1/goods/goods_detail/<id>`） |
| --day | int | 否 | 全部 | 只处理第 N 节；省略时枚举全部可见课节 |
| --head | boolean | 否 | false | 对音轨地址发 HEAD，打印状态码/类型/字节数（建议开） |
| --transcribe | boolean | 否 | true | 下载后调用平台 `AudioTranscribe` |
| out_dir | string | 否 | `<私有区>/course-audio/` | 音轨落点；**必须在 gitignore 目录内** |
| CDP_PORT | env | 否 | 9222 | 调试端口，脚本自动读取 |

## 6. 依赖与前置准备（方案 A）

- **运行时**：Node ≥ 22（内置 `WebSocket`）；Python ≥ 3.10（仅 `extract_audio_urls.py`）；本机 Edge 或 Chrome
- **浏览器启动**：必须用**非默认**配置目录——Edge 159 起默认目录禁止开调试端口（stderr 原文 `DevTools remote debugging requires a non-default data directory`）
- **常驻方式**：必须挂在受管后台任务里启动；`Start-Process` 启动的实例会随 PowerShell 调用结束被回收

```bash
# 0) 预检：端口是否已被占用（幂等：已有实例则跳过启动）
curl -s --max-time 3 --noproxy '*' http://127.0.0.1:9222/json/version || echo NO_CDP

# 1) 常驻启动（后台任务，不要前台等待）
"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" \
  --remote-debugging-port=9222 \
  --user-data-dir="<私有区>/edge-cdp" \
  --no-first-run --no-default-browser-check --window-size=1280,920

# 2) 枚举 / 导航 / 读身份态
node scripts/cdp.mjs list
node scripts/cdp.mjs goto "<微信登录页 URL>" 0
node scripts/cdp.mjs eval "location.href" 0
```

> **为什么独立配置目录而不是接管用户已登录的系统浏览器？** 两个硬约束：新版 Edge 拒绝对默认目录开调试端口；而「系统浏览器」对用户可见、对自动化不可读。独立目录的代价是用户需要扫码登录一次，收益是边界清晰——这个目录只装本课程的登录态，用完可整目录删除。

**操作限制**：登录由用户完成（扫码或验证码），技能只负责把登录页与二维码渲染到用户眼前；二维码约 5 分钟失效。

## 7. 方案 A：六步工作流（S0–S6）

### S0　信源边界探测（匿名层 → 登录层）

```
步骤1: 匿名取商品页：保存 cookie 的首请求 + 携带 anony_token 重放（否则 -L 会 302 自循环）
步骤2: 解 <input id="initData"> 的转义 JSON：permission / is_free / price_low / course_url
步骤3: 登录后重取课程页，记录「可见课节数 vs 计划课节数 vs 采样日」
```

> **为什么要分匿名层与登录层？** 两层看到的东西不一样：匿名层只给标题、价格与目录条数；登录层才给每节的 `resource_id`。把两层的差异写成事实，才能判断「缺」是权限缺口还是时间缺口——分日更新的课程，未开播的节次在两层都看不到。

### S1　身份态验证（读任何内容之前）

```bash
node scripts/cdp.mjs eval "document.body.innerText.slice(0,300)" 0
```

判据：页面文本含个人中心的昵称/已购计数才算登录成功。**端口通、标题对都不算。**

> **为什么必须有这一步？** 实测中 `Start-Process` 的路径含空格被拆分，浏览器以另一个空目录启动：`/json/version` 成功、页面标题正确，但页面仍是访客态，据此向用户报告了一条后来被推翻的结论。传输层成功信号与业务层目标状态之间隔着 profile 目录、cookie 域、会话时效三层。

### S2　课节枚举

```bash
node scripts/cdp.mjs eval "(()=>{const t=document.body.innerText;return JSON.stringify((t.match(/Day\s*\d+/g)||[]))})()" 0
```

记录每节标题、时长、类型。访客态按钮标记「无效」；登录后可点。

### S3　进入播放页并抓详情接口

```bash
# 点击第 N 节（取文本匹配的最内层元素）
node scripts/cdp.mjs eval "(()=>{const a=Array.from(document.querySelectorAll('*')).filter(e=>e.children.length<=2&&/Day\s*1/.test(e.textContent));if(!a.length)return 'NF';const t=a[a.length-1];t.click();return 'OK '+t.textContent.trim().slice(0,40)})()" 0
sleep 4
# 刷新并抓取详情接口响应（约 20 秒）
node scripts/cdp.mjs api 20000 0 "<私有区>/api-day1.json"
```

抓取目标（**仅作线索，以实际抓包为准**）：`*.detail_info.get*`、`*.get_play_info*`、`*.ai.captions.get*`。

> **为什么用抓包而不是页内 `fetch` 直接调接口？** 页内直接 POST 详情接口在实测中一次超时；而播放器自己发起的请求已被平台签名，`Network.getResponseBody` 取响应体零成本且不改变页面行为。

### S4　提取音轨地址（先 dry-run 再 HEAD）

```bash
python scripts/extract_audio_urls.py "<私有区>/api-day1.json"            # dry-run：只列不请求
python scripts/extract_audio_urls.py "<私有区>/api-day1.json" --head    # 预检：状态码/类型/字节
```

判据：`is_drm=1` 不影响 `video_audio_url`；HEAD 返回 `200`、`audio/mpeg`、字节数与 `video_length` 量级相称才算可下载。字幕接口若返回「暂未开启」，ASR 是唯一文本路径。

> **为什么 DRM 视频还能拿到内容？** 实测三个课节的详情接口同时含 `is_drm: 1` 与独立 `video_audio_url`：加密只覆盖视频流，平台为音频模式单独下发 mp3。这不是解密，而是穷举同一响应里的轻字段——遇到保护内容，先把响应里的 URL 字段逐个 HEAD 探测，再决定要不要上抽帧/录屏这类重一个数量级的方案。

### S5　下载与转写

```bash
curl -sS -L --max-time 900 --noproxy '*' -A "Mozilla/5.0" \
  -H "Referer: https://<店铺appid>.h5.xiaoeknow.com/" -o "<out_dir>/day1.mp3" "<audio_url>" \
  -w 'DONE http=%{http_code} size=%{size_download}\n'
```

落盘前检查同名文件是否已存在且字节数一致（幂等跳过）。转写调用平台 `AudioTranscribe`（上限 1GB / 5 小时）；单段 80 分钟实测约 10–15 分钟，**首次 900 秒超时属常见现象，重试一次即可**。

### S6　精读稿与覆盖声明

精读稿必须包含：① 每条引用带时间码；② **按模态分记的覆盖声明**（语音取得 X 分钟 / 画面 0 / 文本字幕无）；③ 转写失真词表（见 §10 Gotcha 5）；④ 采样日与已发布节数。落点在私有区（gitignore 目录），**不入库**。

> **为什么按模态分记而不是一句「已获取」？** 语音 100% 的同时画面是 0%：投屏的图、板书、示范动作都没有进音频。一句「已学习」会掩盖这个缺口，分模态记才能让后续阶段逐项补齐或永久登记。

## 8. 方案 B：`agent-browser` CLI（条件可用）

```bash
agent-browser --executable-path "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" \
  --profile "<私有区>/ab-profile" --headed open "<course_url>"
agent-browser get text body
agent-browser screenshot
```

> **为什么不推荐它做主路径？** 三个实测问题：`agent-browser install` 的内核下载在国内网络三次超时；`--auto-connect` 对系统实例连续 4 轮挂起不可诊断；`close --all` 会连带关闭用户正在用的系统浏览器。只在无登录墙的公开页探测时使用它。

## 9. 方案 C：用户提供回放文件

用户给出本地 mp4/mp3 路径时，跳过 S0–S4，直接 `AudioTranscribe`（mp4 同样被接受）。若用户给出逐字稿，则跳到 S6，只做精读与失真核对。

## 10. Gotchas（陷阱与反直觉行为）

### 10.1 环境陷阱

1. **默认目录禁调试**：Edge 159 对默认 `User Data` 目录开 9222 直接退出码 1；且 `Start-Process` 路径含空格会被拆成两段，看似成功实则启动了另一个空目录。**永远显式传 `--user-data-dir=<私有区独立目录>`，并读 stderr。**
2. **工具挂起即降级**：`agent-browser --auto-connect` 在系统实例上挂起时，换参数重试没有意义；同一命令挂起 **2 次**就强制改为 CDP 直连。
3. **`close --all` 是全局作用域**：会关闭用户正在使用的系统浏览器；多实例环境禁止裸跑。
4. **Node `fetch` 走系统代理**：回环 `127.0.0.1` 请求会被代理吞掉，必须用 `node:http` 直连；curl 侧同理加 `--noproxy '*'`。

### 10.2 判据陷阱

5. **转写同音失真是系统性的**：无热词表时常用词会被替成同音词（实测「复购」→「副歌」、「随喜」→「水洗」），失真词恰好都是核心概念。**直接引语引用前必须回听，并在精读稿标注「已回听/未回听」。**
6. **`.ts` 不是视频流**：扫媒体文件时把 `.ts` 计入扩展名白名单，会把 TypeScript 源码全数进来（实测一次误报 237034 个「媒体文件」）。视频流判据用 `.m3u8` + 体积 > 5MB，不用扩展名。
7. **课程节数是时间函数**：分日更新的课程，「目录只有 3 节」在开课第 3 天是正常态，不是权限缺口。覆盖率只对已发布部分计，并写明采样日。
8. **视频时长 ≠ 笔记末时间码**：两者相差约 2 分钟属正常（片头/缓冲），对齐时间轴时以视频 `duration` 为准。

### 10.3 操作陷阱

9. **`cmd //c start` 会截断含 `&` 的 URL**：打开带查询串的链接用 `Start-Process $url`（PowerShell）或 CDP `Page.navigate`。
10. **登录页默认是手机号+拼图验证**：切到微信扫码卡片（`LoginCard=login_wechat`）后拼图消失；二维码 168×168 原图偏小，提示用户直接扫屏幕。

## 11. 常见错误处理

| 错误码 | 场景 | 处理方式 |
|--------|------|---------|
| XCT_001 | `/json/version` 无响应 | 浏览器未以调试端口启动或已被回收；检查是否挂在后台任务、`--user-data-dir` 是否非默认目录 |
| XCT_002 | `DevTools remote debugging requires a non-default data directory` | 改用独立配置目录 |
| XCT_003 | 页面标题正确但按钮标「无效」 | 未登录或无权限；回到 S1 验证身份态，再由用户确认购买状态 |
| XCT_004 | `api` 抓包 0 响应 | 未触发播放；先 `eval` 点击课节再抓，等待从 20 秒加到 40 秒 |
| XCT_005 | `video_audio_url` 为空 | 登记为「音轨不可得」并停止；不做录屏/解密 |
| XCT_006 | `AudioTranscribe` 超时 | 重试一次；仍超时则用 `ffmpeg` 切 30 分钟分段（若本机有 ffmpeg） |
| XCT_007 | HEAD 返回 403 | 签名过期；回到 S3 重新抓取，不要复用旧 URL |
| XCT_008 | Node `fetch` 报连接错误 | 改用 `node:http`，或 `curl --noproxy '*'` |

## 12. 安全检查清单（逐项确认）

- [ ] 合规前提（§0）五项全部满足
- [ ] 已读平台当前接口行为（接口名/字段名只是线索，以抓包为准）
- [ ] 登录态由**用户本人**建立，技能未代登录、未代人机验证、未触碰支付
- [ ] **下载前已 dry-run 列表 + HEAD 预检**（文件名/时长/字节数三项核对）
- [ ] **幂等性检查已执行**（同名同字节文件跳过）
- [ ] 落盘目录在 gitignore 范围内；签名 URL、cookie、resource_id 未写入任何入库文件
- [ ] 精读稿引用带时间码，直接引语标注回听状态
- [ ] 覆盖声明按模态分记，并写明采样日与已发布节数
- [ ] 任务完成后处置登录态：**二选一**——保留用于后续节次增量，或删除独立配置目录（含 cookie）；默认在课程结束后删除
- [ ] 调试端口实例在任务结束后关闭（`taskkill //F //IM msedge.exe` 会误伤系统浏览器，改为按 PID 结束）

> **为什么登录态处置要写进清单？** 独立配置目录里存着用户的登录 cookie，它和账号密码几乎等价。任务结束时如果默认「留着」，它会在 gitignore 目录里无人看管地躺到硬盘被翻出来为止。

## 13. I/O Parameters

**输入**：课程页 URL（必填）；可选 `--day`、`--head`、`--transcribe`。

**输出**：`<out_dir>/dayN.mp3`（音轨原档）；`<out_dir>/dayN-digest.md`（精读稿：时间码引用 + 模态覆盖声明 + 失真词表）；`README.md`（链路说明与边界）。

## 14. 依赖与邻近技能

- 运行时：Node ≥ 22、Python ≥ 3.10、本机 Edge/Chrome；转写依赖宿主的 `AudioTranscribe` 工具
- 邻近：`asr`／`local-asr`（本地转写替代）；`content-sensitivity-precheck` 规则（产出判私域）；`seven-concepts-cmd`（精读稿入库时走场景 4）

## 15. 关键参考

| 目标 | 命令/字段 | 注意事项 |
|------|----------|---------|
| 页面目标列表 | `node scripts/cdp.mjs list` | 索引 0 通常是当前活动页 |
| 身份态 | `eval "document.body.innerText.slice(0,300)"` | 含昵称/已购计数才算登录 |
| 详情接口响应 | `node scripts/cdp.mjs api 20000 0 out.json` | 目标 `*detail_info.get*` |
| 音轨字段 | `video_info.video_audio_url` | 与 `is_drm` 并存属正常 |
| 字幕接口 | `*ai.captions.get*` | 返回「暂未开启」则走 ASR |

## 16. 适用边界与前提条件

- 仅适用于**本人已购、平台以明文下发独立音轨**的课程；音轨不可得即停止
- 画面信息（PPT、板书、示范）不在本技能范围内，按模态登记为缺口
- 接口名与字段名为 2026-12-03 采样，平台改版后以抓包为准
- 早期预警信号：连续 2 次同一命令挂起、HEAD 返回 403、目录节数与计划节数不符却已过开播日——出现任一即停下核对而非重试

## 17. 失败案例

- **把「匿名边界」当「任务边界」**：三轮交付只登记「无权限」并索要凭据，用户三次反问后才启动浏览器探测；正确做法是首轮就把二维码送到用户眼前
- **四轮挂在同一工具上**：`--auto-connect` 换参数重试四轮，用户评价「为何这么笨」；正确做法是挂起 2 次即降级协议层
- **用传输层成功验证业务层状态**：端口通、标题对即报告「已可读」，实为空目录的访客态；正确做法是先读身份态

## 18. Changelog

- **v1.0.0** (2026-12-03): 初始版本。萃取自 session `sc-20261203-xiaoeknow-course-extraction`：三课节 249 分钟音轨全量取得并转写；含 CDP 零依赖客户端、音轨地址提取脚本、合规前提、六步工作流、10 条 Gotchas、8 项错误处理、10 项安全清单。
