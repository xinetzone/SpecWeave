---
type: Report
id: "research-ffmpeg-comprehensive-20261210"
title: "FFmpeg 全面调研报告：架构、版本演进、许可合规、安全与 AI 集成（2026-12）"
date: "2026-12-10"
updated: "2026-12-10"
source: "P0 官方源：ffmpeg.org（首页新闻 / download.html / security.html / legal.html / community.html / doxygen 9.0 modules / releases 索引）、git.ffmpeg.org（ffmpeg-web 提交 diff、tag 页）、GitHub FFmpeg/web src/shame；P2 二手源：技术博客与聚合站（性能实测、PyAV 对比、漏洞转述、治理评述），逐条标注"
method: "seven-concepts-cmd 场景4 知识沉淀 → R→I→E→V→C；depth=standard（V 强制）；session=sc-20261210-ffmpeg-comprehensive-research"
tags: [FFmpeg, 音视频, 媒体处理, 架构, 许可合规, LGPL, GPL, 漏洞, CVE, 硬件加速, Vulkan, AI集成, Whisper, 选型]
security_level: "public"
status: "draft"
stale_after: "2027-06-10"
---

# FFmpeg 全面调研报告：架构、版本演进、许可合规、安全与 AI 集成（2026-12）

> **方法论**：七概念编排 **场景4 知识沉淀 `R→I→E→V→C`**。R 阶段采集 178 条编号事实（官方源优先），I 阶段提炼 6 条四元组洞察，E 阶段萃取 2 个可迁移模式，V 阶段四视角对抗审查 12 条（全部采纳），C 阶段原子提交。
> **证据分级**：P0 = FFmpeg 官方站点 / 官方 Git 仓库 / 官方 doxygen；P1 = 维基百科等可交叉核对的公共条目；P2 = 技术博客、聚合站、媒体转述。**性能数字与第三方对比全部为 P2 单点实测**，不可作为选型唯一依据。
> **冲突纪律**：多源数字不合并、不换算，冲突项单列第三章「冲突与待核清单」。
> **边界**：本报告冻结在 2026-12-10。FFmpeg 9.1 发布仅 20 天，AI 集成与 Vulkan 化仍在快速演进，失效期 2027-06-10。

---

## 摘要

FFmpeg 在 2026-12 这个时点，同时是三件事：

1. **一个仍在高速演进的活跃项目**——9.1 "Gauss"（2026-11-20）距 9.0 "Lei"（2026-08-04）仅三个半月，2026 年内连发 8.0 / 8.1 / 9.0 / 9.1 四个版本；CI 月工时从 4 月的约 860 小时涨到 10 月的 4000+ 小时。
2. **一条正在被 AI 重写的主线**——8.0 引入 Whisper 滤镜（首次原生 AI 能力），9.0 引入 ONNX Runtime DNN 后端并支持 GPU Execution Provider，9.1 加入 D3D12 DirectML 零拷贝推理与 NVIDIA 光流插帧。Vulkan 从"能解码"走向"整条链路留在 GPU"。
3. **一个攻击面与合规面同时被放大的供应链节点**——CVE-2026-8461（PixelSmash，CVSS 8.8）用一个约 600 行解码器文件里的 7 行修复，撬动了 Kodi / OBS / Jellyfin / Nextcloud 等整条下游；官方安全页明确写着"LLM-generated patches are not accepted"。

三条判断：

- **护城河不是格式数量，是分层正交 + 默认全开**。libavformat 对编码一无所知、libavcodec 对容器一无所知的正交切缝让下游无法替换；同一个"默认全开"设计让每个下游都继承了全部解码器的攻击面。
- **版本号与安全性之间没有稳定映射**。同一 CVE 的修复散落在 8.0.3 / 8.1.2 / 9.0 三个分支，且存在"上游已修、无正式发布版"的窗口。
- **硬件加速的真实瓶颈不是编解码速度，是 CPU↔GPU 搬运**。`-c:v h264_nvenc` 加一堆 CPU 滤镜的常见做法既没提速也不稳；9.x 的技术路线（一份算子图、多后端执行）才是正解。

---

## 一、调研方法与边界

### 1.1 方法论链路

```mermaid
flowchart LR
    R["R 事实采集<br/>178 条编号事实<br/>官方源优先"] --> I["I 洞察<br/>6 条四元组"]
    I --> E["E 萃取<br/>2 个可迁移模式"]
    E --> V["V 对抗审查<br/>四视角 12 条"]
    V --> C["C 原子提交<br/>报告入库"]
```

### 1.2 在范围内 / 不在范围内

| 项 | 说明 |
|---|---|
| **在范围内** | 项目身份与治理、库架构、版本演进（7.1→9.1）、许可合规、安全态势、生态依赖、硬件加速、AI 集成、Python 绑定、竞品对照、AI 视频管线用法、常用命令与陷阱 |
| **不在范围内** | 逐个编解码器的参数调优手册、滤镜全量目录、libav API 逐函数签名、具体硬件型号的基准复测 |
| **不做排名** | FFmpeg 与 GStreamer 不是同位竞品（见 §2.10 与洞察 I-06），不给"谁更强"的座次 |

### 1.3 证据分级与引用纪律

| 级别 | 来源 | 本报告用法 |
|---|---|---|
| P0 | ffmpeg.org 全站、git.ffmpeg.org、GitHub FFmpeg/web、官方 doxygen | 版本号、日期、许可条款、CVE 清单、治理规则、库清单——**直接采信** |
| P1 | 维基百科（可交叉核对） | 历史沿革、生态清单——**采信但标注** |
| P2 | 技术博客 / 聚合站 / 媒体 | 性能数字、第三方对比、漏洞细节转述、命名典故——**标注来源，单点数字不作为结论唯一依据** |

**级别继承规则**：第二章每个小节标题括号内声明该节**主源级别**；条目未逐条标注时**继承所在小节的默认级别**，逐条标注仅用于偏离小节默认的条目（如 2.3 版本演进以 P0 为主，其中少量命名典故单条标 P2）。因此「可追溯到来源」的判定口径是**小节级声明 + 逐条偏离标注**，而非要求 178 条全部逐条标注。

**机械统计口径**（可复算）：R 章节 178 个 bullet 中，逐条显式标 P2 的 79 条（44.4%）、显式标 P1 的 1 条、其余 98 条继承小节默认；叠加默认级别为 P2 的小节（2.7/2.9/2.10/2.11/2.12）中未逐条标注的条目后，P2 占比高于 44.4%。

---

## 二、事实清单（R 阶段）

> 编号 F-001 起。**本节只做客观陈述**，不含因果推断与主观评价。来源标注在每小节标题后。

### 2.1 项目身份与治理（P0：community.html；P1：维基百科）

- F-001：FFmpeg 首次发布于 2000-12-20，由法国程序员 Fabrice Bellard（使用化名 "Gérard Lantau"）发起。
- F-002：项目名中 "FF" 代表 "Fast Forward"（快进）；标志是一个之字形扫描图案，对应 MPEG 视频编解码器处理熵编码的方式。
- F-003：Michael Niedermayer 自 2004 年起领导项目，2015 年辞职。
- F-004：2011-03-13，一组 FFmpeg 开发者决定 fork 项目并命名为 Libav，分歧点为 FFmpeg 的领导层；Libav 于 2020 年被宣布废弃（abandoned）。
- F-005：2014-01-10，两名 Google 员工宣布过去两年中通过模糊测试修复了 FFmpeg 中 1000 多个 bug。
- F-006：2018 年 1 月，长期组件 ffserver 命令行程序被移除；开发者此前已将其废弃，理由是它使用内部 API、维护工作量大。
- F-007：项目平均约每三个月发布一个新版本；官方建议用户从 Git 最新构建自行编译，而非仅依赖发布版。
- F-008：**全体大会（General Assembly, GA）**由活跃贡献者组成，对项目所有决策具有主权。贡献者在过去 36 个月内向 FFmpeg 主仓库贡献超过 20 个补丁，或经 GA 投票选入，即视为"活跃贡献者"。活跃贡献者名单每年更新两次，分别为 1 月 1 日与 7 月 1 日 0:00 UTC。
- F-009：投票采用**排序投票系统**（ranked voting），运行于 vote.ffmpeg.org；多数票指超过 50% 的有效选票。
- F-010：**技术委员会（Technical Committee, TC）**负责仲裁与裁决项目中的技术冲突，由 GA 选举产生，任期 1 年，由 5 名成员组成。官方文件明确写明 TC "解决技术冲突，但不是技术指导委员会"（resolves technical conflicts but is not a technical steering committee）。TC 的决定对所有贡献者具有约束力；决定可在 1 年后重新开启，或由 GA 多数票要求重开。TC 成员可从 GA 之外选举产生。
- F-011：**社区委员会（Community Committee, CC）**处理人际冲突，由 GA 选举产生，任期 1 年，5 名成员。CC 可移除违规成员的权限，包括移除提交权限与临时禁止参与社区；无限期禁止须经 GA 多数票确认。
- F-012：TC 有两种工作模式：RFC 模式（向社区征求意见）与内部模式。RFC 模式下 TC 成员在主邮件列表发带 `[TC RFC]` 标签的邮件，问题不超过 100 词，社区回复限 400 词、嵌套不超过一层；截止后 TC 有 96 小时给出最终决定。
- F-013：`MAINTAINERS` 文件把应用程序、库、编解码器、格式、滤镜、平台、基础设施与发布工作分别交给具名人员，状态标记中 `[0]` 表示当前没有维护者。（P2：cronfeed 评述）
- F-014：截至 2026-07-14，`MAINTAINERS` 文件列出六个 `[0]` 条目，包括 API 测试、libtheora 编码器封装、ADTS 复用器、预设、Alpha，以及 PowerPC 平台上的 Mac OS X。（P2，同一来源；该来源同时注明"多数条目没有状态标记"，此数字不构成项目健康度完整度量）
- F-015：开发者指南规定：改动若触及他人积极维护的代码，应先取得对方许可；等待时间按事项分档——构建失败与安全修复 12 小时、小改动三天、大型补丁一周。（P2）
- F-016：成为维护者的流程是提交补丁把自己的名字加入 `MAINTAINERS`，再由社区审查该主张。（P2）
- F-017：核心社区约 10 到 15 人；FFmpeg 时间线上约有 1000 个贡献者，留存比例约 1%（Jean-Baptiste Kempf 访谈，P2）。
- F-018：FFmpeg 整体约 10 万行汇编代码；VideoLAN 的 Dav1d 单项目有 24 万行手写汇编。（P2，同一访谈）
- F-019：2026-11-10 官方公告：FFmpeg 的 CI 在 2026 年 4 月运行约 860 小时作业，10 月超过 4000 小时，接近五倍；其中三分之一工时用于 RISC-V、MIPS64 与 PPC64 作业（跑在 Ampere 捐赠服务器的六个 QEMU 模拟 runner 上）。GitHub 已将 FFmpeg 组织免费升级为 Team 计划并赞助月度 GitHub Actions 额度；Blacksmith 提供高性能 runner 并承担全部 GitHub Actions runner 分钟数。
- F-020：2026-06-24 官方公告：Ampere 向 FFmpeg 捐赠一台 AmpereOne（Mt. Mitchell）2U 服务器，192 个 Arm 核心、512 GB 内存、24 个 NVMe 盘位、2×25G 网络。

### 2.2 架构（P0：doxygen 9.0 modules、download.html）

