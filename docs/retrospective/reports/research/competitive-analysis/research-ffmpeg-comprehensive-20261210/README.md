---
type: Report
title: "FFmpeg 全面调研报告：架构、版本演进、许可合规、安全与 AI 集成（2026-12）"
date: "2026-12-10"
updated: "2026-12-10"
source: "官方源 P0：ffmpeg.org 首页/下载页/security.html/legal.html/community.html/doxygen、ffmpeg.org/releases 索引、git.ffmpeg.org（ffmpeg-web 提交、tag）、GitHub FFmpeg/web；二手源 P2：技术博客与聚合站（性能实测、PyAV 对比、漏洞转述），逐条标注"
method: "seven-concepts-cmd 场景4 知识沉淀 → R→I→E→V→C；depth=standard（V 强制）；178 条编号事实 + 10 项冲突分账 + 6 条四元组洞察 + 2 个可迁移模式 + 四视角对抗审查 12 条"
tags: [FFmpeg, 音视频, 媒体处理, 架构, 许可合规, LGPL, GPL, 漏洞, CVE, 硬件加速, Vulkan, AI集成, Whisper, 选型]
security_level: "public"
status: "draft"
stale_after: "2027-06-10"
---

# FFmpeg 全面调研报告（2026-12）

## 入口

- **完整报告（事实台账 / 洞察 / 模式 / 对抗审查 / 上手指南 / 行动项）**：[index.md](index.md)
- **落点**：`docs/retrospective/reports/research/competitive-analysis/`（竞品与技术分析区）
- **方法论**：七概念编排 场景4 知识沉淀 `R→I→E→V→C`，session `sc-20261210-ffmpeg-comprehensive-research`
- **失效期**：2027-06-10（FFmpeg 平均约每三个月发版，9.1 发布仅 20 天，AI 集成与 Vulkan 化正在快速演进）
