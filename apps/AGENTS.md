---
id: apps-agents-manifest
version: 1.0
source: SpecWeave 四大区域路由体系优化
---

# Apps 区域智能体契约 (AGENTS Manifest)

> **启动协议（PRIORITY ZERO）**
>
> ```
> 步骤 1：读取本文件全文
> 步骤 2：按「应用路由表」确定本次任务需要进入的应用
> 步骤 3：若应用有自身的 AGENTS.md，进入后读取该文件（嵌套优先）
> 步骤 4：若应用无 AGENTS.md，直接遵循根 .agents/ 规范执行
> 步骤 5：退出 apps/ 目录后，恢复 SpecWeave 主权区路由（回到根 AGENTS.md）
> ```
>
> ⚠️ 本文件是 apps 区域的 AI 智能体入口。apps/ 存放 SpecWeave 主仓库内的**内置应用**，所有文件都在主仓库内直接管理，可直接修改——与 projects/vendor 的 git submodule 机制有本质区别。

## 区域性质

apps/ 存放 SpecWeave 主仓库内的内置应用，与 `projects/`（第一方自有子项目）、`vendor/`（第三方依赖）形成明确区分：

| 目录 | 用途 | 管理方式 | 是否可直接修改 |
|------|------|----------|:---:|
| `apps/` | 主仓库内置应用（直接属于 SpecWeave） | 同仓库直接管理，非 git submodule | ✅ 是 |
| `projects/` | 第一方自有子项目 | git submodule，子模块内开发 | ❌ 否（走子项目流程） |
| `vendor/` | 第三方依赖 | git submodule，第三方代码 | ❌ 否（禁止本地修改） |

> **关键区别**：apps/ 内所有内容都是 SpecWeave 主仓库的一部分，没有 git submodule 隔离，智能体可以直接修改 apps/ 下的任何文件。这是与 projects/vendor 的本质差异——projects/vendor 都是 git submodule，需要遵循子模块流程。

> **.gitignore 策略**：apps/ 目录完全纳入主仓库版本控制，不使用 .gitignore 排除应用内容。

apps/AGENTS.md 由 SpecWeave 主权区维护，直接纳入版本管理；部分应用有自己的 AGENTS.md 和 .agents/ 目录实现自治，部分应用直接遵循根 .agents/ 规范。

## 应用路由表

> apps/ 下应用按**应用类型**分组存放：`containers/`（Podman容器镜像类）、`docker-images/`（Docker容器镜像类）、`ai-agents/`（AI 应用类）、`dev-tools/`（开发工具类）、`samples/`（示例/原型类）。根级保留治理层（shared/、tests/、.agents/）。