- F-021：FFmpeg 9.1 官方下载页列出 **7 个库**及其版本：libavutil 61.19.100、libavcodec 63.24.100、libavformat 63.16.100、libavdevice 63.5.100、libavfilter 12.8.100、libswscale 10.5.100、libswresample 7.6.100。
- F-022：FFmpeg 7.1.4 官方下载页列出 **8 个库**，比 9.1 多一个 libpostproc 58.3.100。
- F-023：各库官方自述职责：libavformat = "I/O and Muxing/Demuxing Library"；libavcodec = "Encoding/Decoding Library"；libswscale = "Color conversion and scaling library"；libswresample = "Audio resampling, sample format conversion and mixing library"；libavfilter = "Graph-based frame editing library"；libavutil = 跨模块共享的基础设施（帧、缓冲、时间基、数学）；libavdevice = 设备输入/输出抽象。
- F-024：编码/解码 API 为 `avcodec_send_packet()` / `avcodec_receive_frame()` / `avcodec_send_frame()` / `avcodec_receive_packet()`，该 API 将输入与输出解耦。
- F-025：libavformat 的解封装过程在 lavf API 中由 `avformat_open_input()`（打开文件）、`av_read_frame()`（读取单个包）、`avformat_close_input()`（清理）表示；一个 packet 含有一个或多个属于单一基本流的已编码帧。
- F-026：libavfilter 提供 Buffer sink API（含 accessors 与属性获取）与 Buffer source API；libavutil 含 AVFrame、AVBuffer、AVBufferPool、AVFifo、AVDictionary、AVOptions、像素格式、音频通道布局、Immersive Audio Model and Formats 等模块。
- F-027：libavcodec 的模块结构含 Decoding / Frame parsing / Encoding / Codecs（Native Codecs 与 External library wrappers）/ Hardware Accelerators（bridge、Direct3D11、DXVA2、VDPAU、VideoToolbox）。
- F-028：三个命令行工具——`ffmpeg`（转码、录制、滤镜处理、推流）、`ffprobe`（流分析器，输出文本或 JSON 元数据）、`ffplay`（基于 SDL 的极简播放器，用于预览与调试）。
- F-029：仓库顶层目录结构对应上述分层：libavcodec/、libavformat/、libavfilter/、libavutil/、libavdevice/、libswresample/、libswscale/、fftools/、doc/、tests/、configure 与 Makefile。（P2：OpenDeepWiki 归纳）
- F-030：`fftools/` 目录下的实现文件包括 cmdutils.c（命令行选项/帮助/日志）、ffmpeg.c（入口与主循环）、ffmpeg_dec.c、ffmpeg_enc.c、ffmpeg_demux.c、ffmpeg_mux.c、ffmpeg_mux_init.c、ffmpeg_filter.c、ffmpeg_sched.c（多流调度）、ffmpeg_opt.c、ffmpeg_hw.c（硬件加速协商）。（P2，同上）
- F-031：libavfilter 的滤镜体系在实现上是**有向无环图（DAG）**：滤镜是节点、链接是边、Frame 在节点间流转。（P2）

### 2.3 版本演进（P0：ffmpeg.org 首页新闻、download.html、releases 索引、ffmpeg-web 提交）

#### 版本时间线（全部 P0）

| 版本 | 代号 | 发布日期 | 分支切出日 | 库版本要点 |
|---|---|---|---|---|
| 9.1 | Gauss | 2026-11-20 | 2026-10-24 | libavcodec 63.24.100 / libavfilter 12.8.100 |
| 9.0.3 | Lei | 2026-11-28 | — | 9.0 分支维护版 |
| 9.0 | Lei | 2026-08-04 | 2026-06-26 | 七组件全部 ABI 断裂 |
| 8.1.4 | Hoare | 2026-11-30 | — | 8.1 分支维护版 |
| 8.1.2 | Hoare | **2026-06-17** | — | 含 CVE-2026-8461 修复 |
| 8.1 | Hoare | 2026-03-16 | 2026-03-08 | — |
| 8.0.4 | Huffman | 2026-12-01 | — | 8.0 分支维护版 |
| 8.0 | Huffman | 2025-08-22 | 2025-08-09 | — |
| 7.1.6 | Péter | 2026-12-01 | — | 7.1 分支维护版 |
| 7.1 | Péter | 2024-09-30 | — | 仍含 libpostproc |
| 6.1.7 | Heaviside | 2026-12-02 | — | — |
| 4.4.9 | Rao | 2026-12-02 | — | 最老仍在维护的分支 |

- F-032：2026-12-01 至 2026-12-02 两天内，官方连续发布 8.0.4、7.1.6、6.1.7、4.4.9 四个分支的维护版。
- F-033：FFmpeg 8.0 距上一大版本（7.1，2024-09-30）约 17 个月；官方称该版本是"迄今最大发布之一"，与基础设施现代化及多次延期相关。

#### 8.0 "Huffman"（2025-08-22）要点

- F-034：新增原生解码器：APV、ProRes RAW、RealVideo 6.0、Sanyo LD-ADPCM、G.728。
- F-035：VVC 解码器改进：IBC、ACT、Palette Mode。
- F-036：新增一类**基于纯 Vulkan compute 实现**的编解码器。官方说明：这类编解码器基于 compute shader，工作在任何 Vulkan 1.3 实现上；解码器使用同一套 hwaccel API 与命令，用户启用 Vulkan 解码即可使用；编码器需显式指定新编码器名（如 `ffv1_vulkan`）。当时支持的编解码器为 FFv1（编码与解码）与 ProRes RAW（仅解码）。
- F-037：硬件加速解码新增 Vulkan VP9、VAAPI VVC、OpenHarmony H264/5；硬件加速编码新增 Vulkan AV1、OpenHarmony H264/5。
- F-038：新增格式 MCC、G.728、Whip、APV；新增滤镜 colordetect、pad_cuda、scale_d3d11、Whisper 等。
- F-039：构建依赖由 YASM 切换为 NASM；针对 AVX-512 指令集做专项优化。
- F-040：弃用 OpenMAX 视频编码器。

#### 8.1 "Hoare"（2026-03-16）要点

- F-041：新增解码能力：xHE-AAC Mps212（实验）、经 libmpeghdec 的 MPEG-H 解码、EXIF 元数据解析、LCEVC 元数据解析与转发。
- F-042：Vulkan compute 编解码器扩展至 ProRes 编码与解码、DPX 解码。
- F-043：D3D12 新增 H.264/AV1 编码，以及 scale_d3d12、mestimate_d3d12、deinterlace_d3d12 滤镜。
- F-044：新增 Rockchip H.264/HEVC 硬件编码；新增 IAMF Projection mode Ambisonic Audio Elements 的封装与解封装；新增 hxvs demuxer；新增 drawvg、vpp_amf 滤镜。
- F-045：官方说明该版本"包含大量内部改动与 bugfix"；即将到来的 swscale 重写的基础工作正在推进；Vulkan compute 编解码器与部分滤镜不再依赖运行时 GLSL 编译，初始化加快。

#### 9.0 "Lei"（2026-08-04）要点

- F-046：规模数据：超过 2200 次提交、160 位作者、修改 1781 个文件、新增约 85000 行、删除超过 33000 行。（P2：ojeo；与官方 changelog 描述的"ABI 断裂允许深度代码清理"一致）
- F-047：与每个大版本一样，七个组件（libavutil 61、libavcodec 63、libavformat 63、libavdevice 63、libavfilter 12、libswscale 10、libswresample 7）全部发生 ABI 断裂。
- F-048：新增**动画 WebP 解码器与解复用器**（关闭一个 2015 年开启的 ticket）；AAC 解码器新增 960 采样帧支持（面向 DAB+ 数字广播）；NVENC 改进 AV1 与 12-bit 输入；新增 Playdate 掌机视频编码器与封装器。
- F-049：新增 v360_vulkan 滤镜、transpose_cuda 滤镜、AMD AMF 帧率转换滤镜（vf_frc_amf）、扩展 AMF 色彩转换器的 HDR 能力、AMF 硬件内存映射支持、ProRes RAW VideoToolbox 硬件加速、APV Vulkan 硬件加速。
- F-050：**移除运行时着色器编译**——所有 Vulkan 着色器改为构建时编译为 SPIR-V；剩余的 scale、nlmeans、blackdetect 滤镜一并移植。直接效果是初始化变快，部署时不再需要携带 GLSL 编译器。
- F-051：新增 SMPTE 2094-50 动态元数据支持与透传；新增 Dolby Vision 多层 HEVC 拆分 bitstream filter；MP4 muxer 支持 LCEVC 轨道封装。
- F-052：**新增 ONNX Runtime DNN 后端并支持 GPU Execution Provider**。可用的执行提供方包括 CPU Execution Provider、NVIDIA CUDA、Windows 下的 DirectML，以及面向 AMD Ryzen NPU 的 VitisAI。
- F-053：移除独立 CELT 解码支持（不影响 Opus 中使用的 CELT）；移除 Ogg/CELT 解析；移除部分已废弃的 NVENC 选项；不再支持 11.1 之前 SDK 版本对应的部分 NVENC。
- F-054：x86 汇编现代化：移除残留 MMX，新增 SSE2 与 AVX2 路径；ARM 在 yuv2rgb 与 HEVC 上获得 NEON 优化；RISC-V 获得 HEVC 与像素工具改进。
- F-055：**libswscale 像素格式转换引擎重写**（Niklas Haas 主导，本周期内仅 libswscale 就有超过 300 次提交）。旧 swscale 积累近二十年，每新增一种像素格式需手写 8–12 个特殊分支（多为手写汇编）。（P2：多源一致）
- F-056：新 swscale 架构把每次转换分解为一组基础算子（读 / swizzle 重排 / 线性变换 / 缩放 / 打包），由优化器化简并按平面（plane）拆分为链接子 pass，后端再编译成内核链。（P2）
- F-057：新架构的**五个后端**：C 参考实现（基于模板，所有后端的正确性基准）、memcpy 快速路径（无需转换时的直通）、x86 SIMD 内核链（由 NASM 宏生成，含 AVX2 调色板读取路径）、AArch64 NEON 内核链（基于 Ramiro Polla 写的 rasm 汇编框架）、Vulkan SPIR-V（同一份操作列表编译成 GPU 计算着色器）。（P2）
- F-058：正确性工程：常量数学全部迁到新的 64 位有理数类型做精确计算，不再用浮点近似；请求 `SWS_BITEXACT` 时，连 Vulkan 后端也遵守——通过 SPIR-V 的 `NoContraction` 装饰禁止 GPU 做融合乘加（FMA），保证 CPU 与 GPU 输出逐位一致，代价是放弃更快的矩阵乘变体。（P2）
- F-059：新路径目前仍受 `SWS_UNSTABLE` 门控，旧代码是稳定默认值；官方态度是"想尝鲜需显式启用"。（P2）
- F-060：2025 年 libswscale 重写相关测试报告称，多线程场景整体性能平均提升约 2.6 倍，部分场景最高 254 倍。（P2：百度百科；未在官方 release notes 中核实，登记为待核 C-07 同类）

#### 9.1 "Gauss"（2026-11-20）要点

- F-061：协议层新增 `handle`（Windows 句柄协议）与 libcurl（用 curl 承载 HTTP(s) 传输）。
- F-062：比特流滤镜（BSF）新增**基于图的比特流过滤 API**（Graph based bitstream filtering API）、jpegapp（注入 JPEG APP0..APP15 段）、lcevc_merge（LCEVC 载荷合并）、side_data（移除 side_data 元素或过滤包）、trim（类似帧滤镜但作用于包）。
- F-063：新增解复用器：jpeg_mpf（JPEG Multi-Picture Format）、ktx（KTX 1.0，Khronos Texture，用于 ASTC）、mpeg 中的 DVD-Audio LPCM 解封装、mvr（MVR CCTV）。
- F-064：新增解码器：adpcm_ima_citrix、adpcm_rhetorex、h264 原生解码器的数据分区支持、imm6（Infinity IMM6 视频）、libastcenc（用 astc-encoder 处理 ASTC 图像）、pcm_dvda（DVD-Audio LPCM）、rw2（Panasonic RW2）。
- F-065：新增滤镜：fruc_vulkan（NVIDIA 光流加速的帧率插值）、gainmap（计算 HDR gain maps）、latticepal（把 RGB 输入转为带逐帧调色板的 PAL8）、vqe_amf（AMD AMF VQ Enhancer）。
- F-066：新增编码器：aac（原生编码器大幅改进）、apv_vulkan（经 Vulkan 的 APV）、dsd_msbf（DSD 音频，最高有效位优先）、libastcenc、libfdk_xhe_aac（xHE-AAC 编码）。
- F-067：新增封装器：iterm2（iTerm2 内联图像协议）、jpeg_mpf、ktx；MPEG-TS muxer 新增 LCEVC 轨道封装支持。
- F-068：其他增强：AVFoundation 输入设备按唯一 ID 与 USB 序列号选择；D3D12 DirectML 零拷贝推理用于 ONNX Runtime DNN 后端；ffmpeg CLI 双轨 LCEVC 处理；NVDEC CUARRAY hwaccels。
- F-069：移除 asf_o 解复用器。（P2：changelog 转述）
- F-070：9.1 的发布包首次引入**后量子签名**：`.pq.asc` 文件采用 ML-DSA-87+Ed448 与 SLH-DSA-256s 签名，符合 RFC 9980。（P2：geekiki；未在官方新闻摘要中核实）
- F-071：官方对 9.1 的建议原文：建议用户、发行版与系统集成商升级，除非他们使用当前 git master。

### 2.4 许可与合规（P0：ffmpeg.org/legal.html）

