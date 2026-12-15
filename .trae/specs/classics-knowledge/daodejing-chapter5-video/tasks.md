# Tasks

- [x] Task 1: 启动协议与预检
  - [x] SubTask 1.1: 回读 AGENTS.md、context-routing、内容敏感度预检、全局核心规则
  - [x] SubTask 1.2: 解析 /七概念 到 seven-concepts-cmd 与指令正文
  - [x] SubTask 1.3: 判定公开内容，确定落点 `docs/knowledge/humanities/daodejing-chapter5/` 与 `.temp/experiments/20261215-daodejing-chapter5/`
- [x] Task 2: 文本对勘与事实台账（R / G1）
  - [x] SubTask 2.1: 检索并读取 S01–S14 公开信源
  - [x] SubTask 2.2: 并列王弼本、帛书甲/乙本、郭店楚简第五章文字
  - [x] SubTask 2.3: 生成 facts.md（F-001～F-026），通过 G1
  - [x] SubTask 2.4: 纠正旧草稿“乙本避恒”错误，记录“甲乙本均用恒”
- [x] Task 3: 洞察、模式与正文（F / I / E）
  - [x] SubTask 3.1: 提炼四个语义核心与 4 条四元组洞察
  - [x] SubTask 3.2: 萃取“三层读经法”模式
  - [x] SubTask 3.3: 撰写 5 篇 concepts 文档
- [x] Task 4: 对抗审查（V）
  - [x] SubTask 4.1: 四视角审查（15 条批评）
  - [x] SubTask 4.2: 落地修正（王弼/河上公刍狗分读、危险读法、郭店缺载、数穷读音、浅色场景可读性、字幕遮罩、转场空档）
  - [x] SubTask 4.3: 生成 adversarial-review.md
- [x] Task 5: 视频制作
  - [x] SubTask 5.1: 写 61 句解说词，逐句 Edge TTS 合成
  - [x] SubTask 5.2: 按实测时长排轴，生成 timeline.json / timeline.js
  - [x] SubTask 5.3: 设计 HTML/CSS/SVG 画面与 7 段分镜
  - [x] SubTask 5.4: Playwright 逐帧截取 + ffmpeg 编码
  - [x] SubTask 5.5: 生成 SRT、封面与音轨
- [x] Task 6: 验收与交付（C）
  - [x] SubTask 6.1: G-V 规格 / G-A 响度 / G-F 抽帧验收
  - [x] SubTask 6.2: 成片、字幕、封面复制到 docs bundle
  - [x] SubTask 6.3: 更新 humanities/index.md、docs/knowledge/index.md、README
  - [x] SubTask 6.4: 链接检查与 Sphinx 构建验证
  - [x] SubTask 6.5: 更新 log.md 与 review.md

# Task Dependencies

- Task 2 → Task 3 → Task 4 → Task 5 → Task 6
- Task 5.1 可与 Task 3 并行（解说词依赖事实与洞察）
- Task 5.4 全片渲染需在 Task 4 修正与 Task 5.2 配音定稿后启动
