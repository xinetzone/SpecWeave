# Specs 全局执行看板

> 本目录是 SpecWeave 项目所有规格文档（spec）的指挥中心，按 13 大主题分类组织。本文档由 docgen（C-6）于 **2026-12-15** 自动生成；详细 spec 列表见各主题 README。

---

## 📊 全局状态总览

| 分区 | Spec 数 | 已完成 | 进行中 | 待启动 | 看板 |
|---|---|---|---|---|---|
| [core-foundation](./core-foundation/README.md) | 20 | 18 | 1 | 1 | 🔧 [查看](./core-foundation/README.md) |
| [roles-governance](./roles-governance/README.md) | 9 | 9 | 0 | 0 | ✅ [查看](./roles-governance/README.md) |
| [standards-tools](./standards-tools/README.md) | 51 | 41 | 3 | 7 | 🔧 [查看](./standards-tools/README.md) |
| [readme-branding](./readme-branding/README.md) | 4 | 4 | 0 | 0 | ✅ [查看](./readme-branding/README.md) |
| [docs-restructure](./docs-restructure/README.md) | 16 | 9 | 4 | 3 | 🔧 [查看](./docs-restructure/README.md) |
| [retrospectives-insights](./retrospectives-insights/README.md) | 177 | 143 | 16 | 18 | 🔧 [查看](./retrospectives-insights/README.md) |
| [migration-archival](./migration-archival/README.md) | 15 | 13 | 1 | 1 | 🔧 [查看](./migration-archival/README.md) |
| [okf-wiki-ecosystem](./okf-wiki-ecosystem/README.md) | 238 | 113 | 18 | 107 | 🔧 [查看](./okf-wiki-ecosystem/README.md) |
| [classics-knowledge](./classics-knowledge/README.md) | 49 | 28 | 1 | 20 | 🔧 [查看](./classics-knowledge/README.md) |
| [caffe-framework](./caffe-framework/README.md) | 44 | 33 | 6 | 5 | 🔧 [查看](./caffe-framework/README.md) |
| [xmnn-packaging](./xmnn-packaging/README.md) | 40 | 22 | 9 | 9 | 🔧 [查看](./xmnn-packaging/README.md) |
| [workspace-governance](./workspace-governance/README.md) | 31 | 20 | 2 | 9 | 🔧 [查看](./workspace-governance/README.md) |
| [infra-env](./infra-env/README.md) | 35 | 15 | 2 | 18 | 🔧 [查看](./infra-env/README.md) |
| admin-console | 1 | 0 | 0 | 1 | 📋 &mdash; |
| agent-framework-selection-2026-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| agent-knowledge-base-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| ai-solo-company-truth-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| bytedance-ai-consolidation-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| classic-text-video-teardown | 1 | 1 | 0 | 0 | ✅ &mdash; |
| claude-agent-sdk-production-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| claude-model-selection-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| coach-moments-growth | 1 | 1 | 0 | 0 | ✅ &mdash; |
| coding-harness-general-purpose-agents-okf-wiki | 1 | 0 | 1 | 0 | 📋 &mdash; |
| craft-anything-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| create-miaowu-bounty-plaza-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| create-miaowu-docs-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| create-miaowu-skill-navigator | 1 | 0 | 0 | 1 | 📋 &mdash; |
| create-monetization-direction-okf-wiki | 1 | 1 | 0 | 0 | ✅ &mdash; |
| create-zhihu-monetization-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| create-zhihu-monetization-workspace | 1 | 1 | 0 | 0 | ✅ &mdash; |
| creatorhub-blog-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| cubesandbox | 0 | 0 | 0 | 0 | ✅ &mdash; |
| daoapps-product | 1 | 0 | 0 | 1 | 📋 &mdash; |
| designer-rsi-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| digital-economy-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| docs-as-product-api | 1 | 0 | 0 | 1 | 📋 &mdash; |
| doocs-md-py | 1 | 0 | 0 | 1 | 📋 &mdash; |
| financial-economics-okf-wiki | 1 | 0 | 1 | 0 | 📋 &mdash; |
| hwe-bench-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| inurl-byok-token-hub | 1 | 0 | 0 | 1 | 📋 &mdash; |
| jieban-zhilv-mp | 1 | 0 | 0 | 1 | 📋 &mdash; |
| kylin-agent-runtime-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| life-workbench | 1 | 0 | 0 | 1 | 📋 &mdash; |
| magi-2-okf-wiki | 1 | 0 | 1 | 0 | 📋 &mdash; |
| mcubuddy-ai-debug-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| microsoft-agent-framework-okf-wiki | 1 | 1 | 0 | 0 | ✅ &mdash; |
| mini-swe-agent-okf-wiki | 1 | 0 | 1 | 0 | 📋 &mdash; |
| okw-cli-restructure | 1 | 0 | 0 | 1 | 📋 &mdash; |
| openkylin-wsl-devkit | 1 | 0 | 0 | 1 | 📋 &mdash; |
| opensource-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| opentpu-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| plane-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| sag-wiki-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| seed-audio-1-5-okf-wiki | 1 | 0 | 1 | 0 | 📋 &mdash; |
| sphinx-agent-dev-pbl | 7 | 0 | 0 | 7 | 📋 &mdash; |
| sync-upstream-delta | 1 | 1 | 0 | 0 | ✅ &mdash; |
| travel-planner | 1 | 0 | 0 | 1 | 📋 &mdash; |
| univer-office-sdk-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| vibeknow-cli-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| wechat-cloudrun-okf-wiki | 0 | 0 | 0 | 0 | ✅ &mdash; |
| wechat-mp-content-archiver | 1 | 0 | 0 | 1 | 📋 &mdash; |
| xuan-compose-refactor | 1 | 0 | 0 | 1 | 📋 &mdash; |
| zhenxuqiu-course-site | 1 | 1 | 0 | 0 | ✅ &mdash; |
| zhihu-ai-science-workshop-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| zhihu-big-tech-pontzi-okf-wiki | 1 | 0 | 0 | 1 | 📋 &mdash; |
| zhihu-checkin-hub | 1 | 0 | 0 | 1 | 📋 &mdash; |
| **合计** | **776** | **475** | **68** | **233** | &mdash; |