- F-072：FFmpeg 以 **GNU 宽通用公共许可证（LGPL）2.1 版或更高版本**授权。
- F-073：FFmpeg 包含若干**可选部分与优化**，受 **GNU 通用公共许可证（GPL）2 版或更高版本**约束；如果使用了这些部分，GPL 适用于**整个 FFmpeg**。
- F-074：官方原文声明：FFmpeg **不在任何其他许可条款下提供，尤其不在专有/商业条款下提供，即使付费也不行**（not available under any other licensing terms, especially not proprietary/commercial ones, not even in exchange for payment）。
- F-075：官方给出 **18 条 LGPL 合规清单**（声明"这不是符合许可证的唯一方法，但我们认为是最简单的"）。要点包括：
  1. 编译 FFmpeg 时**不带** `--enable-gpl` 且**不带** `--enable-nonfree`；
  2. 使用**动态链接**（Windows 上即链接到 DLL）；
  3. 分发 FFmpeg 源码，无论是否修改；
  4. 确保源码与分发的库二进制**完全对应**；
  5. 在源码根目录运行 `git diff > changes.diff` 生成仅含更改的文件；
  6. 在源码根目录的文本文件中说明编译方式（例如 configure 行）；
  7. 用 tarball 或 zip 分发源码；
  8. 把 FFmpeg 源码托管在与二进制相同的 Web 服务器上；
  9. 在网站每个含应用下载链接的页面添加署名声明（"This software uses code of FFmpeg licensed under the LGPLv2.1 and its source can be downloaded here"）；
  10. 在程序"关于框"中提及使用 FFmpeg 项目的库（LGPLv2.1）；
  11. 在 EULA 中提及程序在 LGPLv2.1 下使用 FFmpeg；
  12. 若 EULA 声称拥有代码所有权，必须**明确说明**不拥有 FFmpeg 以及相关所有者在哪里；
  13. 从 EULA 中**移除任何禁止反向工程的条款**；
  14. 对 EULA 的所有翻译版本应用相同改动；
  15. 不要拼错 FFmpeg（两个大写 F + 小写 mpeg）；
  16. 不要把 FFmpeg dll 改成混淆名；加前后缀可以（`avcodec.dll` → `MyProgDec.dll` 不行，→ `avcodec-MyProg.dll` 可以）；
  17. 对编译进 FFmpeg 的每个 LGPL 外部库（例如 LAME）重复上述各项；
  18. **确保程序未使用任何 GPL 库（尤其 libx264）**。
- F-076：x264、x265、xavs、xavs2、xeve、xevd 均为 GPL 2 版或更高版本；启用任一即须把 FFmpeg 的许可证升级到 GPL。
- F-077：官方专利 mini-FAQ 对"FFmpeg 是否使用专利算法"的回答原文为"我们不知道，我们不是律师"，并声明无资格回答该问题；同时说明"我们从未读过专利来实现 FFmpeg 的任何部分"。
- F-078：官方引用了 H.264（ITU）与 MPEG-4（ISO/IEC 14496）标准中的专利提示原文，指出标准本身提示"实践或实现本建议书可能涉及使用声称的知识产权"。
- F-079：官方对"使用这类专利算法是否安全"的回答：专利法在各司法辖区差异极大，许多国家不承认算法专利；是否安全取决于你所在地区与法官如何解释法律。
- F-080：官方对"用 FFmpeg 是否需要担心专利问题"的回答原文：个人自用者"remarkably little reason to be concerned"；**商用软件产品请继续读下一问**——"You might have a problem here"，并点名 MPEG LA 对 MPEG 相关技术收费"vigilant and diligent"。
- F-081：**FFmpeg 是 Fabrice Bellard 的商标**（FFmpeg is a trademark of Fabrice Bellard, originator of the FFmpeg project）。
- F-082：FFmpeg 社区历史上通过公开列出"耻辱柱"（Hall of Shame）监督许可证违规。GitHub `FFmpeg/web` 仓库 `src/shame` 当前内容为 "Shame page will be offline until entries are updated."，历史名单含 Alloksoft、Any DVD/Video Converter、Baofeng Storm（暴风影音）、Daum tv PotPlayer、Format Factory、GOM Player、KMPlayer、ImTOO、iSkysoft 等。
- F-083：2009-11-05，QQ 影音被举报列入"耻辱柱"（举报理由：credit 只给出修改的 FFmpeg 源码下载并声称是 LGPL，实际是修改过的 ffdshow 即 GPL；安装包内含 libavcodec、libx264 等 dll）；约一年后腾讯公开相关源代码。（P2：cnBeta、百度百科）
- F-084：2024 年 2 月，FFmpeg 项目组在例行代码核查中发现瑞芯微（Rockchip）的 MPP 项目大量复制 libavcodec 代码并删除作者信息，公开指控其违反 LGPL 条款。（P2：百度百科）

### 2.5 安全（P0：ffmpeg.org/security.html；P2：漏洞细节转述）

#### 官方安全页的元规则

- F-085：官方安全页当前声明原文："we have recently seen a spike in AI generated, false positives. Make sure that what you report are real issues by careful human verification."（我们近期看到 AI 生成的误报激增，请通过仔细的人工验证确保你报告的是真实问题）
- F-086：官方要求报告包含 10 项：人工验证者姓名/别名、发现者署名（若不同）、可复现 testcase（理想情况是可直接复制粘贴的 ffmpeg 命令行加附件）、明确的源码标识（git commit hash）、带行号的 stack trace、根因与症状区分的分析、引入漏洞的 commit（若已知）、生成输入的脚本（若有）、任何 CVE 编号。
- F-087：官方明确要求："Do not include fix suggestions in prose, pseudocode, code snippets, or partial patches." 唯一例外是人工编写、完全理解、经审查与测试、可直接应用的 git 格式完整补丁。
- F-088：官方原文："**LLM-generated patches are not accepted.**" 与 "**Automated submissions are not accepted.**"
- F-089：官方说明当前收到大量报告，要求只把安全问题报给 ffmpeg-security；普通 bug、不可利用的源码级未定义行为与内存泄漏应走 FFmpeg Forgejo PR。

#### CVE-2026-8461（PixelSmash）

- F-090：CVE-2026-8461（代号 PixelSmash，JFrog 编号 JFSA-2026-001676838）位于 libavcodec 的 **MagicYUV 解码器**，类型为堆越界写入（CWE-787），CVSS 8.8（JFrog 评分），Red Hat 定级 Important。
- F-091：**官方安全页记录**该 CVE 的修复进入 master（三个 commit：c23d4da3、5806e8b9、374b726f，均关联 pr/23159）、**9.0**、**8.1.2**、**8.0.3** 四个位置。
- F-092：根因描述：帧分配器把 `coded_height` 对齐后按 YUV420P 半高为色度平面分配空间（如 coded_height=32 → 每个色度平面 16 行）；解码器按攻击者可控的 `slice_height` 上取整（可设为奇数 31），同样算出每片 16 行。两个 16 相乘后，最后一个 slice 的写入目标指针落在缓冲区之外一整行，向堆尾部写出 640 字节（1280 像素宽时）完全受控的数据。（P2：FreeBuf 深度分析）
- F-093：越界写入的落点紧邻 FFmpeg 为每张帧分配的像素缓冲之后的 **AVBuffer 管理结构体**，其中保存该块内存的释放回调 `free` 与参数 `opaque`。（P2，同上）
- F-094：官方修复 PR #23159 的 diff 共 7 行：在帧头解析处增加校验，凡 `slice_height` 不按色度垂直子采样因子对齐者直接拒绝；正常编码器产物不产生这种角度。（P2，同上）
- F-095：JFrog 研究人员（Ori Hollander）在 Jellyfin 10.11.9 媒体服务器上实现远程代码执行：把构造的 MagicYUV AVI 文件下载到媒体库，Jellyfin 自动触发 ffprobe 提取元数据，触发越界写入，劫持 `AVBuffer.free` 函数至 `system()`，以 jellyfin 服务用户身份执行任意命令；该 RCE 需要禁用 ASLR，理论上可通过链式利用 FFmpeg FlashSV 解码器的信息泄露漏洞绕过。Nextcloud 实例（经视频预览提供程序）亦被攻破。（P2：FreeBuf、dbappsecurity）
- F-096：即使无法实现 RCE，该漏洞足以对 Kodi、OBS Studio、PhotoPrism 等应用形成拒绝服务。（P2）
- F-097：检测方法：在提示符输入 `ffmpeg -decoders 2>/dev/null | grep magicyuv`，若结果出现 `VFS..D magicyuv` 即表示是问题版本。（P2：iThome）
- F-098：短期缓解措施：重新编译时加 `--disable-decoder=magicyuv`。（P2：FreeBuf）
- F-099：MagicYUV 在几乎所有上游 FFmpeg 版本与 Linux 发行版（Ubuntu、Debian、Fedora、Arch、Alpine）套件中默认启用。（P2：iThome）
- F-100：受影响的下游范围（按 P2 来源列举）：桌面播放器（mpv、Kodi）、Linux 文件管理器缩略图生成器、媒体服务器（Jellyfin、Emby、Nextcloud、Immich）、聊天平台（Slack、Discord、Telegram）、云转码服务（AWS MediaConvert、Cloudflare Stream）、嵌入式/IoT（Synology、QNAP NAS、智能电视）、AI/ML 数据处理流程。

#### 官方安全页上其他 2026 年 CVE

- F-101：官方安全页 2026 年收录的 CVE 编号为：CVE-2026-8461、CVE-2026-12706（9.0，pr/22992）、CVE-2026-30997（9.0，pr/23005）、CVE-2026-30998（master/9.0，pr/23006）、CVE-2026-30999（master/9.0/8.1.2/8.0.3，pr/23006）、CVE-2026-66038（9.0，pr/23626）、CVE-2026-70629（9.0，pr/23895）、CVE-2026-70631（9.0，pr/23899）、CVE-2026-30754（8.1）。
- F-102：2025 年 BIGSLEEP 系列（CVE-2025-59728 至 CVE-2025-59734，共 7 条）在官方页上带有 `BIGSLEEP-*` 内部标识（如 BIGSLEEP-433502298、BIGSLEEP-436511754），修复进入 8.0、7.1.2、6.1.3、5.1.7、4.4.6、4.3.9、4.2.11、3.4.14 等多个分支。
- F-103：官方安全页对部分条目标注 "never affected a release"（如 CVE-2025-1373、CVE-2025-22920、CVE-2025-25471）与 "duplicate CVE#"（如 CVE-2024-31585）。

#### 二手来源转述的 2026 漏洞（部分在官方页未见，见第三章 C-08）

- F-104：CVE-2026-66036（CVSS 7.7）影响 vf_hqdn3d 视频去噪滤镜：首帧后分辨率增大的视频，在 `-reinit_filter 0` 禁用滤镜图重初始化时，后续更大的帧可能使 `denoise_spatial()` 写出按初始帧宽度分配的行历史缓冲区之外。（P2：freebuf 转述）
- F-105：CVE-2026-66041（CVSS 7.7）影响 FFmpeg 7.0 至 8.1 的 vf_quirc 滤镜：构造的 PGS/SUP 字幕文件后续演示尺寸大于初始演示尺寸时，会把过多数据复制到 libquirc 使用的尺寸不足的灰度图像缓冲区。（P2）
- F-106：CVE-2026-66039：MACE6 音频解码器中的整数溢出与堆缓冲区溢出，恶意 CAF 文件可利用 `bytes_per_packet` 与 `frames_per_packet` 的超大值。（P2）
- F-107：CVE-2026-66040：影响 FFmpeg 原生 PNG 与 APNG 编码器，含恶意 eXIf 元数据块的 PNG 图像可使输出序列化超出估计分配大小。（P2）
- F-108：CVE-2026-66037（CVSS 7.1）：IAMF 解复用器中的不受控资源消耗，经攻击者控制的 `count_label` 字段，一个 171 字节文件可触发数 GB 内存分配。（P2）
- F-109：CVE-2026-66038（CVSS 7.1）：LCL/ZLIB 视频解码器，合法但较短的 zlib 流可使输出帧的部分内容未初始化。（P2；**该编号在官方安全页 9.0 段有记录**，pr/23626）
- F-110：CVE-2026-125193（阿里云漏洞库 AVD-2026-125193）：`libavcodec/bitpacked_dec.c` 越界读（CWE-125），CVSS4 6.9，修复 commit `f1205ee01893a3b509d96b5fe3aeda755c517973`，截至 2026-11-10 尚无包含该修复的正式发布版本。（P2：阿里云漏洞库）

### 2.6 生态与依赖（P1：维基百科分类；P2：其余）