| 分组 | 应用 | AGENTS.md 入口 | .agents/ | 说明 |
|------|------|---------------|:---:|------|
| containers/ | jupyter-podman-rootless | [containers/jupyter-podman-rootless/AGENTS.md](containers/jupyter-podman-rootless/AGENTS.md) | ✅ 有 | 基于Podman rootless的Jupyter开发容器（Python 3.14t + Miniforge3 + SSH + rootless Podman + OMLMD/OLOT + Toolbx透传，invoke管理，三层后端自动降级） |
| containers/ | client | [containers/client/AGENTS.md](containers/client/AGENTS.md) | ✅ 有 | jupyter-podman-rootless 镜像消费端：基于 podman-py 从本地 tar.gz 加载镜像并管理容器生命周期，供脚本化集成/嵌入调用；含 `env.*` 容器内自举命名空间；含 opt-in `quant.*` podman-compose 工作负载栈命名空间（overlays/onnx-quantized 量化叠加层：build/up/down/ps/logs/smoke，Windows 原生门禁）；含 opt-in `native.*` 开发/打包栈命名空间（overlays/native-dev：build/up/down/ps/logs/smoke/build-tvm/wheel，运行时挂载 npu_tvm/npuusertools 源码，LLVM 22 + Nuitka 打 xmnn whl，同族 Windows 原生门禁）；含 opt-in `monetize.*` tvm-ffi 原生编译栈命名空间（overlays/agent-monetize-dev：build/up/down/ps/logs/smoke/build-native/wheel，apt clang+apache-tvm-ffi 单一 cp314 GIL，挂载 apps/agent-monetize）。**共三栈（quant/native/monetize）**；原 `xmnnrt.*` wheel 消费运行时 / 客户离线交付链路已于 2026-09-21 迁出为独立应用 containers/offline-delivery |
| containers/ | shared | [containers/AGENTS.md](containers/AGENTS.md)（组层代管） | ❌ 无 | 组内共享包 jpman-common 0.1.0（scikit-build-core 纯 Python；podman SDK 连接层唯一事实源 + 平台/进程/容器只读工具，builder/client 共同依赖须先 editable 安装；G1/G2 治理见组层 [.agents/rules/shared-package.md](containers/.agents/rules/shared-package.md)） |
| containers/ | offline-delivery | [containers/offline-delivery/AGENTS.md](containers/offline-delivery/AGENTS.md) | ✅ 有 | 厂商侧离线交付链路（镜像构建 + 打包 + 冒烟）：消费 `containers/workspace/dist/*.whl` 与基镜像（按产品），经零 Python CLI `bin/relpack`（bash 4+ / pwsh 7.4+）产出客户可自持离线交付包（`release/` 骨架 + `artifacts/*.tar.gz` + `release.json`）；多产品分层 `products/<产品>/`（现有三产品 xmnn-runtime / xmflow-cli / xmnn-deploy-kit，第三产品为交付树载荷、无 wheel）；不依赖 client/shared |
| docker-images/ | devcontainer-base | [docker-images/devcontainer-base/AGENTS.md](docker-images/devcontainer-base/AGENTS.md) | ❌ 无 | 全功能开发容器（Ubuntu 26.04，SSH+Docker DinD/DooD+Podman+Jupyter，supervisord管理，Python 3.14 cp314t free-threading） |
| docker-images/ | devcontainer-win11 | [docker-images/devcontainer-win11/AGENTS.md](docker-images/devcontainer-win11/AGENTS.md) | ✅ 有 | Windows 11 开发容器（Server Core 2022，SSH+Docker DooD+Jupyter，PowerShell管理，Python 3.14 cp314t free-threading） |
| docker-images/ | docker-ssh-dind | [docker-images/docker-ssh-dind/AGENTS.md](docker-images/docker-ssh-dind/AGENTS.md) | ✅ 有 | Docker SSH DinD（Docker-in-Docker）环境 |
| docker-images/ | jupyter-ssh-base | [docker-images/jupyter-ssh-base/AGENTS.md](docker-images/jupyter-ssh-base/AGENTS.md) | ❌ 无 | Jupyter Notebook SSH 基础镜像 |
| docker-images/ | pytorch-base | [docker-images/pytorch-base/AGENTS.md](docker-images/pytorch-base/AGENTS.md) | ❌ 无 | PyTorch 基础环境镜像 |
| docker-images/ | caffe-ffi-jupyter | [docker-images/caffe-ffi-jupyter/AGENTS.md](docker-images/caffe-ffi-jupyter/AGENTS.md) | ❌ 无 | Caffe-FFI Jupyter 开发环境（基于jupyter-ssh-base） |
| docker-images/ | caffe-ffi-cross | —（遵循根规范） | ❌ 无 | Caffe-FFI 交叉编译（macOS/Windows 交叉构建镜像） |
| docker-images/ | xmnn-runtime | —（遵循根规范） | ❌ 无 | XMNN 运行时环境 |
| ai-agents/ | zhujian-wudao | [ai-agents/zhujian-wudao/AGENTS.md](ai-agents/zhujian-wudao/AGENTS.md) | ✅ 有 | 竹简悟道——道家哲学AI洞察项目 |
| ai-agents/ | eve-minimal-agent | —（遵循根规范） | ❌ 无 | Vercel Eve 最小可运行 Agent 示例 |
| ai-agents/ | ai-code-assistant | —（遵循根规范） | ❌ 无 | AI 代码助手 Web 应用 |
| ai-agents/ | personal-info-butler | —（遵循根规范） | ❌ 无 | 个人信息管家 Agent（**Sphinx 静态站 + Python 3.14 云端 API**：随手录入想法/资料/待办 → 自动分类、摘要、打标签、建立关联；支持关键词检索、智能问答（带引用）、重点信息提取、待办整理、阶段总结与后续行动建议；数据存 Supabase 云端，大模型走 OpenAI 兼容协议并支持页面 BYOK；`doc/` 为前端与文档唯一事实来源（`app.md` 即工作台界面），`src/info_butler/` 为 FastAPI 服务（scikit-build-core 纯 Python 包 `info-butler`）；站点经 GitHub Actions 发布 GitHub Pages、后端经 Docker 发布云端；无密钥时全部能力降级为启发式/统计直出） |
| ai-agents/ | support-agent | —（遵循根规范） | ❌ 无 | 智能客服 Agent（Python 3.14 / 零第三方依赖 ASGI：多轮对话 + FAQ 知识库检索 + 意图识别（退款/订单查询/技术支持）+ 自动转人工 + 对话历史云端持久化 + 管理后台对话记录与满意度统计；Supabase 五表（cs_sessions/cs_messages/cs_feedback/cs_tickets/cs_faq）+ 内存降级，大模型走 OpenAI 兼容协议并支持页面 BYOK；scikit-build-core 纯 Python 包，`support-agent` CLI（serve/doctor/seed-faq）；**前端零构建静态页，视觉语言取自 `projects/daoapps.github.io` 新宣纸体系（朱砂/黛色/纸白，token 集中在 `web/styles.css` 的 `:root`），`tests/test_web_contract.py` 守约定层**；86 测试 / 覆盖率 85%（3.13 与 3.14 双版本实跑）；Vercel 部署 https://support-agent-eta-swart.vercel.app ，WorkBuddy 应用平台 https://2117169354930384896.app.workbuddy.host/?sharecode=DBZNI7HII5 （部署沙箱无 3.14，用 `scripts/deploy-start.sh` 五级解释器降级链）；规格见 [README](ai-agents/support-agent/README.md)，重构复盘见 [复盘报告](../docs/retrospective/reports/milestones/task-reports/2026-11-02-support-agent-ui-redesign-retro.md)） |
| ai-agents/ | okf-knowledge-qa | —（遵循根规范） | ❌ 无 | OKF 知识库问答 Agent（**Python 3.14 + FastAPI + SQLite FTS5**：对 SpecWeave OKF 知识包 1307 束 / 73188 片段做中文检索增强问答，答案带 `[编号]` 可跳转引用；`src/okfqa/` 为服务层（scikit-build-core 纯 Python 包），`static/` 零构建前端，`scripts/build_index.py` 构建索引且为筛选逻辑的唯一事实来源；语料来自 submodule `projects/awesome-okf-xs`，部署前由 `prepare_corpus.py` 复制到 `.corpus/`；Vercel 云端 `buildCommand` 现场构建 158MB 索引；大模型走 OpenAI 兼容协议，未配置 Key 时降级为原文片段直出；线上 https://okf-knowledge-qa.vercel.app，规格见 [README](ai-agents/okf-knowledge-qa/README.md)） |
| ai-agents/ | langgraph-commerce-poc | —（遵循根规范） | ❌ 无 | LangGraph 商业化 PoC（**StateGraph 双节点 + MemorySaver 会话持久化 + DeepSeek 接入**：验证商业化选型报告硬需求——显式状态图/工具循环/checkpointer 语义/模型无关性；`src/langgraph_poc/` 为 scikit-build-core 纯 Python 包，`langgraph-poc` CLI（--model auto/deepseek/demo，无 Key 演示模式零外部调用）；24 测试全绿、核心模块覆盖率 ≥97%，配套选型报告 `docs/retrospective/reports/competitive-analysis/retrospective-python-agent-framework-selection-20261021/`） |
| dev-tools/ | camera-power-controller | —（遵循根规范） | ❌ 无 | 摄像头电源控制工具 |
| dev-tools/ | prompt_extraction | —（遵循根规范） | ❌ 无 | 提示词质量评估与提取工具 |
| dev-tools/ | wechat-mp-archiver | [dev-tools/wechat-mp-archiver/AGENTS.md](dev-tools/wechat-mp-archiver/AGENTS.md) | ✅ 有 | 微信公众号全量内容归档工具（私有部署采集服务 + Python 薄管线，输出离线归档/RAG 语料/分析报表；scikit-build-core 纯 Python 包，`mp-archiver` CLI）；应用自治：1 rule（archive-pipeline 归档管线硬约束）+ 6 docs |
| dev-tools/ | zhihu-checkin-hub | —（遵循根规范） | ❌ 无 | 知乎打卡工作台（本地 FastAPI Web：目标追踪/每日打卡/tracker.md 勾选回写 + 发布前固定门 + kimi-webbridge 半自动发布（最终发布人点）；零数据库、无 AI、无凭证、仅 loopback，数据只写 `projects/monetize/zhihu-monetization/local/`；scikit-build-core 纯 Python 包，`zhihu-checkin` CLI，规格 `.trae/specs/zhihu-checkin-hub/`） |
| dev-tools/ | openkylin-wsl-devkit | —（遵循根规范） | ❌ 无 | openKylin WSL 开发工具包（以 WSL 为切入点：发行版生命周期管理 list/status/import/export/unregister/exec + 五步环境验收 verify + deb 打包骨架/OKBS dput 脚手架 + 知识库快速参考 ref + rootless Podman 只读预检/幂等安装/rootless 验收 podman preflight/install/verify（--smoke-image 禁隐式拉取）+ AI 栈本地离线 OCR ai preflight/install/verify（仅已验证 tesseract 路径，--smoke-ocr 离线识别，不碰密钥/模型/ollama/Gen2 全栈）+ 桌面 UKUI（xrdp/WSL）desktop launch/preflight/install/verify（launch 启动发行版→等端口→拉起 mstsc；install 需 --yes 且仅作用于已预装桌面镜像，补齐 ~/.xsession 看门狗；verify 附加 Windows 侧回环端口）；零第三方运行时依赖，scikit-build-core 纯 Python 包，`okw` CLI，规格 `.trae/specs/openkylin-wsl-devkit/`、`.trae/specs/infra-env/extend-okw-openkylin-podman/`、`.trae/specs/infra-env/extend-okw-openkylin-ai/` 与 `.trae/specs/infra-env/extend-okw-openkylin-desktop/`，知识依据 `docs/knowledge/tech/openkylin/docs-wiki/`） |
| dev-tools/ | agent-workspace-starter | —（遵循根规范） | ❌ 无 | 智能体工作区起步套件（对外运营产品）：最小化 .agents 萃取（40 文件全貌导览）+ 60 分钟时间盒教程 + 规格驱动演练剧本 + 零依赖自检脚本 + 装载门面；规格 `.trae/specs/workspace-governance/create-agent-workspace-starter/` |
| samples/ | cow-demo | —（遵循根规范） | ❌ 无 | 零拷贝COW读写分离模式C++示例框架 |
| samples/ | short-video-site | —（遵循根规范） | ❌ 无 | ReelVibe 短视频网站（AI全流程开发Demo） |
| samples/ | designer-portfolio | —（遵循根规范） | ❌ 无 | 设计师作品集静态网站（纯HTML/CSS/JS + GSAP CDN，零构建Demo，首页+4个项目详情页） |
| samples/ | dao-survival-guide | —（遵循根规范） | ❌ 无 | 大道极简生存指南（七条判据）交互应用：纯HTML/CSS/JS 零构建，判牍式七问盖印 + 分层判状 + 最短版本表；源 `projects/awesome-okf-xs/doc/bundles/guoxue/laozi/dao-san-triads/concepts/04-survival-guide.md` |
| samples/ | maitian-bakehouse | —（遵循根规范） | ❌ 无 | 麦田烘焙 · 烘焙工作室展示网页：纯HTML/CSS/JS 零构建静态落地页（首屏大图 + 6 款招牌产品卡片 + 品牌故事 + 3 条顾客好评 + 联系地址/地图占位；手写体标题 + 奶油棕配色 + 内联 SVG 插画占位） |
| samples/ | worker-ledger | —（遵循根规范） | ❌ 无 | 打工人小账本 · 离线个人工作台（`apps/samples/worker-ledger/`）：单文件 `index.html` 全内联零构建（真实时薪计算器含公式展开 / 10 秒记账 / 首页最近 4 笔 / 月度收入与固定弹性支出总结 / 自由基金与安全垫 / 原生 SVG 存款曲线 / 通勤加班涨薪情景模拟；localStorage 持久化 + JSON 导入导出 + 四档安全清理；奶油薄荷手账风 + 统一内联 SVG 图标库 + 小猪存钱罐插画；桌面侧栏 / 移动底部 Tab） |
| samples/ | mobile-design-tokens | —（遵循根规范） | ❌ 无 | 移动端 Design Token 工作台（纯HTML/CSS/JS 零构建；由 Ardot 设计稿生成，Primitives→Semantic 两层 Token + Light/Dark/跟随系统三态换肤，含搜索/复制/导出；Token 真源 `styles/tokens.css`，数据源 `scripts/tokens.js`） |
| samples/ | daoyi-personal-site | —（遵循根规范） | ❌ 无 | 道一 daoyi · 个人站（`apps/samples/daoyi-personal-site/`）：纯HTML/CSS/JS 零构建单页（首屏定位 + 三线并行「AI 工程 / 知识工程 / 内容创作」+ 4 个精选项目 + 能力经验深色区 + 工作方法四步闭环 + 关于我 + 联系方式；纸感暖白/深墨/靛蓝+藏红三线配色，10 张自绘 SVG 插图无第三方素材；交互仅轻微悬停反馈 + 一次性淡入上移；线上 https://apzv94whda1vm.space.mcode.cn ） |
| samples/ | zleap-workspace-first-prototype | —（遵循根规范） | ❌ 无 | 工作区首个原型（多模型路由） |
| samples/ | serial-camera-controller | —（遵循根规范） | ❌ 无 | 串口控制USB摄像头抓图/录像（CH340+OpenCV+pyserial，双协议三线程架构） |
| samples/ | study-goal-hub | —（遵循根规范） | ❌ 无 | 学习目标管理台（单文件零构建 `index.html` + README：管理有终点/有总量的学习目标；今日建议量=剩余量÷剩余天数、每周1个休息日容错的连续天数、近7天速度外推的预计完成日（样本不足显示「暂无推算」）、补记最近6天按真实日期参与计算、四Tab（今日/看板/周报/我的）+手写SVG堆叠柱状图+周报环比与四栏复盘；localStorage `study-goal-hub.v3`，支持 v1→v3 迁移；无外部库、断网可用） |
| samples/ | skill-navigator | —（遵循根规范） | ❌ 无 | 技能导航台（秒悟赏金 IDEA·026 交付物）：零构建静态单页（`index.html` + `assets/{app.css,data.js,app.js}` + `mise.toml` 静态部署协议）：14 张第一人称痛点卡 + 一句话自由输入 → 策展首选 + 标签加权命中（回显匹配分）→ 1–2 张技能卡 → 页内「示意演示」三段式（示例输入 / 它会怎么做 / 你会拿到什么）；数据层 39 条真实 Meoo Skill 条目（市场页 26 条含累计使用量 + 赏金广场共创计划页 13 条该页无使用量），源码零网络请求、断网可用；线上 https://yzv5eq2kp2uc.meoo.run ；规格 `.trae/specs/create-miaowu-skill-navigator/` |
| samples/ | qc-cascade-pytorch | —（遵循根规范） | ❌ 无 | 工业质检「检测+分类」两段级联参考实现（调研包 [docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki](../docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md) 第 04 章骨架落码）：`geometry`/`calibration`/`metrics`/`manifest` 四层不依赖 torch（无 GPU 也能跑完整决策链测试），`cascade`/`models` 才是 torch 依赖；提供候选级二维阈值联合标定（成本矩阵 `C_fn/C_fp`）、五项端到端指标与 a/b/c/d 漏检归因、detector-in-the-loop ROI 清单；`python -m qc_cascade.cli` 冒烟演示零权重下载；scikit-build-core 纯 Python 包，pytest 153 项中 152 项通过、1 项跳过（Python 3.14 + torch 2.15.0+cpu 实跑；含长跑判定、产线门禁、P2 头几何、多轮测量口径；未装 torch 时级联推理组自动跳过） |
| 根级 | inurl-byok-token-hub | —（遵循根规范） | ❌ 无 | BYOK 统一令牌枢纽复刻（源：`projects/awesome-okf-xs/doc/bundles/jishu/ai/products/inurl-byok-token-hub`）：E2EE 密钥保险库（PBKDF2+AES-GCM 双 escrow）+ 逻辑别名路由（19 策略 + `>` Combo）+ 5 档上下文压缩 + 三协议本地代理（OpenAI 兼容 / Anthropic / Gemini）+ 健康熔断与用量计费；仅监听 127.0.0.1，scikit-build-core 纯 Python 包，`inurl-byok-token-hub` CLI，规格 `.trae/specs/inurl-byok-token-hub/` |
| 根级 | travel-planner | —（遵循根规范） | ❌ 无 | 旅行规划工作台（本地 FastAPI Web：多行程管理 + 每日编排（六类条目/时间/费用/勾选）+ 预算分类汇总 + 打包清单 + JSON 导入导出 + BYOK AI 行程草稿（OpenAI 兼容端点，白名单 schema 校验 + 预览确认导入）；零数据库、仅监听 127.0.0.1，CSRF + Origin 校验 + 单实例文件锁，原子写 + 滚动备份，运行时数据落 playground/travel-planner/data/；scikit-build-core 纯 Python 包，`travel-planner` CLI，规格 `.trae/specs/travel-planner/`） |
| 根级 | admin-console | —（遵循根规范） | ❌ 无 | 通用内容管理后台（Python 3.14 / 零第三方依赖 ASGI：登录认证（PBKDF2 + HS256 会话 Cookie + CSRF 双提交 + Origin 校验）+ 数据看板（指标卡/14 天趋势/分类分布/操作日志）+ 列表管理（搜索/筛选/排序/分页/批量）+ 抽屉表单编辑（分类/标签/云端附件）；Supabase Postgres 七表 `ac_*` 持久化 + Storage 桶 `ac-uploads` 文件存储，未配置时内存降级并标记 `degraded`；零构建响应式前端（≥1200 三区 / <900 侧栏抽屉 + 表格转卡片）；scikit-build-core 纯 Python 包，`admin-console` CLI（serve/doctor/seed-admin），Vercel 部署 `api/index.py`，规格 `.trae/specs/admin-console/`） |
| 根级 | guard-quality-life-site | —（遵循根规范） | ❌ 无 | 《守护品质生活》生活方式方案库可变现 MVP 网站（Python 3.14+ / FastAPI 动态 Web：11 域知识树按域浏览/搜索 + 订阅兴趣登记 + 推荐位占位 + 访问埋点三验证信号；暖灰纸感 UI；scikit-build-core 纯 Python 包 `gqlsite`，pytest 37 用例全绿/覆盖 96%；知识本源 `projects/awesome-okf-xs/doc/bundles/sheke/personal-growth/guard-quality-life/`，规格 `.trae/specs/okf-wiki-ecosystem/guard-quality-life-okf-wiki-site/`） |
| 根级 | coach-moments-growth | —（遵循根规范） | ❌ 无 | 商业教练朋友圈 AI 增长系统（私域内容运营方案：定位/内容/转化/度量/合规五模块，含可直接调用的 AI 提示词与五大品类文案模板；规格 `.trae/specs/coach-moments-growth/`） |
| 根级 | doocs-md-py | [doocs-md-py/AGENTS.md](doocs-md-py/AGENTS.md) | ✅ 有 | doocs/md 的 Python 3.14 复刻（上游 v2.1.0 @ 1bdad48d）：markdown-it-py 渲染库 + 自托管 FastAPI API（SQLite 替代 D1、手写 SigV4 对象存储替代 R2 绑定）+ 14 家图床上传器 + MCP stdio Server（13 工具）+ `mdpy` CLI（render/serve/upload/mcp/migrate 5 子命令）；scikit-build-core 纯 Python 包，前端产物 `assets/web-dist/` 不入库；文档见 `docs/`（architecture / contract-mapping / contract-differences / build-web-dist），规格 `.trae/specs/doocs-md-py/`；应用自治：6 rules（upstream-reconstruction / engineering-redlines / render-and-theme-contract / server-api-and-security / uploaders-dual-path / cli-and-mcp-contract）+ 5 docs |
| 根级 | jieban-zhilv-mp | —（遵循根规范） | ❌ 无 | 结伴之旅 · 活动报名微信小程序（微信原生 + WorkBuddy 云服务：活动首页/活动详情/在线报名/报名记录/发起活动/我的活动六页 + 微信授权登录 + 云端数据库 + 云端存储图片；运营预置内容降级为**活动模板**（`activity_templates` 表、只读不可报名），真实活动由**真人自己发布**（`create_activity`/`update_activity`/`my_activities` 三个 RPC：归属取服务端 `auth.uid()`、slug 服务端生成、封面走内置素材白名单、同一用户进行中活动 ≤ 10）；写入全部收敛到 SECURITY DEFINER RPC，人数口径按 `sum(companions)`；规格 `.trae/specs/jieban-zhilv-mp/`） |
| 根级 | daode-masterxiong | [daode-masterxiong/AGENTS.md](daode-masterxiong/AGENTS.md) | ✅ 有 | 道德大师兄 · 品牌规范层（微信小程序「道德大师兄」的 AI 协作入口：18 条品牌红线 + 内容规范（帛书引文使用/四频道边界/语气）+ P0 约束速览；**本目录只存规范层**，产品设计文档（品牌蓝图/品牌定位/三环闭环/四频道设计）在产品站 `projects/daoapps.github.io/doc/jieban/design/`；萃取 Skill `.agents/skills/persona-brand-positioning/`，复盘报告 `docs/retrospective/reports/task-reports/retrospective-daode-masterxiong-brand-20261026/`） |
| 根级 | history-map-courseware | —（遵循根规范） | ❌ 无 | 历史人物生平足迹交互地图课件合集（纯静态 HTML/CSS/JS + Leaflet/OSM，零构建：合集总览页 `index.html` 由 `manifest.js` 驱动卡片渲染，老子/庄子/孔子三人课件各一套四件套 `index.html` + `app.js` + `<name>_data.js` + `<name>_data.json`，`file://` 双击即可打开无需本地服务器；2026-12-04 自仓库根目录迁入，判据见 [根目录治理复盘](../docs/retrospective/reports/governance/project-governance/root-directory-governance-audit-20261204.md)） |
| 根级 | shared | —（遵循根规范） | ❌ 无 | 跨应用共享资源目录 |
| 根级 | tests | —（遵循根规范） | ❌ 无 | 测试用例目录 |

