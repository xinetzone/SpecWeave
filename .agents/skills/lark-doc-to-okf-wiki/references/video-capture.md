# 视频补采（视频型信源）

本文档在 S2 判定信源含**视频块**时读取。视频常是原文与截图都未覆盖的内容来源——**未查看就判定「它是附件、不重要」是循环论证**。

## 1. 先做成本估算，再决定范围

范围决策必须有成本估算，不能靠内容想象：

| 项 | 怎么估 |
|---|---|
| 字节数 | 从文档 XML 的 `<source>` 读 `size` |
| 下载耗时 | 字节数 ÷ 实测带宽 |
| 判读工作量 | 时长 ÷ 抽帧间隔 × 每帧判读成本 |

> **为什么必须先估成本？** 「我判断它不重要」和「我看过它不重要」是两回事。对从未查看过的内容下内容判断，是把范围决策伪装成内容判断。

## 2. 采集

```bash
lark-cli docs +media-download --as user --token <source 块的 token 属性>
```

**身份陷阱**：`docs +fetch` 走 bot 身份正常，但媒体下载在 `--as bot` 下恒报权限错误（缺 `docs:document.media:download` 等 scope），在 `--as user` 下报需要用户授权。**「正文可读、媒体不可读」是身份分裂，不是文档权限。**

解法是设备流授权三步：

```bash
# 1. 取 device_code 与 verification_url（有效期以秒计，通常 600s）
lark-cli auth login --no-wait --json --domain docs,drive

# 2. 出二维码 PNG 给用户扫
lark-cli auth qrcode <verification_url> --output <相对路径> --size 320

# 3. 用户确认后由 agent 自己收口
lark-cli auth login --device-code <device_code>
```

## 3. 校验：字节数与规格

```bash
ffprobe -v error -show_streams -show_format <file>
```

两条判据：

- **字节数与 XML 声明逐字节一致**——不一致说明下载被截断，后续判读全部作废。
- **分辨率以 ffprobe 实测为准**——XML 的 `origin-width` / `origin-height` 可能与实际不符（遇到过声明 1080p、实测 4K 的情形）。两者都记进台账，注明以实测为准。

## 4. 抽帧与 contact sheet

均匀采样，避开片头片尾（常用 2%–98% 区间）：

```bash
# 均匀抽 N 帧
ffmpeg -i <video> -vf "select='not(mod(n\,<step>))'" -vsync vfr frame_%03d.png

# 拼 contact sheet（列数按可读性定，常见 4 列）
ffmpeg -pattern_type glob -i 'frame_*.png' -vf "scale=960:-1,tile=4x<rows>" sheet_%02d.png
```

**打时间戳标签**，让读图时能精确定位：

```bash
ffmpeg -i <video> -vf "drawtext=fontfile=font.ttf:text='NN fKK mm:ss':x=8:y=8:fontsize=28:fontcolor=yellow" ...
```

### 三个 ffmpeg 坑

| 坑 | 现象 | 处置 |
|---|---|---|
| `drawtext` 的 `text=` 里**冒号是选项分隔符** | 时间戳 `00:14` 报 `No option name near` | 时间戳格式改用无冒号形式（如 `00m14s`） |
| 缺 fontconfig 时须显式 `fontfile=`，而**路径里的冒号同样会炸** | `Fontconfig error` 或选项解析错误 | 把字体复制到工作目录，用**相对路径** |
| 新版 ffmpeg **已移除 `-filter_complex_script`** | `Unrecognized option` | 仍用 `-filter_complex` 直接传 argv |

## 5. 字幕：烧录在画面底部时裁出堆叠

多数教程视频的字幕是**烧录在画面里**的，不在容器里。此时缩略拼图读不出字幕，正确做法是裁出底部条带后**纵向堆叠**：

```bash
# 裁底部条带（高度按字幕带实际占位定）
ffmpeg -i <video> -vf "crop=<w>:<h>:0:ih-<h>" -vsync vfr sub_%03d.png

# 纵向堆叠，每张 16 条左右
ffmpeg -pattern_type glob -i 'sub_*.png' -vf "tile=1x16" subs_%02d.png
```

> **为什么纵向堆叠而不是网格？** 字幕是连续文本，网格拼图会把相邻句子的阅读顺序打乱；纵向堆叠保持时间顺序，读图时可直接逐条抄录。

**判读纪律**：字幕含口语与语气词，**照实抄录不润色**。它是讲解者口述的实时字幕，润色会丢掉「其实」「是吧」这类语气信号。

## 6. 视频独有内容台账

视频判读后建独立台账，编号与正文台账**分账**（如 `V-001` 与 `F-001` 两套空间）。

台账至少含：

- 采集口径表（字节数、时长、分辨率、抽帧数、字幕条数）
- 字幕逐条判读（时间 + 原文 + 画面）
- **视频独有内容表**：正文与截图均未覆盖的点，每条注明「为什么重要」
- 边界声明（未做 ASR、帧间可能漏内容等）

**分账纪律**：两套编号空间若存在同名编号，引用时必须加前缀区分，禁止裸写跨空间编号——本包曾因两个台账都有 `F-020` 而产生幽灵引用。

## 7. 自检清单

- [ ] 范围决策前已做成本估算，未凭内容想象跳过
- [ ] 字节数与 XML 声明逐字节一致
- [ ] 分辨率以 ffprobe 实测为准，与 XML 声明的差异已记入台账
- [ ] 抽帧避开片头片尾，contact sheet 带时间戳标签
- [ ] 字幕已裁出并纵向堆叠，逐条照实抄录未润色
- [ ] 视频独有内容已成表，每条注明「为什么重要」
- [ ] 视频台账编号与正文台账分账，跨空间引用带前缀
- [ ] 边界已声明（未做 ASR、帧间可能漏内容）