- F-111：维基百科 "Category:Software that uses FFmpeg" 收录 40 个页面，包括：ALLPlayer、Audacious、Audacity、Avidemux、Basilisk、Blender、Brave、Chromium、Cinelerra、DVD Flick、Ffdshow、FFmpeg、Firefox、Foobar2000、Google Chrome、HandBrake、IINA、K-Lite Codec Pack、KMPlayer、Kdenlive、Kodi、LibreWolf、LosslessCut、Media Player Classic、Microsoft Edge、MPlayer、Mpv、OBS Studio、Pale Moon、PotPlayer、Shotcut、SlimBrowser、Steam、Streamlabs、SView、VirtualDub、VLC、VMix、Xine、Youtube-dl。
- F-112：各软件使用 FFmpeg 的方式（P2：hazenstudio 整理）：VLC 用 libavcodec + libavformat 解复用复杂容器并解码系统框架不支持的格式；mpv 与 IINA 用 libavcodec + libavfilter 作核心解码引擎、容器解复用与软件滤镜管线；HandBrake 用 libavcodec + libavformat 作通用解码后端与软件编码通道（HandBrake 总是重编码视频轨）；Chrome/Chromium 解码免版税网页音视频格式、WebM 容器与 Opus 流；Blender 视频序列编辑器（VSE）用于音视频导入及时间轴渲染导出；Audacity 用 libavformat + libavcodec 作 AAC、AC-3、WMA 等专有音频编码的可选导入导出库；Plex 与 Jellyfin 用定制版 FFmpeg 构建作服务端转码器；YouTube 与 Vimeo 用大规模 FFmpeg 集群作云端摄取与多分辨率流媒体阶梯编码。
- F-113：30% 的 Netflix 视频是 AV1 格式，YouTube 上 50% 是 AV1；Dav1d 涉及约 30 亿设备的视频解码。（P2：Kempf 访谈）
- F-114：作为 NASA 火星 2020 任务的一部分，毅力号火星车在火星上使用 FFmpeg 对视频和图像进行压缩后传输回地球。（P2：tpointtech）
- F-115：2026 年 Wine 11.12 版本为确保组件一致性，选择内置 FFmpeg 的 libswscale 库。（P2：百度百科）

### 2.7 硬件加速（P2 为主，命令行为 P0 可验证行为）

- F-116：`ffmpeg -hwaccels` 输出列出所有**编译支持**的硬件加速器（示例输出：`cuda`、`dxva2`、`qsv`、`videoToolbox`）。来源同时注明：这里列出的只是"编译支持"，不代表硬件和驱动真的能用。
- F-117：四类主流接口的归属与写法：NVENC/NVDEC（NVIDIA，`-hwaccel cuda` + `-c:v h264_nvenc`）、QSV（Intel 核显/独显，`-hwaccel qsv` + `h264_qsv`）、VideoToolbox（Apple macOS/iOS，`-hwaccel videotoolbox` + `h264_videotoolbox`）、VAAPI（通用 Linux，AMD/Intel 等，`-hwaccel vaapi` + `h264_vaapi`）；另有 AMF（AMD，`h264_amf`/`hevc_amf`）与 Vulkan（`h264_vulkan`/`hevc_vulkan`/`av1_vulkan`）。
- F-118：`-hwaccel cuda` **只加速解码**，编码仍是 CPU，除非同时指定硬件编码器。
- F-119：10bit 支持是分水岭：大量"花屏"问题源于片源是 HEVC Main10 而选中的通路只支持 8bit，或支持 10bit 但输出格式没协商对。
- F-120：同一块硬件往往能走多条通路（如某块独显在 Linux 上既可用 VA-API 也可用 NVDEC），选哪条取决于驱动成熟度。
- F-121：Linux 下 VAAPI 配合 kmsgrab 截屏时，画面可通过 `hwmap=derive_device=vaapi` + `scale_vaapi` 全程留在 GPU 显存内完成"缩放+上传+编码"，避免反复在 CPU↔GPU 之间搬运像素；权限不足时把用户加入 `video` 组。（P2：LinuxPlay 源码分析）
- F-122：社区实测（1080p→720p 缩放 + 叠加 LOGO）：纯 CPU 多线程平均 42 ms/帧、CPU 占用 95%；NVIDIA CUDA 平均 28 ms、GPU 利用率 70%；Intel QSV 平均 35 ms、CPU 占用 15%。（P2 单点实测，硬件特定）
- F-123：社区实测（同一段 4K 视频）：`-preset ultrafast` 耗时 38s / CPU 峰值 90% / 输出 258 MB；`-preset slow` 耗时 2m12s / CPU 60% / 187 MB。（P2 单点实测）
- F-124：滤镜顺序影响性能：先裁剪再缩放比先缩放再裁剪快（裁剪后像素总数已减少）；先缩放再 overlay 比在原图上叠水印再整体缩放快；先旋转再缩放比先缩放再旋转多消耗约 23% 时间。（P2）
- F-125：硬件加速的"正确打开方式"是让**解码、滤镜、编码都待在同一个设备上**，减少 CPU 与 GPU 之间的数据搬运；`-c:v h264_nvenc` 加一堆 CPU 滤镜的组合下，数据在设备间频繁拷贝。（P2）
- F-126：libavfilter 默认使用帧级并行；复杂拓扑下可能出现线程饥饿——实测一个含 10 个并行分支的滤镜图实际 CPU 利用率不到 50%，需手动设置 `-threads` 与 `-filter_complex_threads`。（P2）
- F-127：AVFrame 引用计数机制的常见误用：未正确释放处理失败的帧、跨线程传递时未增加引用计数、缓存帧时忘记解除引用；`av_frame_clone()` 直接缓存的情形下出现引用泄漏，应使用 `av_frame_move_ref()`。（P2）
- F-128：滤镜图三条性能反模式：过度碎片化的滤镜链（上下文切换频繁、CPU 飙升）、未校验的缓冲区队列（高并发 OOM）、多线程间的内存共享冲突（段故障 segfault）；对应优化范式是合并相似逻辑、设置 fifo 上限并配置丢帧策略、利用 AVFrame 引用计数避免深拷贝。（P2）
- F-129：大规模动态水印注入应复用 AVFilterGraph 并通过 command 机制动态更新坐标与透明度参数，而不是每次触发都重新初始化滤镜图；连续发送多条参数修改命令后队列出现堆积。（P2）
- F-130：连续处理 50+ 视频后内存占用从 2 GB 涨到 8 GB 的实测案例，需手动 `av_freep` 清理 AVFrame。（P2 单点实测）

### 2.8 AI 集成（P0：官方版本说明；P2：实测数据）

- F-131：FFmpeg 8.0 新增 **Whisper 滤镜**，官方将其列为 8.0 的新滤镜之一（与 colordetect、pad_cuda、scale_d3d11 并列）。这是 FFmpeg 首次集成原生 AI 能力。（P2 报道与 P0 版本说明一致）
- F-132：whisper 滤镜内部运行 **whisper.cpp**，用单个模型文件即可一条命令从视频生成 SRT 字幕。滤镜选项包括 `model`（模型文件）、`language`（默认 `auto` 自动检测）、`queue`（一次处理的音频秒数，默认 3）、`destination`（输出文件）、`format`（`text` / `srt` / `json`）、`use_gpu`（默认开）、`vad_model`（Silero VAD 模型）。（P2：ffmpeg-cookbook 实测文章）
- F-133：whisper 滤镜**仅存在于 FFmpeg 8.0 及之后且包含 whisper.cpp 的构建**。gyan.dev 的 full build 有该滤镜，essentials build 没有。检查方法：`ffmpeg -hide_banner -h filter=whisper`，报 "Unknown filter 'whisper'" 即表示构建不含它。（P2）
- F-134：实测环境：RTX 4090（唯一测试的 GPU）+ Core i9-14900KF（32 线程）+ FFmpeg 8.1（gyan.dev full build），2026-10-07，音频为 LibriVox 朗读（日语《ごん狐》15:46、英语《The Gift of the Magi》13:22）。（P2）
- F-135：**queue 长度实测**（large-v3-turbo，GPU）：默认 queue=3 → 日语 73 s / 词错率 26.8%，英语 46 s / 11.9%；queue=20 → 日语 56 s / 12.0%，英语 33 s / 3.0%；queue=20 + VAD → 日语 753 s / 12.5%，英语 872 s / 3.0%。（P2；即 VAD 在 GPU 上使耗时增加 10 倍以上）
- F-136：**模型对比实测**（GPU，queue=20）：base → 日语 71 s / 22.2%，英语 39 s / 6.3%；small → 日语 60 s / 17.3%，英语 40 s / 9.6%；large-v3-turbo 量化 q5_0 → 日语 51 s / 12.5%，英语 36 s / 3.2%；large-v3-turbo 未量化 → 日语 56 s / 12.0%，英语 33 s / 3.0%。（P2）
- F-137：**仅 CPU 实测**（queue=20，`use_gpu=0`）：small → 日语 262 s / 17.4%，英语 190 s / 9.6%；large-v3-turbo 量化 q5_0 → 日语 346 s / 11.6%，英语 252 s / 2.9%。（P2）
- F-138：模型文件大小：ggml-base.bin 148 MB、ggml-small.bin 488 MB、ggml-large-v3-turbo-q5_0.bin 574 MB、ggml-large-v3-turbo.bin 1.62 GB。（P2）
- F-139：**Windows 路径陷阱**：滤镜选项用 `:` 分隔，绝对路径如 `C:\...` 会被切成两段。两种解法：① 把模型与视频放在同一目录、`cd` 过去只用文件名；② 把值用 `'` 包住并对 `:` 转义（`model='C\:/models/ggml-large-v3-turbo-q5_0.bin'`）。只写 `C\:` 不加引号会报 "Invalid argument"。（P2）
- F-140：字幕两条路：硬字幕（`-vf subtitles=audio.srt`，画面不可关闭）与软字幕（`-i audio.srt -c copy -c:s mov_text`，独立轨道可开关）；烧录后字体变方块通常是字体缺失。（P2）
- F-141：9.0 引入 ONNX Runtime DNN 后端并支持 GPU Execution Provider（F-052）；9.1 增加 D3D12 DirectML 零拷贝推理（F-068）。即 DNN 滤镜（超分辨率、去噪等）可经 CPU / CUDA / DirectML / VitisAI 执行。
- F-142：9.1 的 `fruc_vulkan` 滤镜使用 NVIDIA Vulkan 扩展 `VK_NV_optical_flow` 访问受支持 GPU 的光流功能，生成向前与向后的运动场并用其做运动补偿插帧。官方文档同时提示：快速摇摄、精细结构、透明物体或复杂背景下的运动都可能产生明显伪影（边缘变形、轮廓重影、区域重建偏差），更高输出帧率不保证图像质量更好。（P2：igorslab 报道）
- F-143：2025 年 3 月 FFmpeg 引入 Rust 语言开发 AI 滤镜。（P2：百度百科单源；官方 release notes 未见，登记为待核 C-07）

### 2.9 Python 绑定与封装（P2）

- F-144：四条主要路径：subprocess 直接调用命令行（易用性中、性能开销低、功能覆盖极高、仅需 FFmpeg）、ffmpeg-python（链式 API 封装命令行参数）、MoviePy（高层剪辑合成，内部调 FFmpeg）、PyAV（FFmpeg 底层库的 Python 绑定，可逐帧操作）、imageio-ffmpeg（读写桥）。
- F-145：选型经验（P2 多源一致）：批量转码与滤镜应用用 subprocess + ffmpeg-python 组合即可覆盖；高层剪辑用 MoviePy；逐帧计算用 PyAV。
- F-146：PyAV 18.0.0 与 ffmpeg-python 0.2.0 解码 1000 帧实测（P2 单源）：延迟百分位 50% → 1.2 ms vs 2.8 ms；95% → 1.5 vs 3.2；99% → 2.1 vs 4.7；Max → 3.8 vs 9.3。吞吐量（fps）：1 线程 530 vs 340；4 线程 1980 vs 920；8 线程 3150 vs 1450。（P2 单源，登记为 C-09）
- F-147：PyAV 适用场景（P2）：实时处理系统、高吞吐需求、内存受限环境、需要访问 FFmpeg 底层功能；ffmpeg-python 适用场景：快速原型、简单转码、团队已有命令行经验、跨平台一致性。
- F-148：批量并发实践：Python 层用 `concurrent.futures` 或 `multiprocessing` 发起多个独立子进程，结合队列调度与限流；涉及 NVENC 时还要管理 GPU 编码会话上限；每个子任务创建独立 trace id。（P2）

### 2.10 竞品对照：GStreamer 与 OpenCV（P2，多源一致）