### 嵌套优先级

```
SpecWeave 根 AGENTS.md
  └─ apps/AGENTS.md（本文件，apps 区域入口）
       ├─ containers/（Podman容器镜像类分组 · 组层入口 containers/AGENTS.md）
       │    ├─ AGENTS.md（containers 组级路由：builder/client/shared/offline-delivery 四成员 + G1-G4 跨成员契约）
       │    │    └─ .agents/rules/shared-package.md（jpman_common 共享包治理）+ docs/（00-overview / 01-getting-started）
       │    ├─ jupyter-podman-rootless/AGENTS.md（jupyter-podman-rootless 构建端入口 · 嵌套优先 · rootless Podman + conda + invoke + OMLMD/OLOT + Toolbx）
       │    │    └─ .agents/rules/（containerfile/entrypoint/services/compose/invoke-tasks/ml-models/build-test 7个规范文件）
       │    │    └─ docs/（18个人类可读文档）
       │    ├─ client/AGENTS.md（jupyter-podman-rootless 镜像消费端 · podman-py SDK 优先 · invoke load/run/stop/status/clean · env.* 容器内自举 · quant/native/monetize 三栈）
       │    ├─ offline-delivery/AGENTS.md（厂商侧离线交付链路入口 · 嵌套优先 · bin/relpack 零 Python CLI · products/<产品>/ 多产品分层 · 客户 release/ 交付骨架）
       │    │    └─ .agents/rules/delivery-pipeline.md（离线交付流水线硬约束 12 项）+ docs/（3 篇）
       │    └─ shared（组内共享包 jpman-common，无独立 AGENTS，由组层 AGENTS + .agents/rules/shared-package.md 代管）
       └─ docker-images/（Docker容器镜像类分组）
            ├─ devcontainer-base/AGENTS.md（devcontainer-base 应用入口 · 嵌套优先）
            ├─ devcontainer-win11/AGENTS.md（devcontainer-win11 应用入口 · 嵌套优先 · Windows+free-threading）
            ├─ docker-ssh-dind/AGENTS.md（docker-ssh-dind 应用入口 · 嵌套优先）
            ├─ jupyter-ssh-base/AGENTS.md（jupyter-ssh-base 应用入口 · 嵌套优先）
            ├─ pytorch-base/AGENTS.md（pytorch-base 应用入口 · 嵌套优先）
            └─ caffe-ffi-jupyter/AGENTS.md（caffe-ffi-jupyter 应用入口 · 嵌套优先）
       └─ ai-agents/（AI 应用类分组）
            └─ zhujian-wudao/AGENTS.md（zhujian-wudao 应用入口 · 嵌套优先）
       └─ dev-tools/（开发工具类分组）
            └─ wechat-mp-archiver/AGENTS.md（wechat-mp-archiver 应用入口 · 嵌套优先 · 归档管线硬约束）
                 ├─ .agents/rules/archive-pipeline.md（唯一规则：限速/回环绑定/凭证/幂等续跑/熔断矩阵/结构感知风控/退出码/官方接口/派生产物/合规）
                 └─ docs/（6 篇原子文档 + 索引：00-overview / 01-quickstart / 02-commands / 03-operations / 04-storage-and-layout / 05-compliance）
       └─ 根级应用（apps/ 直属子目录 · 无分组层）
            └─ doocs-md-py/AGENTS.md（doocs-md-py 应用入口 · 嵌套优先 · 上游复刻契约）
                 ├─ .agents/rules/（6 个规范文件：upstream-reconstruction / engineering-redlines / render-and-theme-contract / server-api-and-security / uploaders-dual-path / cli-and-mcp-contract）
                 └─ docs/（5 篇工程向文档：architecture / contract-mapping / contract-differences / build-web-dist / coverage-report-t20）
```