**状态**：✓ 已完成 ｜ ! 进行中 ｜ ? 待启动 ｜ — 无 metadata

---

## 📁 主题索引

> 各主题执行看板详见对应 README，按编号进入查看完整 spec 列表。

1. [core-foundation](./core-foundation/README.md) — 20 spec：项目核心基础设施、系统架构、核心功能模块的创建与配置类 spec
2. [roles-governance](./roles-governance/README.md) — 9 spec：智能体角色定义扩展、权限标记、治理规则体系、索引同步相关 spec
3. [standards-tools](./standards-tools/README.md) — 51 spec：文档编写标准、命名规范、自动化检查/验证工具、IDE 适配优化相关 spec
4. [readme-branding](./readme-branding/README.md) — 4 spec：对外展示窗口演进、品牌定位词选型、蓝图与场景展示相关 spec
5. [docs-restructure](./docs-restructure/README.md) — 16 spec：已有文档原子化拆分、主题分类、目录重构、重复消除、命名统一等结构性整理 spec
6. [retrospectives-insights](./retrospectives-insights/README.md) — 177 spec：已完成任务/项目系统性复盘、问题诊断、经验萃取、方法论分析的 spec
7. [migration-archival](./migration-archival/README.md) — 15 spec：外部内容引入、沙箱治理、历史项目迁移、归档体系建立相关 spec
8. [okf-wiki-ecosystem](./okf-wiki-ecosystem/README.md) — 238 spec：外部源码、官方文档、博客文章的知识化转译（OKF 知识包/Wiki 教程）spec
9. [classics-knowledge](./classics-knowledge/README.md) — 49 spec：中西方典籍、道家/中医/数理经典的知识化工程 spec
10. [caffe-framework](./caffe-framework/README.md) — 44 spec：Caffe FFI、pycaffe、算子实现、Docker 镜像与性能优化 spec
11. [xmnn-packaging](./xmnn-packaging/README.md) — 40 spec：wheel 构建、Nuitka 打包、运行时镜像、模型精度验证 spec
12. [workspace-governance](./workspace-governance/README.md) — 31 spec：目录重组、规范整合、子项目管理、工作区模板萃取 spec
13. [infra-env](./infra-env/README.md) — 35 spec：Docker/devcontainer/conda/Jupyter 环境搭建与运维 spec
14. admin-console — 1 spec：
15. agent-framework-selection-2026-okf-wiki — 1 spec：
16. agent-knowledge-base-okf-wiki — 0 spec：
17. ai-solo-company-truth-okf-wiki — 1 spec：
18. bytedance-ai-consolidation-okf-wiki — 1 spec：
19. classic-text-video-teardown — 1 spec：
20. claude-agent-sdk-production-okf-wiki — 0 spec：
21. claude-model-selection-okf-wiki — 0 spec：
22. coach-moments-growth — 1 spec：
23. coding-harness-general-purpose-agents-okf-wiki — 1 spec：
24. craft-anything-okf-wiki — 0 spec：
25. create-miaowu-bounty-plaza-okf-wiki — 1 spec：
26. create-miaowu-docs-okf-wiki — 1 spec：
27. create-miaowu-skill-navigator — 1 spec：
28. create-monetization-direction-okf-wiki — 1 spec：
29. create-zhihu-monetization-okf-wiki — 1 spec：
30. create-zhihu-monetization-workspace — 1 spec：
31. creatorhub-blog-okf-wiki — 1 spec：
32. cubesandbox — 0 spec：
33. daoapps-product — 1 spec：
34. designer-rsi-okf-wiki — 0 spec：
35. digital-economy-okf-wiki — 1 spec：
36. docs-as-product-api — 1 spec：
37. doocs-md-py — 1 spec：
38. financial-economics-okf-wiki — 1 spec：
39. hwe-bench-okf-wiki — 1 spec：
40. inurl-byok-token-hub — 1 spec：
41. jieban-zhilv-mp — 1 spec：
42. kylin-agent-runtime-okf-wiki — 1 spec：
43. life-workbench — 1 spec：
44. magi-2-okf-wiki — 1 spec：
45. mcubuddy-ai-debug-okf-wiki — 0 spec：
46. microsoft-agent-framework-okf-wiki — 1 spec：
47. mini-swe-agent-okf-wiki — 1 spec：
48. okw-cli-restructure — 1 spec：
49. openkylin-wsl-devkit — 1 spec：
50. opensource-okf-wiki — 1 spec：
51. opentpu-okf-wiki — 1 spec：
52. plane-okf-wiki — 0 spec：
53. sag-wiki-okf-wiki — 0 spec：
54. seed-audio-1-5-okf-wiki — 1 spec：
55. sphinx-agent-dev-pbl — 7 spec：
56. sync-upstream-delta — 1 spec：
57. travel-planner — 1 spec：
58. univer-office-sdk-okf-wiki — 0 spec：
59. vibeknow-cli-okf-wiki — 0 spec：
60. wechat-cloudrun-okf-wiki — 0 spec：
61. wechat-mp-content-archiver — 1 spec：
62. xuan-compose-refactor — 1 spec：
63. zhenxuqiu-course-site — 1 spec：
64. zhihu-ai-science-workshop-okf-wiki — 1 spec：
65. zhihu-big-tech-pontzi-okf-wiki — 1 spec：
66. zhihu-checkin-hub — 1 spec：

## 📆 新增 Spec 指南

1. **选择主题**：判断归属 13 大主题之一；跨主题的优先归入最相关主题。
2. **查重**：在对应主题目录下检索是否已有相近 spec，避免近名重复（见 C-5 查重脚本）。
3. **命名**：kebab-case，语义化描述，参考现有命名（如 create-*-wiki-tutorial）。
4. **创建三件套**：spec.md（YAML frontmatter 含 status/title）+ tasks.md + review.md（独立审查清单）。产物命名与结构以 .agents/skills/TRAE-spec-mode/SKILL.md 为唯一权威依据，禁止使用 checklist.md 等非规范命名。
5. **更新看板**：运行 `python .agents/scripts/docs-metadata/docgen.py theme-dashboards` 刷新主题看板，运行 `python .agents/scripts/docs-metadata/docgen.py update-spec-readme` 刷新全局总览。

*本看板由 docgen（C-6）于 2026-12-15 生成，后续自动维护。*