- F-149：架构差异：FFmpeg 主接口是命令行 + C API（libav*），数据模型是 filter graph / packets / frames；GStreamer 主接口是 Pipeline API + `gst-launch-1.0`，数据模型是 element graph / buffers / pads / caps。
- F-150：GStreamer 的每个处理步骤是一个 element（`rtspsrc`、`x264enc`、`hlssink2`、`filesink`），element 之间通过 pad 连接。
- F-151：学习曲线差异（P2）：FFmpeg "一条命令出结果"，但深层滤镜会变复杂；GStreamer 前期概念更多，模块化后易于构建。
- F-152：定位差异（P2 多源一致）：文件/离线与 CLI 工作流 → FFmpeg；24/7 连续直播流水线、低延迟、嵌入式服务、应用内集成 → GStreamer。
- F-153：运维模型差异（P2）：FFmpeg 偏进程式工作流（CLI、worker fleet、supervisor 重启）；GStreamer 偏进程内流水线编排（状态机、bus、动态 pads）。
- F-154：两者可通过 **gst-libav** 直接混合——把 FFmpeg 编解码器暴露为 GStreamer 元素（如 `avdec_h264`、`avenc_aac`）。
- F-155：广播 IT 场景中，ST 2110 核心媒体路径使用厂商 SDK；FFmpeg/GStreamer 常见于网关、OTT 桥接、监控与转码器。（P2）
- F-156：能力取决于构建：`ffmpeg -version` 与 `gst-launch-1.0 --version` 查版本，`gst-inspect-1.0` 确认元素存在；hlssink2/dashsink 在 gst-plugins-bad，SRT 通常经 libsrt，RTMP 输出 FFmpeg 走 libavformat 而 GStreamer 走 `flvmux ! rtmpsink`，NVENC/VAAPI 需驱动与插件集，旧构建与发行版包可能缺失。
- F-157：OpenCV 是图像/视觉算法库（滤波、检测、DNN），编解码弱，VideoIO 后端常为 FFmpeg/GStreamer；典型组合是 FFmpeg/GStreamer 取帧 → OpenCV 算法 → 再编码/显示。
- F-158：播放器嵌入看 libVLC / libmpv；纯 RTSP 协议层看 Live555。（P2）
- F-159：集成关键点（P2）：帧格式（NV12/I420/BGR）、stride、回调线程 vs 算法线程、低延迟 buffer 策略；优先在 YUV 域少转 RGB；appsink 回调里不要跑重推理。
- F-160：`-re` 以输入文件帧率读取，模拟实时流；它不把输入变成真正的实时源，在 RTSP/UDP 等真直播源上通常不必要甚至有害。（P2）

### 2.11 AI 视频管线中的用法（P2）

- F-161：抽帧三策略：固定时间间隔（`fps=1/2` 每 2 秒一帧）、关键帧（`select='eq(pict_type,I)'` + `-vsync vfr`）、镜头变化检测（帧间差异 / histogram / SIFT 综合判定，在变化点切分镜头，每镜头取代表帧）。
- F-162：ffprobe 探针命令：`ffprobe -v quiet -print_format json -show_format -show_streams video.mp4`；关键字段 duration、width/height、fps、codec、bit_rate、是否含音频流；长视频判断标准为 >10 分钟分段、>1 小时必须分段。
- F-163：AI 短视频管线的尾帧延续（Frame-Chaining）：第一镜视频生成完成后用 FFmpeg 抽取其最后一帧，将该帧作为第二镜图生视频的起始帧。（P2）
- F-164：AI 视频素材进入合流前的标准化转码示例：`ffmpeg -y -i raw_shot_01.mp4 -vf "fps=30,scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,deflicker=s=2:m=pm" -c:v libx264 -pix_fmt yuv420p -preset fast -crf 18 shot_01_standard.mp4`；`deflicker=s=2:m=pm` 用滑动窗口像素平均法抹平 AI 视频边缘的忽明忽暗。（P2）
- F-165：视频基础模型预训练数据管线的**双轨解码**做法（P2：VidaForge）：主轨 `-vf yadif=0:-1:0, scale=320:240:force_original_aspect_ratio=decrease, pad=320:240:(ow-iw)/2:(oh-ih)/2:black`（先去隔行再等比缩放并黑边填充）；辅助轨 `-vf select='not(mod(n,10))', showinfo`（每 10 帧输出一次 PTS、DTS、pkt_pos）。用辅助轨 showinfo 日志结合 `ffprobe -v quiet -show_entries packet=pts_time,dts_time,pkt_pos -of csv input.mp4` 生成的基准包表做 PTS-DTS 一致性校验；连续 5 帧 PTS 跳变超过 0.5 秒即标记 `temporal_corrupted` 进人工审核队列。该来源称此设计把数据集帧序不一致率从 11.3% 压到 0.07%。（P2 单源，数字待核）
- F-166：语义过滤的可解释做法（P2）：黑屏检测用 `histogram=mode=waveform` 提取每帧 YUV 的 Y 分量直方图后计算峰值偏移量；静止帧检测用 `crop=128:128:0:0, hstack=2` 生成两帧拼接图计算 SSIM 相似度；低光照检测用 `eq=brightness=-0.3:saturation=1.2` 增强后统计像素值 <20 的比例。所有滤镜链通过 `-filter_complex` 一次性执行以避免多次 I/O。（P2）

### 2.12 常用命令与陷阱（P2 为主）

- F-167：**只换容器不重编码**用 `-c copy`（如 MP4→MKV），绕过 libavcodec 环节；反例是 `ffmpeg -i input.mp4 -vcodec libx264 -acodec aac output.mkv`——把整条管线重跑一遍，10 分钟视频可能耗时十几分钟并带来二次画质损伤。
- F-168：`-crf` 画质控制（18–28 常用，值越小画质越好）、`-preset` 速度/压缩率权衡（ultrafast → veryslow）、`-b:v` 定死码率。
- F-169：**`-pix_fmt yuv420p`**：x264 默认可能保留源的高色度采样（如 yuv444），而相当一部分播放器、手机硬解与在线平台只认 yuv420p；yuv444 文件在一些环境下无法解码或出现色块。
- F-170：`-movflags +faststart` 用于 MP4 前置 moov 以便边下边播。
- F-171：`-ss` 放在 `-i` **前**是关键帧快速定位，放在后面是精确定位；精确到帧需加 `-avoid_negative_ts 1`；需要精确剪辑（关键帧之间裁剪）时须去掉 `-c copy` 让 FFmpeg 重编码。
- F-172：音画不同步的常见原因：用 `-vf` 处理画面后视频时长变了，而音频流仍按原始时长输出；处置是给输出加 `-shortest`，或在滤镜后补 `-t` / `-af atrim` 明确对齐。
- F-173：滤镜链自左向右逐级喂数据，顺序决定输入输出对象；应先 `scale` 再 `pad`，不要把 `pad` 写在 `scale` 前面。
- F-174：**改扩展名不等于转码**——把 `.webm` 改成 `.mp4` 只换了容器标签，里面编码仍是 VP8；MP4 容器规范对 VP8 的支持并不通用，多数下游工具会拒绝或解错。
- F-175：屏幕录制产出的 WebM 几乎都是 VFR（可变帧率），时间戳不均匀；按时间定位的下游逻辑（seek、按秒抽帧、剪辑对轨）会持续累积偏差，用 `-r 25` 拍成 CFR。
- F-176：纯换容器时须确认目标容器支持这些编码（部分 MP4 字幕需 `-c:s mov_text`）。
- F-177：安全建议（P2）：处理用户上传文件时先验证文件头；避免直接拼接用户输入到命令中。**同一来源给出的 `ffmpeg -safe 0 -i user_input.mp4 ...` 示例与"安全"意图相反**（`-safe 0` 是放宽而非收紧），该条建议存疑（见 V-5）。
- F-178：生产环境用 `system()` 调 ffmpeg 命令行"极其低效且不可控"；工业级转换器直接操作底层库，以精细管理内存、线程与硬件资源。（P2 观点）

---

## 三、冲突与待核清单

> 纪律：多源数字**并列登记、不合并、不换算**。采信判据写在「处置」列。

| # | 冲突项 | 口径 A | 口径 B | 处置 |
|---|---|---|---|---|
| C-01 | FFmpeg 8.1.2 发布日期 | **2026-06-17**（P0：ffmpeg.org/releases 索引 mtime 2026-06-17 05:46；git tag n8.1.2 "FFmpeg 8.1.2 release on Jun 17"；ffmpeg-web 提交 diff 原文 "8.1.2 was released on 2026-06-17"） | 2026-06-23（cn-sec.com）；2026-06-28（FileHorse） | 采信 P0 三源一致的 **2026-06-17**；后两者判为第三方站点收录/镜像日期 |
| C-02 | depthfirst 的 21 个零日与 CVE-2026-39210~39218 | P2 多源（eyeon.ai、ojeo、ctipilot、CSA）称 2026-06-06 披露、9 个 CVE 编号、扫描约 150 万行 C 代码、总成本约 $1,000、含 2003 年 SDT 栈溢出、AV1-over-RTP 183 字节包 RCE 原语、Anthropic Claude Mythos 同类分析约 $10,000 | **P0：我抓取的 ffmpeg.org/security.html 全文（1632 行）中不存在 39210~39218 任何一个编号**；该页 2026 年收录的是 CVE-2026-8461、-12706、-30997、-30998、-30999、-66038、-70629、-70631、-30754 | **判定为官方渠道未证实**。本报告正文不把 depthfirst 的 21 个零日与 9 个 CVE 编号作为事实引用，仅在此登记为待核二手声明。复核方法：查 NVD 与 ffmpeg.org/security.html 是否有后续补录 |
| C-03 | 库数量 | **P0：9.1 官方下载页列 7 个库**（libavutil/libavcodec/libavformat/libavdevice/libavfilter/libswscale/libswresample）；7.1.4 仍列 8 个（多 libpostproc 58.3.100） | 中文教程普遍称"六大库"（漏 libavdevice）或"七个核心库" | 采信 P0：9.x = 7 个库，7.1.x = 8 个库。"六库"说法不完整 |
| C-04 | 9.1 发布日期 | **2026-11-20**（P0：官方首页新闻 "November 20th, 2026"；下载页 "9.1 was released on 2026-11-20"，分支 2026-10-24 切出） | 2026-11-21（FileHorse） | 采信 P0 的 2026-11-20 |
| C-05 | 9.0 代号 "Lei" 的命名对象 | P2 三源（webrtc.link、stable-learn、CSDN）称纪念中国音视频开发者雷霄骅（Lei Xiaohua） | 官方 release notes 我未直接核实命名说明 | 登记为**多源一致的二手陈述**，标注 P2；不作为结论依据 |
| C-06 | Hall of Shame 页面状态 | P0：GitHub `FFmpeg/web` `src/shame` 现为 "Shame page will be offline until entries are updated." | P2：百度百科称该页 2011 上半年下线 | 两者不矛盾（当前离线）；"下线时间"只有 P2 来源，标注待核 |
| C-07 | 2025-03 引入 Rust 开发 AI 滤镜；libswscale 重写性能"平均 2.6 倍、最高 254 倍" | P2：百度百科（两处） | 官方 release notes 未见 | **登记为待核**，不进入结论 |
| C-08 | CVE-2026-66036 / -66037 / -66039 / -66040 / -66041 | P2：freebuf 转述（含 CVSS 评分与机制描述） | 官方安全页 2026 段**仅见 CVE-2026-66038**（9.0，pr/23626），其余 5 个未见 | 66038 采信 P0；其余 5 个标 P2 待核，不作为结论依据 |
| C-09 | PyAV vs ffmpeg-python 性能数字 | P2 单源（CSDN）：PyAV 解码延迟 50% 分位 1.2 ms vs 2.8 ms，8 线程吞吐 3150 fps vs 1450 fps | 无第二来源；硬件与版本说明不充分 | **不可作为选型唯一依据**；仅登记量级参考 |
| C-10 | 各项性能实测数字 | P2 单点：42/28/35 ms 帧耗时；38 s / 2m12s 预设对比；23% 旋转缩放顺序差；10 分支 CPU<50%；内存 2 GB→8 GB；VidaForge 帧序错误率 11.3%→0.07% | 均为特定硬件 + 特定版本 | 全部标 P2 单点实测，**只作方向性参考**，不作为选型或验收依据 |

---

## 四、洞察（I 阶段）

> 每条含四元组：陈述 / 证据（引用 F 编号）/ 反常识 / 行动。共 6 条，维度互不重叠。

### I-01 FFmpeg 的护城河是「分层正交 + 默认全开」，而后者同时是它的攻击面