进入任意子目录后，优先读取**离当前工作目录最近**的 AGENTS.md。若应用自身的 AGENTS.md 规则与本文件冲突，以应用的 AGENTS.md 为准（子层覆盖父层）。无自身 AGENTS.md 的应用直接遵循根 .agents/ 规范。

### 路由流程图

```mermaid
flowchart TD
    Start["收到任务"] --> Step1["步骤1：读取 SpecWeave 根 AGENTS.md"]
    Step1 --> Step21{"步骤2.1：工作目录<br/>是否在 apps/ 内？"}
    Step21 -->|"否（主权区任务）"| Step3A["步骤3：读取 .agents/ 对应规范"]
    Step3A --> Step4A["步骤4：在规范指导下选择 Skill 执行"]
    Step4A --> Done1["完成任务"]
    Step21 -->|"是（apps 区域任务）"| Layer2["第二层：读取 apps/AGENTS.md<br/>（apps 区域入口路由）"]
    Layer2 --> SubApp{"步骤2：按应用路由表<br/>确定目标应用"}
    SubApp -.->|"❶ 无匹配项"| E1["确认是否为新增应用<br/>走新增应用流程"]
    E1 -.-> Layer2
    SubApp -->|"有自身 AGENTS.md<br/>（client/offline-delivery/devcontainer-base/devcontainer-win11/docker-ssh-dind/<br/>jupyter-ssh-base/pytorch-base/caffe-ffi-jupyter/zhujian-wudao/wechat-mp-archiver/doocs-md-py）"| Layer3["第三层：读取应用自身 AGENTS.md<br/>（嵌套优先）"]
    SubApp -->|"无自身 AGENTS.md<br/>（ai-code-assistant/camera-power-controller/<br/>prompt_extraction/shared/tests/xmnn-runtime）"| Direct["直接遵循根 .agents/ 规范"]
    Layer3 -.->|"❷ 读取失败"| E2["检查文件是否存在<br/>回退到根规范执行"]
    E2 -.-> Direct
    Layer3 --> Step3B["步骤3：按应用上下文路由表<br/>读取对应规范（若有 .agents/）"]
    Direct --> Step4B["步骤4：在规范指导下直接执行任务<br/>（可直接修改文件）"]
    Step3B --> Step4C["步骤4：在应用规范指导下执行任务<br/>（可直接修改文件）"]
    Step4B -.->|"❸ 需要跨应用资源"| E3["按「跨应用调用规范」访问"]
    Step4C -.->|"❸ 需要跨应用资源"| E3
    E3 -.-> Step4B
    Step4B --> Done2["完成任务"]
    Step4C --> Done3["完成任务"]
    Done2 --> Exit["退出 apps/ 目录"]
    Done3 --> Exit
    Done1 --> Restore["恢复 SpecWeave 路由"]
    Exit --> Restore
    %% 样式分层
    classDef specWeave fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#01579b
    classDef apps fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#1b5e20
    classDef appWithAgents fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#4a148c
    classDef appDirect fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#e65100
    classDef exit fill:#fce4ec,stroke:#c2185b,stroke-width:2px,color:#880e4f
    classDef decision fill:#fff9c4,stroke:#f9a825,stroke-width:2px,color:#f57f17
    classDef error fill:#ffebee,stroke:#c62828,stroke-width:2px,color:#b71c1c
    class Step1,Step3A,Step4A,Done1 specWeave
    class Layer2,SubApp apps
    class Layer3,Step3B,Step4C,Done3 appWithAgents
    class Direct,Step4B,Done2 appDirect
    class Step21 decision
    class Exit,Restore exit
    class E1,E2,E3 error
```

**关键机制：**

- **实线箭头**（`-->`）主流程；**红色虚线箭头**（`-.->`）异常处理分支，编号 ❶-❸ 对应下方「异常处理分支」表格
- **嵌套优先**：有自身 AGENTS.md 的应用，进入后优先读取应用的 AGENTS.md，应用规则覆盖父级
- **直连模式**：无自身 AGENTS.md 的应用，跳过第三层，直接遵循根 .agents/ 规范执行
- **可直接修改**：apps/ 内所有文件都在主仓库，可直接修改——这是与 projects/vendor 的核心区别
- **退出恢复**：正常完成或异常回退均退出 `apps/` 目录，自动恢复 SpecWeave 路由

## 可用资产索引

apps 区域内有 `.agents/` 目录的应用，其规范资产可被跨应用调用。实际资产存放在各应用内，本索引仅提供路由定位。

### jupyter-podman-rootless 应用（containers/分组）