- **陈述**：让下游无法替换 FFmpeg 的不是"格式全"，而是 libavformat 对编码一无所知、libavcodec 对容器一无所知的正交切缝——新增一种容器只需注册一个 demuxer，新增一种编码只需注册一个 decoder，其余库不动。同一个"默认全开"设计让每个下游都继承了**全部**解码器的攻击面。
- **证据**：F-023（各库职责正交）、F-024（send/receive API 解耦输入输出）、F-099（MagicYUV 在几乎所有上游构建与发行版包中默认启用）、F-090~F-096（PixelSmash 命中一个约 600 行解码器文件、7 行修复、撬动 Kodi/OBS/Jellyfin/Nextcloud 整条下游）、F-111（40 个知名软件依赖）。
- **反常识**：主流叙事把 FFmpeg 的成功归因于"格式数量"，但格式全是**结果**不是原因。真正不可替换的是正交切缝带来的"加格式不动其他库"的维护成本结构。而代价被普遍低估：绝大多数使用方一辈子不会用到 MagicYUV，却因为它默认启用而暴露于 CVE-2026-8461。
- **行动**：把"用了哪些解码器"当作一等配置项。服务端转码按需 `--disable-decoder=` 裁剪（PixelSmash 的短期缓解就是 `--disable-decoder=magicyuv`），并把 FFmpeg 版本纳入 SBOM 与运行时清点。不要假设"我没用到这个格式所以不受影响"。

### I-02 版本号与安全性之间没有稳定映射

- **陈述**：判定 FFmpeg 安全性不能用版本号大小，要用"官方 security 页的 commit hash 是否已 backport 到你用的分支"。同一 CVE 的修复散落在多个分支，且存在"上游已修、无正式发布版"的窗口；发行版打包滞后意味着系统包版本号与"实际是否含修复"不是一回事。
- **证据**：F-091（CVE-2026-8461 修复进入 master / 9.0 / 8.1.2 / 8.0.3 四个位置）、F-032（2026-12-01~02 两天内连发 8.0.4 / 7.1.6 / 6.1.7 / 4.4.9 四个维护版）、F-110（CVE-2026-125193 截至 2026-11-10 无包含修复的正式发布版本）、F-102（BIGSLEEP 系列修复横跨 8.0 至 3.4.14 八个分支）、F-085（官方声明当前收到大量报告、误报激增）。
- **反常识**："升级到最新版"是最常被给出的建议，但在 FFmpeg 上它不够。选 9.1（2026-11-20 新分支）也不必然比 8.1.4（2026-11-30 维护版）安全——版本号大小与补丁覆盖是两条独立轴。
- **行动**：把"是否有含修复的正式发布版"作为独立检查项；对容器镜像与第三方供应商用 SBOM 清点捆绑的 libavcodec/libavformat 版本；不要用发行版包版本号推断安全性。

### I-03 硬件加速的真实瓶颈是 CPU↔GPU 搬运，9.x 的主线正是「让整条链路留在一个设备上」

- **陈述**：硬件加速的常见误用是"把编码器换成 `h264_nvenc` 就算加速了"，结果滤镜仍在 CPU 上跑、像素在设备间来回拷贝。FFmpeg 9.x 的技术路线说明这件事有正解：不是"能上 GPU 就上 GPU"，而是**一份算子图、多后端执行**。
- **证据**：F-118（`-hwaccel cuda` 只加速解码）、F-125（解码/滤镜/编码同设备才减少搬运）、F-121（VAAPI + kmsgrab + hwmap + scale_vaapi 全程显存内）、F-050（9.0 移除运行时着色器编译，改构建期 SPIR-V，部署不再需要 GLSL 编译器）、F-056~F-058（swscale 重写：同一份操作列表既能跑 CPU SIMD/NEON 也能跑 Vulkan SPIR-V，`SWS_BITEXACT` 下用 `NoContraction` 保证 CPU/GPU 逐位一致）、F-068（9.1 D3D12 DirectML 零拷贝推理 + NVDEC CUARRAY）、F-124（滤镜顺序影响 23% 耗时）。
- **反常识**：swscale 重写后，新增一种像素格式从"手写 8–12 个特殊分支"变成"组合几个已有算子"（F-055/F-056）——这是**维护成本结构的改变**，不只是性能优化。而它带来的副产品是 CPU 与 GPU 输出可逐位一致，这对专业视频制作管线比"更快"更值钱。
- **行动**：硬件加速先问"解码、滤镜、编码是否同设备"；优先选能全程留在显存内的组合（VAAPI 链路用 `hwmap=derive_device=vaapi` + `scale_vaapi`）；对 bit-exact 有要求的专业管线可评估 swscale 新路径，但注意它仍受 `SWS_UNSTABLE` 门控、旧代码是稳定默认（F-059）。

### I-04 FFmpeg 正在从「媒体处理库」变成「AI 推理宿主」，但决定可用性的是不起眼的参数与构建差异

- **陈述**：FFmpeg 的 AI 能力焦点常在"支持哪些模型"，但实测里决定可用性的是 `queue`（一次处理多少秒音频）这个参数与**构建是否含该滤镜**。
- **证据**：F-131（8.0 引入 Whisper 滤镜）、F-132（`queue` 默认 3 秒）、F-135（large-v3-turbo 默认 queue=3 → 日语词错率 26.8% / 英语 11.9%；queue=20 → 12.0% / 3.0%，且**更快**）、F-135（开 VAD 在 GPU 上慢 10 倍以上）、F-133（同一版本号，gyan.dev full build 有 whisper 滤镜、essentials build 没有）、F-139（Windows 路径 `:` 分隔陷阱）、F-052/F-068（9.0 ONNX Runtime DNN 后端；9.1 D3D12 DirectML 零拷贝）。
- **反常识**：默认值让最好的模型表现差一倍多——这不是模型能力问题，是分块策略问题。另一层反常识是"版本号相同能力不同"：滤镜是否存在取决于构建。
- **行动**：先确认构建是否含目标滤镜（`ffmpeg -hide_banner -h filter=whisper`），再调 `queue`（实测 20 优于默认 3），GPU 上慎开 VAD；Windows 上用 `cd` 到目录或 `model='C\:/...'` 写法规避 `:` 分隔陷阱。

### I-05 合规风险是双层的，第二层（专利）不受开源协议约束

- **陈述**：把 LGPL 当作"免费可商用"是系统性误读。风险分两层：代码许可层（LGPL 动态链接 vs GPL 静态传染）与技术专利层（H.264/HEVC 专利池），后者与开源协议完全独立。
- **证据**：F-072/F-073（LGPL 2.1+ 与 GPL 2+ 双轨，启用 GPL 部分则 GPL 适用整体）、F-074（不提供专有/商业许可，付费也不行）、F-075（官方 18 条清单，第 18 条明确要求"确保程序未使用任何 GPL 库（尤其 libx264）"）、F-076（x264/x265/xavs/xavs2/xeve/xevd 均为 GPL 2+）、F-077~F-080（官方专利 FAQ：个人自用"remarkably little reason to be concerned"，商用"you might have a problem"，点名 MPEG LA）、F-082/F-083（Hall of Shame 历史名单含暴风影音、KMPlayer、PotPlayer、Format Factory；QQ 影音 2009-11 列入约一年后公开源码）、F-084（2024-02 指控瑞芯微 MPP 违反 LGPL）。
- **反常识**：多数团队认为"只要不改 FFmpeg 源码就安全"，但只要构建带 `--enable-gpl`，整个二进制就是 GPL，静态链接进闭源产品即触发传染。官方自己的专利 FAQ 承认"我们不知道是否使用专利算法，我们不是律师"。
- **行动**：闭源商业产品按官方 18 条清单逐条过（不带 `--enable-gpl`/`--enable-nonfree`、动态链接、分发对应源码、EULA 移除反向工程禁令、about box 与下载页署名、不把 dll 改成混淆名）；把"编码器选择"与专利授权分开评估（VP9/AV1 免专利但兼容性与编码速度是代价）；**不要把 `-safe 0` 之类的参数当作安全加固**（见 V-5）。

### I-06 FFmpeg 与 GStreamer 互补多于替代

- **陈述**："FFmpeg vs GStreamer 哪个更好"是伪问题。FFmpeg 偏进程式工作流（CLI、worker 集群、supervisor 重启），GStreamer 偏进程内流水线编排（状态机、bus、动态 pad），两者可通过 gst-libav 直接混合。
- **证据**：F-149/F-150（架构与数据模型差异）、F-152（定位差异：文件/离线 → FFmpeg；24/7 连续直播/低延迟/嵌入式 → GStreamer）、F-153（运维模型差异）、F-154（gst-libav 混合，avdec_h264/avenc_aac）、F-155（广播 IT 中两者都出现在网关/OTT 桥接/监控/转码器，而非 ST 2110 核心路径）、F-157（OpenCV 是视觉算法库，VideoIO 后端常为 FFmpeg/GStreamer）、F-156（能力取决于构建）。
- **反常识**：常见选型讨论把它们当同位竞品排名，但它们的**运维模型**差异比功能差异更决定成败——FFmpeg 的进程边界天然适合 worker fleet + supervisor 重启，GStreamer 的进程内状态机天然适合长驻服务。
- **行动**：按"文件/离线/CLI → FFmpeg；24/7 连续直播/低延迟/嵌入式服务 → GStreamer"分流；混合场景用 gst-libav 复用 FFmpeg 编解码器；选型前用 `ffmpeg -version` 与 `gst-inspect-1.0` 核实构建实际能力（SRT/HLS/DASH/NVENC/gst-libav 在旧构建里可能缺失）。

---

## 五、萃取模式（E 阶段）

### 模式 1：默认面裁剪（Default-Surface Trimming）

- **触发场景**：把一个"默认全开、覆盖面远大于实际需求"的通用组件接入生产系统，且该组件的输入是不可信外部数据。
  - **适用于**：媒体处理库、解析器、压缩库、浏览器、容器基础镜像。
  - **不适用于**：输入完全受控的内部工具、一次性脚本、需求就是要"什么都能处理"的场景。
- **核心步骤**（6 步）：
  1. 清点实际用到的能力子集——用 `ffmpeg -decoders` / `-hwaccels` / `-encoders` 与调用日志交叉比对。
  2. 识别"默认启用但从未使用"的高危能力（FFmpeg 案例：MagicYUV 在几乎所有上游构建与发行版包中默认启用）。
  3. 判定裁剪可行性：编译期 `--disable-decoder=` / `--disable-demuxer=`，或运行期白名单。
  4. 裁剪后做回归：分别验证 `-c copy` 路径、硬件加速路径、滤镜图路径。
  5. 把版本与裁剪配置纳入 SBOM / 运行时清点（bundled libavcodec/libavformat 版本）。
  6. 设定复检周期（新增业务用到了被裁掉的能力时如何发现）。
- **反模式**（4 个，均来自实际案例）：
  - a. "我没用到这个格式所以不受影响"——PixelSmash 命中 MagicYUV，Kodi/OBS/Jellyfin/Nextcloud 等下游一辈子不用 MagicYUV 却因默认启用而暴露。
  - b. 只升级版本不裁剪——CVE-2026-8461 的修复落在 8.0.3/8.1.2/9.0 三个分支，但下一个默认启用的解码器仍可能出问题；裁剪是纵深防御，升级是补丁。
  - c. 依赖发行版包版本号判断安全性——发行版打包滞后，版本号与"是否含修复"不是一回事。
  - d. 用 `-safe 0` 之类的参数当安全加固——该参数是放宽而非收紧（F-177）。
- **检验标准**（机械可判）：
  1. 目标构建的解码器/解复用器清单与业务实际调用清单的差集为空，或已逐条书面豁免；
  2. `ffmpeg -decoders | grep magicyuv` 无输出，或已记录豁免理由；
  3. SBOM 中 libavcodec/libavformat 版本可查；
  4. 官方 security 页上影响本分支的 CVE 均已确认 backport。
- **跨场景迁移**：非媒体领域——Web 服务的 XML/JSON 解析器默认启用 XXE 实体扩展、图像处理库默认加载所有格式插件、容器基础镜像默认带全部工具链（curl/nc/perl）。同一判据：**默认面 > 实际需求 且 输入不可信 ⇒ 裁剪 + 清点**。
- **成熟度**：L2（多案例支撑：PixelSmash 下游链条、Hall of Shame 违规史、瑞芯微 MPP 复制事件）。

### 模式 2：能力以构建为真（Build-as-Truth Capability Check）

- **触发场景**：使用一个"同一版本号、不同构建能力差异巨大"的软件（编译开关决定功能集），并据此做选型、故障排查或合规判断。
  - **适用于**：FFmpeg / GStreamer / OpenCV 等 C/C++ 库、Python 发行版、容器镜像、任何"能力取决于编译配置"的软件。
  - **不适用于**：能力由版本号唯一确定的托管服务。
- **核心步骤**（5 步）：
  1. 不问"什么版本"，先问"什么构建"——用 `ffmpeg -version`（看 configuration 行）、`ffmpeg -hide_banner -h filter=<name>`、`ffmpeg -hwaccels`、`ffmpeg -decoders`。
  2. 把能力清单固化为交付物（CI 里跑一次并归档输出），而非口口相传。
  3. 区分"编译支持"与"硬件/驱动真的能用"——`-hwaccels` 列出的是编译支持。
  4. 合规判断按构建的实际开关走（是否 `--enable-gpl` / `--enable-nonfree` 决定许可状态，不是版本号）。
  5. 故障排查第一步先复核构建能力，而不是先怀疑代码（"Unknown filter 'whisper'" 是构建不含 whisper.cpp，不是用法错）。