| 资产 | 路径 | 说明 |
|------|------|------|
| 入门指南 | [containers/jupyter-podman-rootless/.agents/README.md](containers/jupyter-podman-rootless/.agents/README.md) | jupyter-podman-rootless .agents/ 入口 |
| Containerfile 规则 | [containers/jupyter-podman-rootless/.agents/rules/containerfile.md](containers/jupyter-podman-rootless/.agents/rules/containerfile.md) | 3阶段运行时链 + toolbox-builder aux 阶段 + final 5层运行时分层、Toolbx兼容、free-threading配置规范 |
| Entrypoint 规则 | [containers/jupyter-podman-rootless/.agents/rules/entrypoint.md](containers/jupyter-podman-rootless/.agents/rules/entrypoint.md) | 7步启动流程规范（密码/SSH/Podman/Jupyter） |
| 服务配置规则 | [containers/jupyter-podman-rootless/.agents/rules/services.md](containers/jupyter-podman-rootless/.agents/rules/services.md) | supervisord/SSH/Jupyter/Podman服务配置规范 |
| Compose编排规则 | [containers/jupyter-podman-rootless/.agents/rules/compose.md](containers/jupyter-podman-rootless/.agents/rules/compose.md) | compose.yaml/profiles/透传配置/安全设计规范 |
| Invoke任务规则 | [containers/jupyter-podman-rootless/.agents/rules/invoke-tasks.md](containers/jupyter-podman-rootless/.agents/rules/invoke-tasks.md) | 三层后端架构、任务编写（10个任务模块）、路径自动转换规范 |
| ML模型规则 | [containers/jupyter-podman-rootless/.agents/rules/ml-models.md](containers/jupyter-podman-rootless/.agents/rules/ml-models.md) | OMLMD/OLOT/ModelCar/model-registry规范 |
| 构建测试规则 | [containers/jupyter-podman-rootless/.agents/rules/build-test.md](containers/jupyter-podman-rootless/.agents/rules/build-test.md) | 构建/运行/7步验证/问题排查规范 |
| 人类可读文档 | [containers/jupyter-podman-rootless/docs/README.md](containers/jupyter-podman-rootless/docs/README.md) | 18个原子化使用文档索引 |

### client 应用（containers/分组）

| 资产 | 路径 | 说明 |
|------|------|------|
| 入门指南 | [containers/client/.agents/README.md](containers/client/.agents/README.md) | client .agents/ 入口 |
| Invoke任务规则 | [containers/client/.agents/rules/invoke-tasks.md](containers/client/.agents/rules/invoke-tasks.md) | 两层后端（SDK 优先 → CLI fallback）、`src/jpman_client/tasks/` 5模块单一职责、`jpman_client.tasks` 命名空间 |
| SDK连接规则 | [containers/client/.agents/rules/sdk-connection.md](containers/client/.agents/rules/sdk-connection.md) | podman-py 6种合法 scheme 白名单、连接策略与诊断（W-I2） |
| Windows/WSL规则 | [containers/client/.agents/rules/windows-wsl.md](containers/client/.agents/rules/windows-wsl.md) | Windows 11 原生 + WSL2 画像、A/B 双维度分离（卷挂载路径 / SDK 连接） |
| 变更日志 | [containers/client/.agents/CHANGELOG.md](containers/client/.agents/CHANGELOG.md) | client 规范体系变更记录 |

### devcontainer-win11 应用

| 资产 | 路径 | 说明 |
|------|------|------|
| 入门指南 | [docker-images/devcontainer-win11/.agents/README.md](docker-images/devcontainer-win11/.agents/README.md) | devcontainer-win11 .agents/ 入口 |
| Dockerfile 规则 | [docker-images/devcontainer-win11/.agents/rules/dockerfile.md](docker-images/devcontainer-win11/.agents/rules/dockerfile.md) | Windows Dockerfile 编写规范（含 free-threading 配置） |
| Entrypoint 规则 | [docker-images/devcontainer-win11/.agents/rules/entrypoint.md](docker-images/devcontainer-win11/.agents/rules/entrypoint.md) | entrypoint.ps1 编写规范 |
| 服务配置规则 | [docker-images/devcontainer-win11/.agents/rules/services.md](docker-images/devcontainer-win11/.agents/rules/services.md) | sshd/jupyter/docker dood 服务配置规范 |
| 构建测试规则 | [docker-images/devcontainer-win11/.agents/rules/build-test.md](docker-images/devcontainer-win11/.agents/rules/build-test.md) | 构建和测试规范 |

### docker-ssh-dind 应用

| 资产 | 路径 | 说明 |
|------|------|------|
| 入门指南 | [docker-images/docker-ssh-dind/.agents/README.md](docker-images/docker-ssh-dind/.agents/README.md) | docker-ssh-dind .agents/ 入口 |
| 构建测试规则 | [docker-images/docker-ssh-dind/.agents/rules/build-test.md](docker-images/docker-ssh-dind/.agents/rules/build-test.md) | 构建与测试规范 |
| Containerfile 规则 | [docker-images/docker-ssh-dind/.agents/rules/containerfile.md](docker-images/docker-ssh-dind/.agents/rules/containerfile.md) | Containerfile/Dockerfile 编写规范 |
| Entrypoint 规则 | [docker-images/docker-ssh-dind/.agents/rules/entrypoint.md](docker-images/docker-ssh-dind/.agents/rules/entrypoint.md) | 入口脚本编写规范 |

### zhujian-wudao 应用

| 资产 | 路径 | 说明 |
|------|------|------|
| 约束规范 | [ai-agents/zhujian-wudao/.agents/constraints.md](ai-agents/zhujian-wudao/.agents/constraints.md) | 竹简悟道项目约束 |
| 约定规范 | [ai-agents/zhujian-wudao/.agents/conventions.md](ai-agents/zhujian-wudao/.agents/conventions.md) | 代码与文档约定 |
| 项目说明 | [ai-agents/zhujian-wudao/.agents/project.md](ai-agents/zhujian-wudao/.agents/project.md) | 项目概述 |
| 工作流 | [ai-agents/zhujian-wudao/.agents/workflows.md](ai-agents/zhujian-wudao/.agents/workflows.md) | 工作流程规范 |
| 哲学家角色 | [ai-agents/zhujian-wudao/.agents/roles/philosopher.md](ai-agents/zhujian-wudao/.agents/roles/philosopher.md) | 哲学洞察角色定义 |
| 洞察写作指南 | [ai-agents/zhujian-wudao/.agents/roles/references/insight-writing-guide.md](ai-agents/zhujian-wudao/.agents/roles/references/insight-writing-guide.md) | 洞察文档写作规范 |
| 约束速查表 | [ai-agents/zhujian-wudao/.agents/roles/references/constraints-cheatsheet.md](ai-agents/zhujian-wudao/.agents/roles/references/constraints-cheatsheet.md) | 约束条件速查 |
| 洞察写作技能 | [ai-agents/zhujian-wudao/.agents/skills/zhujian-insight-writer/SKILL.md](ai-agents/zhujian-wudao/.agents/skills/zhujian-insight-writer/SKILL.md) | 洞察写作 Skill |
| 道家学者插画技能 | [ai-agents/zhujian-wudao/.agents/skills/dao-scholar-illustrations/SKILL.md](ai-agents/zhujian-wudao/.agents/skills/dao-scholar-illustrations/SKILL.md) | 道家风格插画 Skill |
| 产品规格 | [ai-agents/zhujian-wudao/.agents/docs/product/2026-06-17-product-spec.md](ai-agents/zhujian-wudao/.agents/docs/product/2026-06-17-product-spec.md) | 产品规格文档 |
| 洞察库索引 | [ai-agents/zhujian-wudao/.agents/docs/insights/_index.md](ai-agents/zhujian-wudao/.agents/docs/insights/_index.md) | 洞察文档索引 |
| 可迁移方法 | [ai-agents/zhujian-wudao/.agents/docs/knowledge-transfer/2026-06-17-transferable-methods.md](ai-agents/zhujian-wudao/.agents/docs/knowledge-transfer/2026-06-17-transferable-methods.md) | 可迁移方法论 |
| 可迁移模式 | [ai-agents/zhujian-wudao/.agents/docs/knowledge-transfer/2026-06-17-transferable-patterns.md](ai-agents/zhujian-wudao/.agents/docs/knowledge-transfer/2026-06-17-transferable-patterns.md) | 可复用设计模式 |

### wechat-mp-archiver 应用（dev-tools/分组）

| 资产 | 路径 | 说明 |
|------|------|------|
| 应用入口 | [dev-tools/wechat-mp-archiver/AGENTS.md](dev-tools/wechat-mp-archiver/AGENTS.md) | 应用级路由入口（启动协议 + 上下文路由表 + 10 项 P0 约束速览） |
| 入门指南 | [dev-tools/wechat-mp-archiver/.agents/README.md](dev-tools/wechat-mp-archiver/.agents/README.md) | .agents/ 资产索引 + 核心资产真源 + 父级回退链 |
| 归档管线规则 | [dev-tools/wechat-mp-archiver/.agents/rules/archive-pipeline.md](dev-tools/wechat-mp-archiver/.agents/rules/archive-pipeline.md) | 唯一规则主题：限速不可下调 / 回环绑定 / 凭证治理 / 幂等续跑 / 熔断矩阵 / 结构感知风控 / 退出码契约 / 官方接口边界 / 派生产物 / 合规落地（§1-§10） |
| 变更日志 | [dev-tools/wechat-mp-archiver/.agents/CHANGELOG.md](dev-tools/wechat-mp-archiver/.agents/CHANGELOG.md) | wechat-mp-archiver 应用变更记录 |
| 人类可读文档 | [dev-tools/wechat-mp-archiver/docs/README.md](dev-tools/wechat-mp-archiver/docs/README.md) | 文档索引（定位/快速开始/命令/运维/存储/合规 6 篇） |

### doocs-md-py 应用（根级）

| 资产 | 路径 | 说明 |
|------|------|------|
| 应用入口 | [doocs-md-py/AGENTS.md](doocs-md-py/AGENTS.md) | 应用级路由入口（启动协议 + 上下文路由表 + 12 项 P0 约束速览） |
| 入门指南 | [doocs-md-py/.agents/README.md](doocs-md-py/.agents/README.md) | .agents/ 资产索引 + 22 项核心资产真源 + 父级回退链 |
| 上游复刻纪律 | [doocs-md-py/.agents/rules/upstream-reconstruction.md](doocs-md-py/.agents/rules/upstream-reconstruction.md) | 上游基线唯一化 / 锚点注释强制 / 复刻口径三分类 / 差异台账 `D-`·`CD-` 登记 / 归一化 DOM 等价验收 / NG1-NG6 冻结（§1-§7） |
| 工程红线 | [doocs-md-py/.agents/rules/engineering-redlines.md](doocs-md-py/.agents/rules/engineering-redlines.md) | Python ≥3.14 与禁 `__future__` annotations / 8 项依赖白名单（不含 `mcp`，手写 stdio JSON-RPC 2.0）/ scikit-build-core / 命名与溯源 / 覆盖率双门禁 80·90 / 平台与落盘约束（§1-§7） |
| 渲染契约 | [doocs-md-py/.agents/rules/render-and-theme-contract.md](doocs-md-py/.agents/rules/render-and-theme-contract.md) | 无副作用与三入口共享 / 管线顺序 / 12 扩展 / 特色行为不可回退 / 主题 CSS 装配 / 黄金样例 DOM 对拍 / NFR-6 性能（§1-§8） |
| 服务端与安全 | [doocs-md-py/.agents/rules/server-api-and-security.md](doocs-md-py/.agents/rules/server-api-and-security.md) | 契约 1:1 与装配顺序 / SQLite-LWW-游标-配额 / JWT-OAuth-Origin / 分享净化与 CSP / 密钥治理与配置体检 / 上传后端门控 / 爱发电只信订单号回查（§1-§8） |
| 图床双路径 | [doocs-md-py/.agents/rules/uploaders-dual-path.md](doocs-md-py/.agents/rules/uploaders-dual-path.md) | 服务端 `/upload` 与 Web 图床两套路径辨识 / provider 注册表为数量权威 / 签名手写与测试向量 / 凭证零内置 / `formCustom` 边界（§1-§7） |
| CLI 与 MCP 契约 | [doocs-md-py/.agents/rules/cli-and-mcp-contract.md](doocs-md-py/.agents/rules/cli-and-mcp-contract.md) | `mdpy` 五子命令 / 退出码与 stdout-stderr 契约 / MCP 13 工具 1:1 / `render_markdown` 显式入参映射与双向锁定 / 选项字面值 / 数量口径更正纪律（§1-§7） |
| 变更日志 | [doocs-md-py/.agents/CHANGELOG.md](doocs-md-py/.agents/CHANGELOG.md) | doocs-md-py 应用变更记录 |
| 人类可读文档 | [doocs-md-py/docs/architecture.md](doocs-md-py/docs/architecture.md) | 工程向文档 5 篇（architecture / contract-mapping / contract-differences / build-web-dist / coverage-report-t20），暂无索引页 |

## 边界声明