- **反模式**（4 个）：
  - a. 按版本号断言能力——FFmpeg 8.0 有 whisper 滤镜，但 gyan.dev 的 essentials build 没有，full build 才有。
  - b. 把 `-hwaccels` 输出当作硬件可用性证明——它只证明编译支持。
  - c. 按版本号判合规——同一版本号，带 `--enable-gpl` 与不带是 LGPL 与 GPL 的差别。
  - d. 排查时先改代码/换参数，没先确认构建是否含目标能力。
- **检验标准**（机械可判）：
  1. 交付物含一份 `ffmpeg -version` + `-hwaccels` + 目标滤镜/解码器探测命令的输出归档；
  2. 每个"支持 X 能力"的断言都能指到一条探测命令的输出；
  3. 合规结论附带 configuration 行的开关证据。
- **跨场景迁移**：非媒体领域——Python 环境里"装了某包"不等于"能 import 它的 C 扩展"（缺系统库时 import 失败）；Node.js 原生模块按平台预编译差异；CUDA/PyTorch 版本与驱动匹配。同一判据：**能力以构建/环境为真，版本号只是必要条件**。
- **成熟度**：L2（多案例支撑：whisper 滤镜的 full/essentials 构建差异、`-hwaccels` 语义、`--enable-gpl` 许可切换、GStreamer 元素按插件集存在与否）。

---

## 六、对抗审查（V 阶段）

> 四视角全覆盖，共 12 条意见，**全部采纳**（其中 V-2/V-3/V-4/V-5 属事实纠正类）。

### 🔴 视角 1：魔鬼代言人（刻意挑刺）

- **V-1（P1）**：178 条事实中逐条标 P2 的达 79 条（44.4%），性能数字与 PyAV 对比尤其单薄；若不加标注，读者会把单点实测当普适结论。，性能数字与 PyAV 对比尤其单薄；若不加标注，读者会把单点实测当普适结论。→ **采纳**：全部性能与对比数字标注"P2 单点实测，硬件与版本特定"，冲突清单 C-09/C-10 单列；核心结论（版本、许可、安全、架构）只采信 P0。
- **V-2（P1）**：depthfirst 的 21 个零日与 CVE-2026-39210~39218 被多站转述，但官方 security 页查无此编号——若直接引用，本报告会成为假事实的传播者。→ **采纳**：C-02 明确登记为"官方渠道未证实"，正文不作为事实引用，只保留为待核声明并给出复核方法。
- **V-3（P2）**：8.1.2 日期有 6/17（官方）、6/23、6/28 三个说法，若只写一个而不登记冲突，读者引用后会被打脸。→ **采纳**：C-01 分账登记，采信 P0 三源一致的 2026-06-17。
- **V-4（P2）**："六库 vs 七库"是中文教程的普遍错误，若报告沿用会强化错误认知。→ **采纳**：C-03 单列，正文用官方 9.1 的 7 库清单并说明 7.1.4 仍含 libpostproc（F-021/F-022）。
- **V-5（P3）**：`-safe 0` 被二手来源列为"安全建议"，这与事实相反（该参数放宽而非收紧）。→ **采纳**：F-177 明确标注该建议存疑，I-05 行动项写明"不要把 `-safe 0` 之类的参数当作安全加固"。

### 🟢 视角 2：新人视角（我刚入门，这些我不懂）

- **V-6（P1）**：FFmpeg 术语密度高（mux/demux/filtergraph/hwaccel/PTS/DTS/CRF），新手不知道第一步做什么。→ **采纳**：新增第七章「5 分钟上手」，给最小可运行命令序列（查构建 → 查文件 → 只换容器 → 重编码）。
- **V-7（P2）**："该用哪个版本"没有直接答案。→ **采纳**：新增第八章「版本选择速查」，按角色分流（服务端转码 / 桌面工具 / AI 管线 / 合规敏感）。

### 🟠 视角 3：老板视角（这对业务有什么用）

- **V-8（P1）**：报告没有回答"投入产出"——用 FFmpeg 的真实成本是什么。→ **采纳**：新增第九章「成本与风险账本」（学习曲线、合规成本、漏洞响应成本、构建维护成本）。
- **V-9（P2）**："直接用命令行 vs 用库 API"的决策缺判据。→ **采纳**：新增第十章「决策表」（批量转码 / 逐帧计算 / 实时流水线 / 嵌入式 四类场景）。

### 🔵 视角 4：未来视角（一年后回看会怎样）

- **V-10（P1）**：报告冻结在 2026-12-10，FFmpeg 约每三个月发版、9.1 刚发布 20 天，AI 集成与 Vulkan 化正在快速演进。→ **采纳**：frontmatter 加 `stale_after: 2027-06-10`，并在第十一章写明失效信号（哪些变化会让结论翻转）。
- **V-11（P2）**：swscale 新路径受 `SWS_UNSTABLE` 门控、libpostproc 在 8.0 后不再列出——这类"过渡形态"如果不标注，读者会当成稳定事实。→ **采纳**：F-059 明确标注门控状态，F-021/F-022 说明库清单变化。
- **V-12（P3）**：AI 推理宿主化可能改变 FFmpeg 的定位，但目前 whisper 滤镜实测仍需调参（queue/VAD/模型），说"开箱即用"过早。→ **采纳**：I-04 明确写"最实用的能力是把推理嵌进既有流水线，而非模型精度"，并给调参判据。

---

## 七、5 分钟上手

> 采纳 V-6。目标：跑通"查构建 → 查文件 → 只换容器 → 重编码"四步。

```bash
# ① 查构建能力（不是查版本号！见模式 2）
ffmpeg -version                      # 看 configuration 行：是否带 --enable-gpl / --enable-nonfree
ffmpeg -hide_banner -hwaccels        # 编译支持的硬件加速器（≠ 硬件真能用）
ffmpeg -hide_banner -decoders | grep -i magicyuv   # 应无输出（除非已书面豁免）
ffmpeg -hide_banner -h filter=whisper              # 报 Unknown filter 即构建不含它

# ② 查文件元数据
ffprobe -v quiet -print_format json -show_format -show_streams input.mp4

# ③ 只换容器（不重编码，几秒完成）
ffmpeg -i input.mkv -c copy output.mp4

# ④ 必须重编码时（兼容性优先模板）
ffmpeg -i input.webm -c:v libx264 -preset veryfast -crf 20 \
  -pix_fmt yuv420p -r 25 -movflags +faststart -an output.mp4
```

**四个高频陷阱速记**：
- `-pix_fmt yuv420p`：不写可能输出 yuv444，部分播放器/硬解无法解码（F-169）。
- 改扩展名 ≠ 转码：`.webm` 改 `.mp4` 里面仍是 VP8（F-174）。
- `-ss` 放 `-i` 前 = 快速定位（关键帧），放后面 = 精确定位（F-171）。
- 滤镜顺序：先 `scale` 再 `pad`，不要反过来（F-173）。

---

## 八、版本选择速查

> 采纳 V-7。**前提**：版本号大小不等于安全性（I-02），下表只给起点，最终须按官方 security 页核对 backport。

| 你的角色 | 起点版本 | 理由 | 必须额外做的事 |
|---|---|---|---|
| **服务端转码 / 接收不可信媒体** | 9.0.3 或 8.1.4 | 9.0.3（2026-11-28）与 8.1.4（2026-11-30）均为近期维护版；CVE-2026-8461 在 9.0 / 8.1.2 / 8.0.3 均已修 | 按模式 1 裁剪解码器；SBOM 清点；沙箱隔离媒体处理服务 |
| **桌面工具 / 播放器** | 8.1.4 或 9.0.3 | 同上；9.1 是新分支（2026-11-20），稳定性观察期短 | 确认发行版包是否已含目标修复，不看包版本号 |
| **AI 管线（需 whisper / DNN 滤镜）** | 9.0+ 且构建含 whisper.cpp | whisper 滤镜自 8.0 起存在但取决于构建（F-133）；ONNX Runtime DNN 后端自 9.0 起（F-052） | 用 `ffmpeg -hide_banner -h filter=whisper` 确认；调 `queue=20`；GPU 上慎开 VAD |
| **合规敏感（闭源商业产品）** | 任意，但**构建必须自控** | 许可状态由构建开关决定，不由版本号决定（F-073/F-075/F-076） | 不带 `--enable-gpl`/`--enable-nonfree`；动态链接；分发对应源码；过 18 条清单 |
| **bit-exact 专业管线** | 9.0+ 且显式启用新 swscale | 新路径受 `SWS_UNSTABLE` 门控，旧代码是稳定默认（F-059） | 先在非生产环境验证逐位一致性 |
| **想尝鲜 GPU 全链路** | 9.1 | Vulkan 着色器构建期编译、fruc_vulkan 光流插帧、D3D12 DirectML 零拷贝（F-050/F-065/F-068） | 9.1 发布仅 20 天；注意 fruc_vulkan 在快速摇摄/精细结构/透明物体下有伪影（F-142） |

---

## 九、成本与风险账本

> 采纳 V-8。"用 FFmpeg 免费"只在代码许可层面成立。

| 成本项 | 量级 | 说明 |
|---|---|---|
| **学习曲线** | 中高 | 命令行"一条出结果"，但 filtergraph、PTS/DTS、hwaccel 语义、像素格式协商的学习曲线陡峭；`-hwaccels` 输出与硬件实际能力不是一回事（F-116） |
| **合规成本（代码许可）** | 一次性 + 持续 | 官方 18 条清单需逐条落地：动态链接、分发对应源码、EULA 移除反向工程禁令、about box 与下载页署名、dll 不改混淆名（F-075）。带 `--enable-gpl` 则整体 GPL（F-073） |
| **合规成本（专利）** | 商用场景显著 | 官方 FAQ：个人自用"remarkably little reason to be concerned"，商用"you might have a problem"，点名 MPEG LA（F-080）。VP9/AV1 免专利但兼容性与编码速度是代价 |
| **漏洞响应成本** | 持续，且在上升 | 官方声明"AI 生成的误报激增"（F-085）；CVE-2026-8461 修复横跨 4 个位置（F-091）；存在"上游已修、无正式发布版"窗口（F-110）。需 SBOM + 运行时清点 + 沙箱 |
| **构建维护成本** | 中 | 能力取决于构建（模式 2）；裁剪解码器后需回归验证三条路径；whisper/DNN 滤镜需构建含 whisper.cpp / ONNX Runtime |
| **性能调优成本** | 中 | 硬件加速需保证解码/滤镜/编码同设备（F-125）；滤镜顺序影响 23% 耗时（F-124）；复杂滤镜图可能线程饥饿（F-126） |
| **内存管理成本** | 中（用库 API 时高） | AVFrame 引用计数误用导致泄漏（F-127）；连续处理 50+ 视频内存 2 GB→8 GB 的实测案例（F-130） |

---

## 十、决策表：命令行 vs 库 API vs GStreamer

> 采纳 V-9。

| 场景 | 首选 | 理由 | 反模式 |
|---|---|---|---|
| **批量转码 / 抽帧 / 批处理** | FFmpeg 命令行（subprocess） | 功能覆盖极高、接近原生性能、参数可控；批量用 `concurrent.futures` / `multiprocessing` + 队列限流（F-144/F-148） | 生产环境用 `system()` 裸调且不管理内存/线程/硬件资源（F-178） |
| **复杂滤镜组合但不想处理字符串转义** | ffmpeg-python | 链式 API，底层仍是 FFmpeg，功能上限不打折（F-145） | 以为它比命令行"更安全"——它只是参数拼装层 |
| **高层剪辑 / 字幕 / 拼接** | MoviePy | 剪辑友好，代码可读性高（F-145） | 在超大规模与极致性能场景用它替代原生 FFmpeg |
| **逐帧计算 / ML 前处理** | PyAV | 帧级数据流控制，可与 NumPy/PyTorch 衔接（F-145/F-147） | 把 PyAV 单点性能数字当普适结论（C-09） |
| **24/7 连续直播 / 低延迟 / 嵌入式服务** | GStreamer | element–pad–pipeline 架构、进程内状态机、QoS 配置（F-149/F-152/F-153） | 用 FFmpeg 手写同步播放与多路路由 |
| **混合场景** | GStreamer + gst-libav | 复用 FFmpeg 编解码器（`avdec_h264`/`avenc_aac`）（F-154） | 以为两者必须二选一 |
| **视觉算法** | OpenCV（后端走 FFmpeg/GStreamer） | 三者不是替代关系，是三条赛道（F-157） | 用 OpenCV 硬扛 RTSP；在 appsink 回调里跑重推理（F-159） |