| 资产 | 归属 | 可直接修改 | 说明 |
|------|------|:---:|------|
| apps/AGENTS.md | SpecWeave 主权区 | ✅ 是 | apps 区域入口路由 |
| apps/README.md | SpecWeave 主权区 | ✅ 是 | apps 目录总览 |
| apps/shared/ | SpecWeave 主权区 | ✅ 是 | 跨应用共享资源 |
| apps/tests/ | SpecWeave 主权区 | ✅ 是 | 全局测试用例 |
| apps/docker-images/ | SpecWeave 主权区 | ✅ 是 | 容器镜像类应用分组（Docker/DinD） |
| apps/containers/ | SpecWeave 主权区 | ✅ 是 | 容器镜像类应用分组（Podman rootless；jupyter-podman-rootless/client/shared/offline-delivery 四成员，组层 AGENTS.md 路由 + G1-G4 跨成员契约） |
| apps/containers/AGENTS.md | SpecWeave 主权区 | ✅ 是 | containers 组级路由入口（四成员路由表、shared 代管、G1-G4 契约） |
| apps/containers/shared/ | SpecWeave 主权区 | ✅ 是 | 组内共享包 jpman-common（连接层+只读工具；无独立 AGENTS，组层代管） |
| apps/containers/offline-delivery/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | 厂商侧离线交付链路（镜像构建 + 打包 + 冒烟）：零 Python CLI `bin/relpack` + 多产品分层 `products/<产品>/`（现有三产品 xmnn-runtime / xmflow-cli / xmnn-deploy-kit），产出客户 `release/` 交付骨架与 `artifacts/*.tar.gz`；不依赖 client/shared |
| apps/ai-agents/ | SpecWeave 主权区 | ✅ 是 | AI 应用类分组 |
| apps/dev-tools/ | SpecWeave 主权区 | ✅ 是 | 开发工具类分组 |
| apps/coach-moments-growth/ | 应用自治（遵循根规范） | ✅ 是 | 商业教练朋友圈 AI 增长系统（根级独立应用；AI 生成朋友圈内容 + 转化漏斗 + 数据追踪 + 合规保障；规格 `.trae/specs/coach-moments-growth/`） |
| apps/doocs-md-py/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | doocs/md 的 Python 3.14 复刻（根级独立应用；markdown-it-py 渲染库 + 自托管 FastAPI API + 14 家图床 + MCP Server 13 工具 + `mdpy` CLI；scikit-build-core 纯 Python 包，前端产物不入库；规格 `.trae/specs/doocs-md-py/`） |
| apps/doocs-md-py/AGENTS.md | 应用自治 | ✅ 是 | doocs-md-py 入口 |
| apps/doocs-md-py/.agents/ | 应用自治 | ✅ 是 | doocs-md-py 规范体系（6个rules文件：upstream-reconstruction/engineering-redlines/render-and-theme-contract/server-api-and-security/uploaders-dual-path/cli-and-mcp-contract） |
| apps/doocs-md-py/README.md | 应用自治 | ✅ 是 | doocs-md-py 应用说明书（功能矩阵/快速开始/CLI/配置全表/图床/MCP/许可与来源） |
| apps/doocs-md-py/docs/ | 应用自治 | ✅ 是 | doocs-md-py 工程向文档（architecture / contract-mapping / contract-differences / build-web-dist / coverage-report-t20 五篇） |
| apps/jieban-zhilv-mp/ | 应用自治（遵循根规范） | ✅ 是 | 结伴之旅 · 活动报名微信小程序（微信原生 + WorkBuddy 云服务：活动首页/活动详情/在线报名/报名记录/发起活动/我的活动六页 + 微信授权登录 + 云端数据库 + 云端存储图片；写入全部收敛到 SECURITY DEFINER RPC，客户端两表仅 SELECT，人数口径按 `sum(companions)`；规格 `.trae/specs/jieban-zhilv-mp/`） |
| apps/daode-masterxiong/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | 道德大师兄 · 品牌规范层（README 品牌入口说明 + AGENTS.md 路由索引 + .agents/rules/ 两份规范：brand-redlines 18 条红线、content-guidelines 内容规范；产品设计文档在产品站 `projects/daoapps.github.io/doc/jieban/design/`） |
| apps/daode-masterxiong/AGENTS.md | 应用自治 | ✅ 是 | daode-masterxiong 入口（项目身份 + 文件地图 + 路由索引 + P0 约束速览） |
| apps/daode-masterxiong/.agents/ | 应用自治 | ✅ 是 | daode-masterxiong 规范体系（rules/brand-redlines.md、rules/content-guidelines.md） |
| apps/samples/ | SpecWeave 主权区 | ✅ 是 | 示例/原型类分组 |
| apps/containers/jupyter-podman-rootless/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | Podman rootless Jupyter开发容器（Python 3.14t + Miniforge3 + SSH + rootless Podman + OMLMD/OLOT + Toolbx透传，invoke管理，三层后端自动降级） |
| apps/containers/jupyter-podman-rootless/AGENTS.md | 应用自治 | ✅ 是 | jupyter-podman-rootless 入口 |
| apps/containers/jupyter-podman-rootless/.agents/ | 应用自治 | ✅ 是 | jupyter-podman-rootless 规范体系（7个rules文件：containerfile/entrypoint/services/compose/invoke-tasks/ml-models/build-test） |
| apps/containers/jupyter-podman-rootless/docs/ | 应用自治 | ✅ 是 | jupyter-podman-rootless 人类可读文档（18个原子化文档+索引） |
| apps/containers/client/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | jupyter-podman-rootless 镜像消费端：podman-py 加载 tar.gz、invoke load/run/stop/status/clean 命令、SDK 优先 CLI fallback、rootless 三必需参数内置；含 `env.*` 容器内自举命名空间；含 opt-in `quant.*` podman-compose 工作负载栈（onnx-quantized 量化叠加层）；含 opt-in `native.*` 开发/打包栈（overlays/native-dev，源码挂载调试 + Nuitka 打 xmnn whl） |
| apps/containers/client/AGENTS.md | 应用自治 | ✅ 是 | client 入口 |
| apps/containers/client/.agents/ | 应用自治 | ✅ 是 | client 规范体系（invoke-tasks/sdk-connection/windows-wsl/quant-overlay/native-overlay/monetize-overlay 6个rules文件） |
| apps/docker-images/devcontainer-base/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | 全功能开发容器（Ubuntu，SSH+Docker+Podman+Jupyter，supervisord管理） |
| apps/docker-images/devcontainer-base/AGENTS.md | 应用自治 | ✅ 是 | devcontainer-base 入口 |
| apps/docker-images/devcontainer-win11/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | Windows 11 开发容器（Server Core 2022，SSH+Docker DooD+Jupyter，PowerShell管理，Python 3.14 cp314t free-threading） |
| apps/docker-images/devcontainer-win11/AGENTS.md | 应用自治 | ✅ 是 | devcontainer-win11 入口 |
| apps/docker-images/devcontainer-win11/.agents/ | 应用自治 | ✅ 是 | devcontainer-win11 规范体系（Dockerfile/entrypoint/services/build-test规则） |
| apps/docker-images/docker-ssh-dind/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | Docker SSH DinD 环境 |
| apps/docker-images/docker-ssh-dind/AGENTS.md | 应用自治 | ✅ 是 | docker-ssh-dind 入口 |
| apps/docker-images/docker-ssh-dind/.agents/ | 应用自治 | ✅ 是 | docker-ssh-dind 规范体系 |
| apps/docker-images/jupyter-ssh-base/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | Jupyter SSH 基础镜像 |
| apps/docker-images/jupyter-ssh-base/AGENTS.md | 应用自治 | ✅ 是 | jupyter-ssh-base 入口 |
| apps/docker-images/pytorch-base/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | PyTorch 基础环境镜像 |
| apps/docker-images/pytorch-base/AGENTS.md | 应用自治 | ✅ 是 | pytorch-base 入口 |
| apps/docker-images/caffe-ffi-jupyter/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | Caffe-FFI Jupyter 开发环境 |
| apps/docker-images/caffe-ffi-jupyter/AGENTS.md | 应用自治 | ✅ 是 | caffe-ffi-jupyter 入口 |
| apps/docker-images/caffe-ffi-cross/ | 应用自治（遵循根规范） | ✅ 是 | Caffe-FFI 交叉编译 |
| apps/docker-images/xmnn-runtime/ | 应用自治（遵循根规范） | ✅ 是 | XMNN 运行时环境 |
| apps/inurl-byok-token-hub/ | 应用自治（遵循根规范） | ✅ 是 | BYOK 统一令牌枢纽复刻（E2EE 密钥保险库 + 19 策略别名路由 + 5 档压缩 + 三协议本地代理 + 健康熔断/用量计费；仅回环监听、单实例文件锁、落盘无明文密钥；规格 `.trae/specs/inurl-byok-token-hub/`） |
| apps/admin-console/ | 应用自治（遵循根规范） | ✅ 是 | 通用内容管理后台（Supabase Postgres 七表 + Storage；Python 3.14 零第三方依赖 ASGI；零构建响应式前端；Vercel 部署；规格 `.trae/specs/admin-console/`） |
| apps/travel-planner/ | 应用自治（遵循根规范） | ✅ 是 | 旅行规划工作台（多行程编排/预算/打包清单/导入导出 + BYOK AI 行程草稿；零数据库、仅回环监听、CSRF+Origin+单实例锁、原子写+滚动备份；运行时数据只写 playground/travel-planner/data/；规格 `.trae/specs/travel-planner/`） |
| apps/ai-agents/zhujian-wudao/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | 竹简悟道项目 |
| apps/ai-agents/zhujian-wudao/AGENTS.md | 应用自治 | ✅ 是 | zhujian-wudao 入口 |
| apps/ai-agents/zhujian-wudao/.agents/ | 应用自治 | ✅ 是 | zhujian-wudao 规范体系 |
| apps/ai-agents/ai-code-assistant/ | 应用自治（遵循根规范） | ✅ 是 | AI 代码助手应用 |
| apps/ai-agents/personal-info-butler/ | 应用自治（遵循根规范） | ✅ 是 | 个人信息管家 Agent（`doc/` Sphinx 静态站（GitHub Pages）+ `src/info_butler/` Python 3.14 FastAPI 云端 API（Docker）；Supabase 云端存储 + OpenAI 兼容大模型，未配置时自动降级为启发式/统计直出；`schema.sql` 定义 items/item_links/summaries 三表；发布链路 `.github/workflows/personal-info-butler-pages.yml`（gates→build→deploy） |
| apps/ai-agents/support-agent/ | 应用自治（遵循根规范） | ✅ 是 | 智能客服 Agent（`api/index.py` 导出 ASGI 应用 + `web/` 零构建前端（客服端/管理后台）；Supabase 云端五表持久化 + 内存降级，大模型走 OpenAI 兼容协议并支持页面 BYOK；意图识别规则快判 + 大模型兜底，无法解决自动建工单转人工；`schema.sql` 定义 cs_sessions/cs_messages/cs_feedback/cs_tickets/cs_faq；Vercel 部署，`.python-version` 固定 Python 3.14，部署前在控制台配置 `SUPABASE_URL`/`SUPABASE_SERVICE_ROLE_KEY`/`LLM_API_KEY`/`ADMIN_TOKEN`） |
| apps/ai-agents/okf-knowledge-qa/ | 应用自治（遵循根规范） | ✅ 是 | OKF 知识库问答 Agent（`app.py` 导出 ASGI 应用 + `static/` 零构建前端；SQLite FTS5 trigram 中文检索，索引 `data/knowledge.db` 由部署时 `buildCommand` 现场构建、不入版本库；大模型走 OpenAI 兼容协议（`LLM_BASE_URL`/`LLM_API_KEY`/`LLM_MODEL`），未配置时降级为原文片段直出；`.python-version` 固定 Python 3.14；Spec Mode 产物见 `.trae/specs/okf-wiki-ecosystem/okf-knowledge-qa/`；部署命令 `vercel deploy --prod --yes --archive=tgz`——tgz 用于绕开免费版 5000 文件数上限） |
| apps/ai-agents/langgraph-commerce-poc/ | 应用自治（遵循根规范） | ✅ 是 | LangGraph 商业化 PoC（StateGraph 双节点 + MemorySaver 会话持久化 + DeepSeek 接入；无 Key 演示模式；`langgraph-poc` CLI；配套选型报告 docs/retrospective/reports/competitive-analysis/retrospective-python-agent-framework-selection-20261021/） |
| apps/ai-agents/eve-minimal-agent/ | 应用自治（遵循根规范） | ✅ 是 | Vercel Eve 最小可运行 Agent 示例 |
| apps/dev-tools/camera-power-controller/ | 应用自治（遵循根规范） | ✅ 是 | 摄像头电源控制工具 |
| apps/dev-tools/prompt_extraction/ | 应用自治（遵循根规范） | ✅ 是 | 提示词提取工具 |
| apps/dev-tools/wechat-mp-archiver/ | 应用自治（有自身 AGENTS.md） | ✅ 是 | 微信公众号全量内容归档工具（采集适配器分层 + SQLite 五表状态机 + 保守限速；规格见 `.trae/specs/wechat-mp-content-archiver/`，方案见 `docs/knowledge/operations/wechat-mp-full-archive-solution.md`） |
| apps/dev-tools/wechat-mp-archiver/AGENTS.md | 应用自治 | ✅ 是 | wechat-mp-archiver 入口 |
| apps/dev-tools/wechat-mp-archiver/.agents/ | 应用自治 | ✅ 是 | wechat-mp-archiver 规范体系（1个rules文件：archive-pipeline） |
| apps/dev-tools/wechat-mp-archiver/docs/ | 应用自治 | ✅ 是 | wechat-mp-archiver 人类可读文档（6个原子化文档+索引） |
| apps/dev-tools/zhihu-checkin-hub/ | 应用自治（遵循根规范） | ✅ 是 | 知乎打卡工作台（FastAPI + Jinja2 本地 Web；tracker/打卡/记录/草稿/固定门/半自动发布；零数据库，运行时数据只写工作区 `local/`；无 AI 生成、无账号凭证、仅监听 127.0.0.1，CSRF + Origin 白名单 + 单实例文件锁；规格 `.trae/specs/zhihu-checkin-hub/`） |
| apps/dev-tools/openkylin-wsl-devkit/ | 应用自治（遵循根规范） | ✅ 是 | openKylin WSL 开发工具包（`okw` CLI：WSL 发行版管理 + 五步验收 + deb/dput 脚手架 + 知识库参考 + rootless Podman 预检/安装/验收（install 需 --yes，verify 默认只读、--smoke-image 固定 --pull=never）+ AI 栈本地离线 OCR 预检/安装/验收（ai install 需 --yes，verify --smoke-ocr 仅本地图片，不碰密钥/模型/ollama/Gen2）+ 桌面 UKUI（xrdp/WSL）启动/预检/补齐/验收（desktop launch 启动发行版→等端口→拉起 mstsc；install 需 --yes 且仅作用于已预装桌面镜像、补齐 ~/.xsession 看门狗，不装桌面套件/不改源/不改 wsl.conf，verify 附加 Windows 侧回环端口）；零第三方运行时依赖，WSL 调用统一封装、默认星标保护、unregister 二次确认；规格 `.trae/specs/openkylin-wsl-devkit/`、`.trae/specs/infra-env/extend-okw-openkylin-podman/`、`.trae/specs/infra-env/extend-okw-openkylin-ai/`、`.trae/specs/infra-env/extend-okw-openkylin-desktop/`） |
| apps/dev-tools/agent-workspace-starter/ | 应用自治（遵循根规范） | ✅ 是 | 智能体工作区起步套件（对外运营 · 9.9 元 / 60 分钟上手：starter 最小化套件 40 文件 + 教程 + 演练 + 自检脚本 + 装载门面；许可见 starter/LICENSE-NOTICE.md；规格 `.trae/specs/workspace-governance/create-agent-workspace-starter/`） |
| apps/samples/cow-demo/ | 应用自治（遵循根规范） | ✅ 是 | 零拷贝COW读写分离模式C++示例框架 |
| apps/samples/short-video-site/ | 应用自治（遵循根规范） | ✅ 是 | ReelVibe 短视频网站（AI全流程开发Demo） |
| apps/samples/designer-portfolio/ | 应用自治（遵循根规范） | ✅ 是 | 设计师作品集静态网站（纯HTML/CSS/JS + GSAP CDN，零构建Demo，首页+4个项目详情页） |
| apps/samples/mobile-design-tokens/ | 应用自治（遵循根规范） | ✅ 是 | 移动端 Design Token 工作台（零构建：index.html + styles/tokens.css（Token 真源）+ styles/app.css + scripts/tokens.js（数据源）+ scripts/app.js；明暗 Mode 切换、搜索、复制、导出） |
| apps/samples/dao-survival-guide/ | 应用自治（遵循根规范） | ✅ 是 | 大道极简生存指南（七条判据）交互应用（零构建：index.html + styles.css + app.js；判牍式七问盖印 + 分层判状 + 最短版本表；源 `projects/awesome-okf-xs/doc/bundles/guoxue/laozi/dao-san-triads/concepts/04-survival-guide.md`） |
| apps/samples/maitian-bakehouse/ | 应用自治（遵循根规范） | ✅ 是 | 麦田烘焙 · 烘焙工作室展示网页（零构建：index.html + styles.css + script.js + README.md；温馨文艺落地页，首屏大图/招牌产品/品牌故事/顾客好评/联系地址，手写体标题 + 奶油棕配色 + 内联 SVG 插画占位） |
| apps/samples/worker-ledger/ | 应用自治（遵循根规范） | ✅ 是 | 打工人小账本 · 离线个人工作台（零构建单文件：index.html + README.md；真实时薪/10秒记账/月度总结/自由基金/SVG 存款曲线/情景模拟，localStorage + JSON 导入导出，奶油薄荷手账风） |
| apps/samples/zleap-workspace-first-prototype/ | 应用自治（遵循根规范） | ✅ 是 | 工作区首个原型（多模型路由） |
| apps/samples/serial-camera-controller/ | 应用自治（遵循根规范） | ✅ 是 | 串口控制USB摄像头抓图/录像（CH340+OpenCV+pyserial，双协议三线程架构） |
| apps/samples/study-goal-hub/ | 应用自治（遵循根规范） | ✅ 是 | 学习目标管理台（零构建单文件 `index.html` + README；纯前端，数据只落 `localStorage['study-goal-hub.v3']`，无外部库、无网络请求、断网可用） |