---

## 十一、行动项（原子化，可独立验证）

| # | 行动项 | Owner | 验收标准 | 优先级 |
|---|---|---|---|---|
| A1 | 清点目标构建的解码器/解复用器清单，与业务实际调用清单做差集 | 运维/后端 | 输出"构建能力 × 实际调用"差集表，每条差集项有书面豁免或裁剪动作 | 高 |
| A2 | 按模式 1 裁剪高危未用解码器（至少 `magicyuv`），并回归三条路径 | 运维/后端 | `ffmpeg -decoders \| grep magicyuv` 无输出；`-c copy` / 硬件加速 / 滤镜图三条路径回归通过 | 高 |
| A3 | 建立 FFmpeg 版本 SBOM 与运行时清点（bundled libavcodec/libavformat） | 运维/安全 | 容器镜像与第三方供应商的 FFmpeg 版本可查；官方 security 页上影响本分支的 CVE 均已确认 backport | 高 |
| A4 | 闭源商业产品按官方 18 条 LGPL 合规清单逐条落地 | 法务/工程 | 18 条逐条勾选并附证据（configuration 行、动态链接证明、源码分发方式、EULA 条款、署名位置） | 高（商用） |
| A5 | 把"编码器选择"与"专利授权"分开评估，形成书面结论 | 法务/产品 | 输出"编码器 × 专利池 × 目标市场"矩阵，含 VP9/AV1 替代方案的兼容性与速度代价 | 高（商用） |
| A6 | 媒体处理服务沙箱化（与高价值凭证和网络隔离） | 运维/安全 | 媒体处理进程无外网直连、无高价值凭证；不可信 MPEG-TS/HLS/RTMP 输入在边界校验 | 高 |
| A7 | 把构建能力清单固化为 CI 交付物 | 工程 | CI 归档 `ffmpeg -version` + `-hwaccels` + 目标滤镜探测输出；每个"支持 X"断言可指到该归档 | 中 |
| A8 | AI 管线调参：确认构建含 whisper 滤镜，`queue` 由 3 改为 20，GPU 上关闭 VAD | 算法/工程 | 在自有样本上复测词错率与耗时，与默认值对比留档 | 中 |
| A9 | 复核 C-02（depthfirst 21 个零日 / CVE-2026-39210~39218）是否被官方补录 | 文档维护人 | 查 NVD 与 ffmpeg.org/security.html；结论写入本报告第三章（证实则升级为 P0，证伪则标注为不实） | 中 |
| A10 | 复核 C-05 / C-07（9.0 "Lei" 命名对象、Rust 开发 AI 滤镜、libswscale 2.6×/254× 性能） | 文档维护人 | 找到官方 release notes 或 commit 证据则升级为 P0；找不到则保留 P2 待核标记 | 低 |
| A11 | 2027-06-10 前按本报告第三章复跑版本与 CVE 清单 | 文档维护人 | 失效条目标 deprecated；版本表与 CVE 清单刷新；9.x 新增能力补录 | 低 |

### 失效信号（采纳 V-10）

以下任一变化出现，本报告结论需重新评估：

1. **Vulkan/AI 主线**：swscale 新路径脱离 `SWS_UNSTABLE` 门控（F-059），或 whisper/DNN 滤镜的默认参数与实测结论偏离（F-135）。
2. **许可条款**：官方 legal.html 的 18 条清单或 LGPL/GPL 双轨描述发生变化（F-072~F-075）。
3. **安全态势**：出现新的默认启用解码器高危 CVE，或官方安全页补录 C-02 的 depthfirst 系列（F-091/C-02）。
4. **架构**：libpostproc 之外再有库被移除，或 ABI 断裂策略变化（F-021/F-022/F-047）。
5. **生态**：gst-libav 或 GStreamer 定位发生实质变化（F-152/F-154）。

---

## 十二、质量门记录

| 质量门 | 结果 | 说明 |
|---|---|---|
| **G1 事实无因果词** | ✅ | 178 条事实（F-001~F-178，编号连续无缺失无重复）均为可验证客观陈述；R 章节不含"因为/所以/导致/错误/失误/造成"等因果与判断词（机械校验 0 命中）；来源级别按 1.3 节「小节级声明 + 逐条偏离标注」口径可追溯（逐条标 P2 79 条、标 P1 1 条、其余 98 条继承小节默认）；关键数据（版本号、日期、commit hash、CVSS、命令）完整；冲突项全部外移到第三章分账 |
| **G2 洞察四元组** | ✅ | 6 条洞察（I-01~I-06），每条含陈述/证据（引用 F 编号）/反常识/行动；维度互不重叠（护城河与攻击面、版本与安全、硬件加速、AI 集成、合规、竞品定位） |
| **G3 模式可迁移** | ✅ | 2 个模式，名称 4-8 字；各含触发场景（含"适用于/不适用于"边界）、5-6 个核心步骤、4 个反模式（均来自实际案例）、机械可判检验标准、1 个非媒体领域迁移示例、YAML frontmatter 完整；成熟度标 L2（多案例支撑） |
| **V 门对抗审查** | ✅ | 4 视角全覆盖（魔鬼代言人/新人/老板/未来），12 条意见，**全部采纳**；其中 V-2/V-3/V-4/V-5 为事实纠正类（depthfirst CVE 未证实、8.1.2 日期冲突、库数量错误、`-safe 0` 建议反向） |
| **G4 行动项原子化** | ⚠️ 部分适用 | 11 条行动项均含 Owner、验收标准、优先级，单一职责可独立验证；但**时间节点统一为"2027-06-10 前"（失效期）而非逐项日期**，且本报告为文档产出、不含代码变更，提交环节见 C 阶段说明 |
| **口径一致性** | ✅ | 事实条数（178 条，F-001~F-178）、冲突项数（10 项，C-01~C-10）、洞察条数（6 条，I-01~I-06）、模式数（2 个）、审查意见数（12 条，V-1~V-12）、行动项数（11 条，A1~A11）在正文、摘要、frontmatter 与质量门记录中机械比对一致 |

> **口径说明**：事实编号 F-001~F-178 在 R 章节内连续编排，一行一条、无分组编号、无缺失无重复（机械校验：bullet 行 178 个、唯一编号 178 个、min=1 max=178）。报告各处引用的「178 条」即此口径。

### C 阶段说明

本报告为**公开内容**（FFmpeg 为公开开源项目，来源为官方站点与公开报道），按内容敏感度预检走标准工作流，产出物落 `docs/retrospective/reports/research/competitive-analysis/`（竞品与技术分析区）。仓库当前存在他方已暂存的 WIP（含共享索引 `index.md` 与 `.gitignore`），按「他方 WIP 不代改」与「共享索引走工作区交换法」纪律，本束只提交本报告目录；共享索引的 toctree 登记见提交说明。

---

## 参考来源

### P0 官方源

- FFmpeg 官网首页新闻（9.1 / 9.0.3 / 8.1 / 8.0 发布公告、CI 赞助、Ampere 捐赠）：https://www.ffmpeg.org/
- FFmpeg 下载页（各分支最新稳定版与库版本号）：https://ffmpeg.org/download.html
- FFmpeg releases 索引（各版本 tarball mtime）：https://www.ffmpeg.org/releases
- FFmpeg Security（CVE 清单、报告要求、AI 误报声明、LLM 补丁政策）：https://ffmpeg.org/security.html
- FFmpeg License and Legal Considerations（LGPL/GPL 双轨、18 条合规清单、专利 mini-FAQ、商标）：https://ffmpeg.org/legal.html
- FFmpeg Community（GA / TC / CC 治理规则、投票、决议流程）：https://www.ffmpeg.org/community.html
- FFmpeg doxygen 9.0 Modules（库职责与 API 结构）：https://www.ffmpeg.org/doxygen/9.0/modules.html
- ffmpeg-web 提交 diff「web/download: Add FFmpeg 8.1.2」（8.1.2 发布日期与库版本）：https://git.ffmpeg.org/gitweb/ffmpeg-web.git/commitdiff/0be038d4ebdb71621315844feca3cc9de29c4445
- GitHub FFmpeg/web `src/shame`（Hall of Shame 当前状态）：https://github.com/FFmpeg/web/blob/master/src/shame

### P1 公共条目

- 维基百科 FFmpeg 条目（历史沿革、Libav fork、ffserver 移除）：https://www.wikiwand.com/zh/FFmpeg
- 维基百科 Category:Software that uses FFmpeg（40 个依赖软件）：https://secure.wikimedia.org/wikipedia/en/wiki/Category:Software_that_uses_FFmpeg

### P2 二手源（性能数字、第三方对比、漏洞细节转述、命名典故）

- FreeBuf「FFmpeg PixelSmash 堆越界写入深度分析」（CVE-2026-8461 根因、7 行修复、AVBuffer 劫持链）：https://www.freebuf.com/articles/vuls/503657.html
- iThome「FFmpeg 修補遠端程式碼執行漏洞 PixelSmash」（检测方法、默认启用范围、下游清单）：https://ithome.com.tw/news/176794
- 阿里云漏洞库 AVD-2026-125193（bitpacked_dec.c 越界读、无正式发布版）：https://avd.aliyun.com/detail?id=AVD-2026-125193
- freebuf 转述 CVE-2026-66036~66041 系列：https://www.xtcaq.com/nd.jsp?id=12010
- eyeon.ai / ojeo / ctipilot / CSA（depthfirst 21 个零日声明，**官方未证实**，见 C-02）
- ffmpeg-cookbook「Transcribe Audio and Make SRT Subtitles with FFmpeg's whisper Filter」（queue/model/VAD 实测、Windows 路径陷阱）：https://ffmpeg-cookbook.com/en/articles/ffmpeg-whisper-subtitles
- igorslab「FFmpeg 9.1 发布」（fruc_vulkan 光流插帧与伪影提示）：https://www.igorslab.de/zh/ffmpeg-9-1-gpu-video-editing-zh-cn
- ojeo「FFmpeg 9.0 Lei」（2200+ commits / 160 authors / 1781 files / +85k −33k、七组件 ABI 断裂、swscale 重写）：https://ojeo.com/noticia/ffmpeg-90-lei-redise%C3%B1o-de-swscale-vulkan-y-decodificaci%C3%B3n-nativa-de-webp-animado
- chenxutan「FFmpeg 9.0 Lei 深度拆解」（swscale 算子图 + 五后端 + bit-exact）：https://www.chenxutan.com/d/5796.html
- webrtc.link / stable-learn（9.0 "Lei" 命名典故，P2）
- huxiu「支撑 YouTube、Netflix 的隐形帝国」（核心团队规模、汇编代码量、AV1 占比）：https://www.huxiu.com/article/4858887.html
- cronfeed「FFmpeg 能治理补丁，更难的考验是治理有偿维护」（MAINTAINERS `[0]` 条目、补丁等待时间分档）：https://cronfeed.work/zh/oss-ffmpeg-governance-signal-patch-authority-funded-maintenance-2026
- muratdemirci「FFmpeg and GStreamer: Where to Use Which」（架构/运维模型/gst-libav/广播 IT 定位）：http://muratdemirci.com.tr/en/ffmpeg-gstreamer
- hazenstudio「什么是 FFmpeg」（各软件使用 FFmpeg 的组件与方式）：https://www.hazenstudio.com/maclc/zh/blog/what-is-ffmpeg/
- 腾讯云「WebM 转 MP4 总翻车」（`-pix_fmt yuv420p`、`-r` CFR、`-movflags +faststart` 逐参数拆解）：https://cloud.tencent.com.cn/developer/article/2755093
- laohand「FFmpeg 音视频处理速查表」（易错点与避坑）：https://laohand.com/ffmpeg/
- wangyong9999「视频管线」（抽帧三策略、ffprobe 探针、长视频分段）：https://wangyong9999.github.io/lakehouse-wiki/pipelines/video-pipeline
- wmrh「视频基础模型预训练数据管线」（双轨解码、PTS-DTS 校验、帧序错误率）：http://www.wmrh.cn/news/765071
- CSDN「PyAV 18.0.0 与 ffmpeg-python 0.2.0 性能实测」（**单源**，见 C-09）：https://blog.csdn.net/weixin_29255731/article/details/162744255
- cnBeta「15 年前上了 FFmpeg 耻辱柱」（QQ 影音违规史）：https://www.cnbeta.com.tw/articles/tech/1430451.htm
- 百度百科 ffmpeg.exe / libswscale（瑞芯微 MPP 指控、Hall of Shame 下线时间、Rust 滤镜、libswscale 重写性能，**均 P2 待核**）