> **与 projects/vendor 的本质区别**：apps/ 下的所有资产都标记为「✅ 可直接修改」，因为它们都是主仓库的一部分；而 projects/vendor 是 git submodule，标记为「❌ 不可直接修改」。

## 跨应用调用规范

SpecWeave 智能体需要跨 apps 区域调用其他应用资源时：

1. **定位**：通过本文件的「应用路由表」和「可用资产索引」找到目标路径
2. **进入**：若目标应用有自身的 AGENTS.md，读取并遵循其启动协议；若无则直接遵循根规范
3. **执行**：按目标应用的规范执行任务——**可直接读取和修改文件**（与 projects/vendor 不同）
4. **共享资源**：通用共享资源优先放置在 `apps/shared/` 目录
5. **不重复**：相同功能不要在多个应用重复实现，优先抽取到 `apps/shared/` 或根 `.agents/scripts/`

## 异常处理分支

| 异常场景 | 流程图节点 | 触发条件 | 处理方式 |
|----------|-----------|----------|----------|
| 未知应用 | 应用路由表 | 路由表无匹配项 | 确认是否为新增应用；若否，回退到 SpecWeave 主权区路由并提示路径可能有误 |
| 应用 AGENTS.md 读取失败 | 第三层入口 | 读取应用 AGENTS.md 失败或文件不存在 | 回退到直接遵循根 .agents/ 规范执行；可直接修复或补充 AGENTS.md（因为在主仓库内） |
| 需要跨应用资源 | 步骤 4 执行 | 当前应用需要其他应用的资源 | 按「跨应用调用规范」访问目标应用；通用资源优先抽取到 `apps/shared/` |

**通用回退原则**：任何异常无法在应用自治范围内解决时，可直接在主仓库内修复（因为 apps/ 不是 submodule），或回退到 apps/AGENTS.md 层重新路由。与 projects/vendor 不同，apps/ 内的问题可以直接本地解决，不需要反馈给外部团队。

## 新增应用说明

在 apps/ 下新增应用时遵循以下规则：

1. **直接创建目录**：apps/ 是主仓库的一部分，直接 `mkdir apps/<new-app>` 即可，不需要 git submodule 操作
2. **何时需要创建 AGENTS.md**：当应用需要自己的 `.agents/` 目录（包含独立的 roles/rules/skills/workflows 等规范体系）时，才需要创建 `apps/<new-app>/AGENTS.md`
3. **无需 AGENTS.md 的场景**：简单工具、单脚本应用、测试目录等，直接遵循根 .agents/ 规范即可，不需要创建独立的 AGENTS.md
4. **更新路由表**：新增应用后，更新本文件的「应用路由表」，添加对应条目
5. **README.md**：建议为每个应用添加 README.md 说明用途

```bash
# 新增简单应用（无需 AGENTS.md）
mkdir apps/<new-app>
# 直接开发，遵循根 .agents/ 规范

# 新增需要独立规范体系的应用（有 .agents/）
mkdir apps/<new-app>
mkdir apps/<new-app>/.agents
# 创建 apps/<new-app>/.agents/ 下的规范文件
# 创建 apps/<new-app>/AGENTS.md 作为入口
# 更新本文件的应用路由表
```

## 参考链接

- [SpecWeave 根 AGENTS.md](../AGENTS.md) — 主权区入口
- [projects/AGENTS.md](../projects/AGENTS.md) — projects 区域入口路由（git submodule 第一方子项目）
- [vendor/AGENTS.md](../vendor/AGENTS.md) — vendor 区域入口路由（git submodule 第三方依赖）
- [apps/README.md](README.md) — apps 目录总览

> AI生成