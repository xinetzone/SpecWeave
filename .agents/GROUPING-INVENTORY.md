---
id: "agents-grouping-inventory"
title: ".agents 二级分组全量映射"
source: "GROUPING.md"
x-toml-ref: "../.meta/toml/.agents/GROUPING-INVENTORY.toml"
---
# .agents 二级分组全量映射

> 本文件由 `scripts/spec-planning/generate-agents-grouping.py` 生成，禁止手工编辑。
> 它只登记**一级条目**，不移动文件，也不替代 `capability-registry/` 的能力详情。
> 名称规则用于稳定分桶；`other` 表示尚无可机械复用的可靠语义规则，不代表无价值。

## 1. 覆盖口径

| 指标 | 数量 | 说明 |
|---|---:|---|
| 技能目录 | 269 | `skills/` 一级子目录 |
| 技能 SKILL.md | 268 | 一级技能目录内的 `SKILL.md` |
| 脚本根级文件 | 8 | `scripts/` 一级文件，含运行时文件 |
| 脚本一级子目录 | 30 | 不递归展开 |

验收不变量：每个一级技能目录与脚本一级条目恰好出现一次；`runtime` 只表示可再生成的运行时产物。

## 2. 技能目录七族

| 族 | 数量 |
|---|---:|
| `*-cmd` 命令门面 | 31 |
| 治理 / 自检 | 49 |
| 文档 / 内容体裁 | 22 |
| `*-design` 设计库 | 20 |
| 第三方平台 / 框架 | 19 |
| `local-*` 本机能力 | 10 |
| 其他 / 待人工归类 | 118 |

### `*-cmd` 命令门面（31）

| 目录 | 入口 |
|---|---|
| `aiworks-deploy-cmd` | [SKILL.md](skills/aiworks-deploy-cmd/SKILL.md) |
| `atomic-commit-cmd` | [SKILL.md](skills/atomic-commit-cmd/SKILL.md) |
| `atomization-cmd` | [SKILL.md](skills/atomization-cmd/SKILL.md) |
| `atomization-finalize-cmd` | [SKILL.md](skills/atomization-finalize-cmd/SKILL.md) |
| `check-duplication-cmd` | [SKILL.md](skills/check-duplication-cmd/SKILL.md) |
| `ci-check-cmd` | [SKILL.md](skills/ci-check-cmd/SKILL.md) |
| `collect-api-decouple-cmd` | [SKILL.md](skills/collect-api-decouple-cmd/SKILL.md) |
| `docgen-cmd` | [SKILL.md](skills/docgen-cmd/SKILL.md) |
| `docker-cache-cmd` | [SKILL.md](skills/docker-cache-cmd/SKILL.md) |
| `docker-wsl-bridge-cmd` | [SKILL.md](skills/docker-wsl-bridge-cmd/SKILL.md) |
| `docs-as-product-cmd` | [SKILL.md](skills/docs-as-product-cmd/SKILL.md) |
| `docs-ia-regroup-cmd` | [SKILL.md](skills/docs-ia-regroup-cmd/SKILL.md) |
| `embedded-page-submit-cmd` | [SKILL.md](skills/embedded-page-submit-cmd/SKILL.md) |
| `export-report-cmd` | [SKILL.md](skills/export-report-cmd/SKILL.md) |
| `extraction-cmd` | [SKILL.md](skills/extraction-cmd/SKILL.md) |
| `github-org-bootstrap-cmd` | [SKILL.md](skills/github-org-bootstrap-cmd/SKILL.md) |
| `insight-cmd` | [SKILL.md](skills/insight-cmd/SKILL.md) |
| `link-check-cmd` | [SKILL.md](skills/link-check-cmd/SKILL.md) |
| `loop-engineering-cmd` | [SKILL.md](skills/loop-engineering-cmd/SKILL.md) |
| `mermaid-cmd` | [SKILL.md](skills/mermaid-cmd/SKILL.md) |
| `qibu-story-cmd` | [SKILL.md](skills/qibu-story-cmd/SKILL.md) |
| `retro-to-assets-cmd` | [SKILL.md](skills/retro-to-assets-cmd/SKILL.md) |
| `retrospective-cmd` | [SKILL.md](skills/retrospective-cmd/SKILL.md) |
| `seven-concepts-cmd` | [SKILL.md](skills/seven-concepts-cmd/SKILL.md) |
| `sovereign-rollout-cmd` | [SKILL.md](skills/sovereign-rollout-cmd/SKILL.md) |
| `submodule-atomization-finalize-cmd` | [SKILL.md](skills/submodule-atomization-finalize-cmd/SKILL.md) |
| `token-optimize-cmd` | [SKILL.md](skills/token-optimize-cmd/SKILL.md) |
| `wechat-multi-platform-verify-cmd` | [SKILL.md](skills/wechat-multi-platform-verify-cmd/SKILL.md) |
| `wsl-ops-cmd` | [SKILL.md](skills/wsl-ops-cmd/SKILL.md) |
| `wsl-vhdx-compact-cmd` | [SKILL.md](skills/wsl-vhdx-compact-cmd/SKILL.md) |
| `zhihu-article-publish-cmd` | [SKILL.md](skills/zhihu-article-publish-cmd/SKILL.md) |

### 治理 / 自检（49）

| 目录 | 入口 |
|---|---|
| `artifact-consistency-audit` | [SKILL.md](skills/artifact-consistency-audit/SKILL.md) |
| `bundled-script-exit-code-ambiguity` | [SKILL.md](skills/bundled-script-exit-code-ambiguity/SKILL.md) |
| `byted-mediakit-shared` | [SKILL.md](skills/byted-mediakit-shared/SKILL.md) |
| `chat-session-evidence-audit` | [SKILL.md](skills/chat-session-evidence-audit/SKILL.md) |
| `ci-gate-effectiveness-audit` | [SKILL.md](skills/ci-gate-effectiveness-audit/SKILL.md) |
| `ci-run-failure-triage` | [SKILL.md](skills/ci-run-failure-triage/SKILL.md) |
| `criteria-trust-check` | [SKILL.md](skills/criteria-trust-check/SKILL.md) |
| `cross-period-retro-drift` | [SKILL.md](skills/cross-period-retro-drift/SKILL.md) |
| `declared-consistency-fix` | [SKILL.md](skills/declared-consistency-fix/SKILL.md) |
| `generation-surplus-content-gate` | [SKILL.md](skills/generation-surplus-content-gate/SKILL.md) |
| `human-agent-shared-env` | [SKILL.md](skills/human-agent-shared-env/SKILL.md) |
| `knowledge-bundle-naming-audit` | [SKILL.md](skills/knowledge-bundle-naming-audit/SKILL.md) |
| `knowledge-graph-generator` | [SKILL.md](skills/knowledge-graph-generator/SKILL.md) |
| `meoo-skill-publish` | [SKILL.md](skills/meoo-skill-publish/SKILL.md) |
| `native-skill-surface-registration` | [SKILL.md](skills/native-skill-surface-registration/SKILL.md) |
| `platform-review-precheck` | [SKILL.md](skills/platform-review-precheck/SKILL.md) |
| `react-native-skills` | [SKILL.md](skills/react-native-skills/SKILL.md) |
| `readonly-submodule-audit-to-commit` | [SKILL.md](skills/readonly-submodule-audit-to-commit/SKILL.md) |
| `registered-skill-frontmatter-completion` | [SKILL.md](skills/registered-skill-frontmatter-completion/SKILL.md) |
| `repo-native-skill-frontmatter-contract` | [SKILL.md](skills/repo-native-skill-frontmatter-contract/SKILL.md) |
| `scoped-commit-shared-worktree` | [SKILL.md](skills/scoped-commit-shared-worktree/SKILL.md) |
| `scoped-submodule-commit` | [SKILL.md](skills/scoped-submodule-commit/SKILL.md) |
| `shared-branch-merge-push-gate` | [SKILL.md](skills/shared-branch-merge-push-gate/SKILL.md) |
| `shared-index-atomic-extension` | [SKILL.md](skills/shared-index-atomic-extension/SKILL.md) |
| `shared-worktree-rebase-write-guard` | [SKILL.md](skills/shared-worktree-rebase-write-guard/SKILL.md) |
| `skill-creator` | [SKILL.md](skills/skill-creator/SKILL.md) |
| `skill-guidance-correction-propagation` | [SKILL.md](skills/skill-guidance-correction-propagation/SKILL.md) |
| `skill-junction-durability-guard` | [SKILL.md](skills/skill-junction-durability-guard/SKILL.md) |
| `skill-migration-quality-delta` | [SKILL.md](skills/skill-migration-quality-delta/SKILL.md) |
| `skill-mirror-archive` | [SKILL.md](skills/skill-mirror-archive/SKILL.md) |
| `skill-package-verification-gates` | [SKILL.md](skills/skill-package-verification-gates/SKILL.md) |
| `skill-quality-baseline-check` | [SKILL.md](skills/skill-quality-baseline-check/SKILL.md) |
| `skill-quality-gate-remediation` | [SKILL.md](skills/skill-quality-gate-remediation/SKILL.md) |
| `skill-recommendation-disk-triage` | [SKILL.md](skills/skill-recommendation-disk-triage/SKILL.md) |
| `skill-registration-writer` | [SKILL.md](skills/skill-registration-writer/SKILL.md) |
| `skill-registry-count-drift-audit` | [SKILL.md](skills/skill-registry-count-drift-audit/SKILL.md) |
| `skill-restraint-authoring` | [SKILL.md](skills/skill-restraint-authoring/SKILL.md) |
| `skill-target-root-switch-replan` | [SKILL.md](skills/skill-target-root-switch-replan/SKILL.md) |
| `stale-path-remediation` | [SKILL.md](skills/stale-path-remediation/SKILL.md) |
| `stale-read-edit-reconciliation` | [SKILL.md](skills/stale-read-edit-reconciliation/SKILL.md) |
| `task-execution-summary` | [SKILL.md](skills/task-execution-summary/SKILL.md) |
| `user-level-junction-acceptance` | [SKILL.md](skills/user-level-junction-acceptance/SKILL.md) |
| `user-level-skill-junction-delivery` | [SKILL.md](skills/user-level-skill-junction-delivery/SKILL.md) |
| `user-skill-sovereign-migration` | [SKILL.md](skills/user-skill-sovereign-migration/SKILL.md) |
| `version-floor-contract-guard` | [SKILL.md](skills/version-floor-contract-guard/SKILL.md) |
| `windows-deletion-blast-radius-attribution` | [SKILL.md](skills/windows-deletion-blast-radius-attribution/SKILL.md) |
| `windows-temp-fixture-teardown-safety` | [SKILL.md](skills/windows-temp-fixture-teardown-safety/SKILL.md) |
| `workspace-triplet-scaffold` | [SKILL.md](skills/workspace-triplet-scaffold/SKILL.md) |
| `zero-intrusion-handoff` | [SKILL.md](skills/zero-intrusion-handoff/SKILL.md) |

### 文档 / 内容体裁（22）

| 目录 | 入口 |
|---|---|
| `blog-article-to-okf-wiki` | [SKILL.md](skills/blog-article-to-okf-wiki/SKILL.md) |
| `doc-coauthoring` | [SKILL.md](skills/doc-coauthoring/SKILL.md) |
| `doc-criteria-to-code` | [SKILL.md](skills/doc-criteria-to-code/SKILL.md) |
| `doc-page` | [SKILL.md](skills/doc-page/SKILL.md) |
| `doc-writing-guide` | [SKILL.md](skills/doc-writing-guide/SKILL.md) |
| `docx` | [SKILL.md](skills/docx/SKILL.md) |
| `docx-template-report` | [SKILL.md](skills/docx-template-report/SKILL.md) |
| `howto-course-writing` | [SKILL.md](skills/howto-course-writing/SKILL.md) |
| `html-report` | [SKILL.md](skills/html-report/SKILL.md) |
| `lark-doc-to-okf-wiki` | [SKILL.md](skills/lark-doc-to-okf-wiki/SKILL.md) |
| `okf-bundle-to-pdf` | [SKILL.md](skills/okf-bundle-to-pdf/SKILL.md) |
| `pdf` | [SKILL.md](skills/pdf/SKILL.md) |
| `podcast` | [SKILL.md](skills/podcast/SKILL.md) |
| `pptx` | [SKILL.md](skills/pptx/SKILL.md) |
| `private-encrypted-pdf-to-okf-wiki` | [SKILL.md](skills/private-encrypted-pdf-to-okf-wiki/SKILL.md) |
| `report-generator-skill` | [SKILL.md](skills/report-generator-skill/SKILL.md) |
| `report-page` | [SKILL.md](skills/report-page/SKILL.md) |
| `scanned-book-to-okf-wiki` | [SKILL.md](skills/scanned-book-to-okf-wiki/SKILL.md) |
| `slides` | [SKILL.md](skills/slides/SKILL.md) |
| `source-code-to-okf-wiki` | [SKILL.md](skills/source-code-to-okf-wiki/SKILL.md) |
| `xiaoeknow-course-transcript` | [SKILL.md](skills/xiaoeknow-course-transcript/SKILL.md) |
| `xlsx` | [SKILL.md](skills/xlsx/SKILL.md) |

### `*-design` 设计库（20）

| 目录 | 入口 |
|---|---|
| `21th-design` | [SKILL.md](skills/21th-design/SKILL.md) |
| `barbie-design` | [SKILL.md](skills/barbie-design/SKILL.md) |
| `canvas-design` | [SKILL.md](skills/canvas-design/SKILL.md) |
| `claude-design-system-design` | [SKILL.md](skills/claude-design-system-design/SKILL.md) |
| `doubao-design` | [SKILL.md](skills/doubao-design/SKILL.md) |
| `elicit-prompt-design` | [SKILL.md](skills/elicit-prompt-design/SKILL.md) |
| `frontend-design` | [SKILL.md](skills/frontend-design/SKILL.md) |
| `golden-time-design` | [SKILL.md](skills/golden-time-design/SKILL.md) |
| `google-design` | [SKILL.md](skills/google-design/SKILL.md) |
| `minimal-dashboard-design` | [SKILL.md](skills/minimal-dashboard-design/SKILL.md) |
| `motionfit-design` | [SKILL.md](skills/motionfit-design/SKILL.md) |
| `nerv-design` | [SKILL.md](skills/nerv-design/SKILL.md) |
| `nimbus-core-design` | [SKILL.md](skills/nimbus-core-design/SKILL.md) |
| `pinguo-apple-design` | [SKILL.md](skills/pinguo-apple-design/SKILL.md) |
| `sandbox-contract-surface-design` | [SKILL.md](skills/sandbox-contract-surface-design/SKILL.md) |
| `solo-design` | [SKILL.md](skills/solo-design/SKILL.md) |
| `tiktok-design` | [SKILL.md](skills/tiktok-design/SKILL.md) |
| `trae-work-design` | [SKILL.md](skills/trae-work-design/SKILL.md) |
| `vercel-design-library-design` | [SKILL.md](skills/vercel-design-library-design/SKILL.md) |
| `vibecamp-design` | [SKILL.md](skills/vibecamp-design/SKILL.md) |

### 第三方平台 / 框架（19）

| 目录 | 入口 |
|---|---|
| `alipay-aipay` | [SKILL.md](skills/alipay-aipay/SKILL.md) |
| `alipay-payment-integration` | [SKILL.md](skills/alipay-payment-integration/SKILL.md) |
| `byted-bp-cdn-pagesdeploy` | [SKILL.md](skills/byted-bp-cdn-pagesdeploy/SKILL.md) |
| `byted-seedance-video-generate` | [SKILL.md](skills/byted-seedance-video-generate/SKILL.md) |
| `byted-seedream-image-generate` | [SKILL.md](skills/byted-seedream-image-generate/SKILL.md) |
| `chart-visualization` | [SKILL.md](skills/chart-visualization/SKILL.md) |
| `douyin-interact-creation` | [SKILL.md](skills/douyin-interact-creation/SKILL.md) |
| `douyinpay-payment-integration` | [SKILL.md](skills/douyinpay-payment-integration/SKILL.md) |
| `electron` | [SKILL.md](skills/electron/SKILL.md) |
| `gsap` | [SKILL.md](skills/gsap/SKILL.md) |
| `home-assistant` | [SKILL.md](skills/home-assistant/SKILL.md) |
| `pricing-claim-calibration` | [SKILL.md](skills/pricing-claim-calibration/SKILL.md) |
| `redis-development` | [SKILL.md](skills/redis-development/SKILL.md) |
| `shadcn` | [SKILL.md](skills/shadcn/SKILL.md) |
| `specweave-slash-alias-resolution` | [SKILL.md](skills/specweave-slash-alias-resolution/SKILL.md) |
| `trae-computer-use-ptc` | [SKILL.md](skills/trae-computer-use-ptc/SKILL.md) |
| `wechat-public-okf` | [SKILL.md](skills/wechat-public-okf/SKILL.md) |
| `zhihu` | [SKILL.md](skills/zhihu/SKILL.md) |
| `zhihu-course-frame-wiki` | [SKILL.md](skills/zhihu-course-frame-wiki/SKILL.md) |

### `local-*` 本机能力（10）

| 目录 | 入口 |
|---|---|
| `local-asr` | [SKILL.md](skills/local-asr/SKILL.md) |
| `local-computer-use` | [SKILL.md](skills/local-computer-use/SKILL.md) |
| `local-img2img` | [SKILL.md](skills/local-img2img/SKILL.md) |
| `local-mineru` | [SKILL.md](skills/local-mineru/SKILL.md) |
| `local-ocr-npu` | [SKILL.md](skills/local-ocr-npu/SKILL.md) |
| `local-realtime-translator` | [SKILL.md](skills/local-realtime-translator/SKILL.md) |
| `local-screenshot-qa` | [SKILL.md](skills/local-screenshot-qa/SKILL.md) |
| `local-tts` | [SKILL.md](skills/local-tts/SKILL.md) |
| `local-txt2img` | [SKILL.md](skills/local-txt2img/SKILL.md) |
| `local-vram` | [SKILL.md](skills/local-vram/SKILL.md) |

### 其他 / 待人工归类（118）

| 目录 | 入口 |
|---|---|
| `absurd-goal-optimization` | [SKILL.md](skills/absurd-goal-optimization/SKILL.md) |
| `action-first-triage` | [SKILL.md](skills/action-first-triage/SKILL.md) |
| `agent-browser` | [SKILL.md](skills/agent-browser/SKILL.md) |
| `agent-delivery-stop-loss` | [SKILL.md](skills/agent-delivery-stop-loss/SKILL.md) |
| `agent-task-handoff` | [SKILL.md](skills/agent-task-handoff/SKILL.md) |
| `ai-video-shot-pipeline` | [SKILL.md](skills/ai-video-shot-pipeline/SKILL.md) |
| `aily-pdm` | [SKILL.md](skills/aily-pdm/SKILL.md) |
| `algorithmic-art` | [SKILL.md](skills/algorithmic-art/SKILL.md) |
| `ambition-ladder-scoping` | [SKILL.md](skills/ambition-ladder-scoping/SKILL.md) |
| `archive` | 无一级 `SKILL.md` |
| `asr` | [SKILL.md](skills/asr/SKILL.md) |
| `atomic-commit-mixed-file-split` | [SKILL.md](skills/atomic-commit-mixed-file-split/SKILL.md) |
| `batch-spec-anchor-gate` | [SKILL.md](skills/batch-spec-anchor-gate/SKILL.md) |
| `bench-claim-discipline` | [SKILL.md](skills/bench-claim-discipline/SKILL.md) |
| `brainstorming` | [SKILL.md](skills/brainstorming/SKILL.md) |
| `brand-guidelines` | [SKILL.md](skills/brand-guidelines/SKILL.md) |
| `classical-festival-video` | [SKILL.md](skills/classical-festival-video/SKILL.md) |
| `client-overlay-scaffold` | [SKILL.md](skills/client-overlay-scaffold/SKILL.md) |
| `compose-overlay-ops` | [SKILL.md](skills/compose-overlay-ops/SKILL.md) |
| `composition-patterns` | [SKILL.md](skills/composition-patterns/SKILL.md) |
| `consulting-analysis` | [SKILL.md](skills/consulting-analysis/SKILL.md) |
| `consulting-lead-magnet-discovery` | [SKILL.md](skills/consulting-lead-magnet-discovery/SKILL.md) |
| `content-parser` | [SKILL.md](skills/content-parser/SKILL.md) |
| `contest-playbook` | [SKILL.md](skills/contest-playbook/SKILL.md) |
| `dao-san-triads` | [SKILL.md](skills/dao-san-triads/SKILL.md) |
| `dashboard-page` | [SKILL.md](skills/dashboard-page/SKILL.md) |
| `data-analysis` | [SKILL.md](skills/data-analysis/SKILL.md) |
| `defuddle` | [SKILL.md](skills/defuddle/SKILL.md) |
| `design-library-creator` | [SKILL.md](skills/design-library-creator/SKILL.md) |
| `digital-avatar-creator` | [SKILL.md](skills/digital-avatar-creator/SKILL.md) |
| `disk-usage-attribution-audit` | [SKILL.md](skills/disk-usage-attribution-audit/SKILL.md) |
| `dogfood` | [SKILL.md](skills/dogfood/SKILL.md) |
| `domain-data-ai-arbitrage` | [SKILL.md](skills/domain-data-ai-arbitrage/SKILL.md) |
| `dynamic-ui` | [SKILL.md](skills/dynamic-ui/SKILL.md) |
| `edge-vision-four-gates` | [SKILL.md](skills/edge-vision-four-gates/SKILL.md) |
| `elite-longterm-memory` | [SKILL.md](skills/elite-longterm-memory/SKILL.md) |
| `executing-plans` | [SKILL.md](skills/executing-plans/SKILL.md) |
| `explainer` | [SKILL.md](skills/explainer/SKILL.md) |
| `feedback` | [SKILL.md](skills/feedback/SKILL.md) |
| `figma` | [SKILL.md](skills/figma/SKILL.md) |
| `forum-posting` | [SKILL.md](skills/forum-posting/SKILL.md) |
| `frontend-skill` | [SKILL.md](skills/frontend-skill/SKILL.md) |
| `gate-false-signal-triage` | [SKILL.md](skills/gate-false-signal-triage/SKILL.md) |
| `gh-cli` | [SKILL.md](skills/gh-cli/SKILL.md) |
| `git-commit` | [SKILL.md](skills/git-commit/SKILL.md) |
| `git-commit-helper` | [SKILL.md](skills/git-commit-helper/SKILL.md) |
| `git-sandbox-rehearsal` | [SKILL.md](skills/git-sandbox-rehearsal/SKILL.md) |
| `graph-shot-to-onnx` | [SKILL.md](skills/graph-shot-to-onnx/SKILL.md) |
| `hook-analyzer-skill` | [SKILL.md](skills/hook-analyzer-skill/SKILL.md) |
| `html-deck` | [SKILL.md](skills/html-deck/SKILL.md) |
| `hyperframes` | [SKILL.md](skills/hyperframes/SKILL.md) |
| `hyperframes-cli` | [SKILL.md](skills/hyperframes-cli/SKILL.md) |
| `hyperframes-media` | [SKILL.md](skills/hyperframes-media/SKILL.md) |
| `hyperframes-registry` | [SKILL.md](skills/hyperframes-registry/SKILL.md) |
| `iga-pages` | [SKILL.md](skills/iga-pages/SKILL.md) |
| `image-gen` | [SKILL.md](skills/image-gen/SKILL.md) |
| `internal-comms` | [SKILL.md](skills/internal-comms/SKILL.md) |
| `jpman-podman-ops` | [SKILL.md](skills/jpman-podman-ops/SKILL.md) |
| `life-dimensions` | [SKILL.md](skills/life-dimensions/SKILL.md) |
| `load-flexloop-skills` | [SKILL.md](skills/load-flexloop-skills/SKILL.md) |
| `load-specweave` | [SKILL.md](skills/load-specweave/SKILL.md) |
| `lost-daoist-text-jiji` | [SKILL.md](skills/lost-daoist-text-jiji/SKILL.md) |
| `markdown-first-deliverable-drafting` | [SKILL.md](skills/markdown-first-deliverable-drafting/SKILL.md) |
| `mcp-builder` | [SKILL.md](skills/mcp-builder/SKILL.md) |
| `meoo-cli` | [SKILL.md](skills/meoo-cli/SKILL.md) |
| `mindfulness-positivity` | [SKILL.md](skills/mindfulness-positivity/SKILL.md) |
| `openkylin-wsl-devkit` | [SKILL.md](skills/openkylin-wsl-devkit/SKILL.md) |
| `oversized-tool-output-slicing` | [SKILL.md](skills/oversized-tool-output-slicing/SKILL.md) |
| `persona-brand-positioning` | [SKILL.md](skills/persona-brand-positioning/SKILL.md) |
| `personal-path-productization` | [SKILL.md](skills/personal-path-productization/SKILL.md) |
| `ppt-page` | [SKILL.md](skills/ppt-page/SKILL.md) |
| `procedural-explainer-video` | [SKILL.md](skills/procedural-explainer-video/SKILL.md) |
| `procedural-video-delivery-gate` | [SKILL.md](skills/procedural-video-delivery-gate/SKILL.md) |
| `public-value-audit` | [SKILL.md](skills/public-value-audit/SKILL.md) |
| `publish-driven-daily-loop` | [SKILL.md](skills/publish-driven-daily-loop/SKILL.md) |
| `question-scope-rewrite` | [SKILL.md](skills/question-scope-rewrite/SKILL.md) |
| `react-best-practices` | [SKILL.md](skills/react-best-practices/SKILL.md) |
| `remote-ssh-server-install-triage` | [SKILL.md](skills/remote-ssh-server-install-triage/SKILL.md) |
| `research-guide` | [SKILL.md](skills/research-guide/SKILL.md) |
| `role-model-methodology` | [SKILL.md](skills/role-model-methodology/SKILL.md) |
| `screenshot` | [SKILL.md](skills/screenshot/SKILL.md) |
| `secondme` | [SKILL.md](skills/secondme/SKILL.md) |
| `secondme-init` | [SKILL.md](skills/secondme-init/SKILL.md) |
| `secondme-nextjs` | [SKILL.md](skills/secondme-nextjs/SKILL.md) |
| `secondme-prd` | [SKILL.md](skills/secondme-prd/SKILL.md) |
| `secondme-reference` | [SKILL.md](skills/secondme-reference/SKILL.md) |
| `security-best-practices` | [SKILL.md](skills/security-best-practices/SKILL.md) |
| `session-to-skill` | [SKILL.md](skills/session-to-skill/SKILL.md) |
| `single-leverage-task` | [SKILL.md](skills/single-leverage-task/SKILL.md) |
| `solo-graphic-generation` | [SKILL.md](skills/solo-graphic-generation/SKILL.md) |
| `solo-image-edit` | [SKILL.md](skills/solo-image-edit/SKILL.md) |
| `spec-to-implementation` | [SKILL.md](skills/spec-to-implementation/SKILL.md) |
| `teaching-game-design-gate` | [SKILL.md](skills/teaching-game-design-gate/SKILL.md) |
| `test-driven-development` | [SKILL.md](skills/test-driven-development/SKILL.md) |
| `theme-factory` | [SKILL.md](skills/theme-factory/SKILL.md) |
| `TRAE-browseruse` | [SKILL.md](skills/TRAE-browseruse/SKILL.md) |
| `TRAE-browseruse-external` | [SKILL.md](skills/TRAE-browseruse-external/SKILL.md) |
| `TRAE-code-mode-orchestrator` | [SKILL.md](skills/TRAE-code-mode-orchestrator/SKILL.md) |
| `TRAE-code-review` | [SKILL.md](skills/TRAE-code-review/SKILL.md) |
| `TRAE-computer-use` | [SKILL.md](skills/TRAE-computer-use/SKILL.md) |
| `TRAE-debugger` | [SKILL.md](skills/TRAE-debugger/SKILL.md) |
| `TRAE-generate-mini-app` | [SKILL.md](skills/TRAE-generate-mini-app/SKILL.md) |
| `TRAE-plan-mode` | [SKILL.md](skills/TRAE-plan-mode/SKILL.md) |
| `TRAE-product-knowledge` | [SKILL.md](skills/TRAE-product-knowledge/SKILL.md) |
| `TRAE-security-review` | [SKILL.md](skills/TRAE-security-review/SKILL.md) |
| `TRAE-spec-mode` | [SKILL.md](skills/TRAE-spec-mode/SKILL.md) |
| `training-chain-backfill` | [SKILL.md](skills/training-chain-backfill/SKILL.md) |
| `tts` | [SKILL.md](skills/tts/SKILL.md) |
| `ui-screenshot-review` | [SKILL.md](skills/ui-screenshot-review/SKILL.md) |
| `urgency-order-funnel` | [SKILL.md](skills/urgency-order-funnel/SKILL.md) |
| `vendor-snapshot-parity` | [SKILL.md](skills/vendor-snapshot-parity/SKILL.md) |
| `warm-editorial-card-mosaic` | [SKILL.md](skills/warm-editorial-card-mosaic/SKILL.md) |
| `web-artifacts-builder` | [SKILL.md](skills/web-artifacts-builder/SKILL.md) |
| `web-design-guidelines` | [SKILL.md](skills/web-design-guidelines/SKILL.md) |
| `webapp-testing` | [SKILL.md](skills/webapp-testing/SKILL.md) |
| `writing-plans` | [SKILL.md](skills/writing-plans/SKILL.md) |
| `yuanli-design-system` | [SKILL.md](skills/yuanli-design-system/SKILL.md) |
| `天眼一下` | [SKILL.md](skills/天眼一下/SKILL.md) |

## 3. 脚本一级条目

| 族 | 数量 |
|---|---:|
| 检查 / 验证 | 0 |
| 修复 / 迁移 | 0 |
| 生成 / 索引 | 0 |
| 构建 | 0 |
| Spec 工具 | 0 |
| 验证 / 冒烟 | 0 |
| 测试入口 | 0 |
| 迁移 | 0 |
| 扫描 / 取证 | 0 |
| Git / 提交 | 0 |
| 安装 / 环境初始化 | 0 |
| 运维 / 环境 | 1 |
| 功能子目录 | 28 |
| 运行时产物（排除） | 3 |
| 其他 / 待人工归类 | 6 |

### 检查 / 验证（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### 修复 / 迁移（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### 生成 / 索引（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### 构建（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### Spec 工具（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### 验证 / 冒烟（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### 测试入口（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### 迁移（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### 扫描 / 取证（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### Git / 提交（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### 安装 / 环境初始化（0）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| — | — | 0 个条目 |

### 运维 / 环境（1）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `docker-cache` | 文件 | [打开](scripts/docker-cache) |

### 功能子目录（28）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `archive` | 目录 | [README.md](scripts/archive/README.md) |
| `config` | 目录 | 子目录 |
| `data` | 目录 | 子目录 |
| `docs` | 目录 | [README.md](scripts/docs/README.md) |
| `docs-metadata` | 目录 | 子目录 |
| `encoding-python` | 目录 | 子目录 |
| `external-integration` | 目录 | 子目录 |
| `forum_bot` | 目录 | 子目录 |
| `gil-bench` | 目录 | [README.md](scripts/gil-bench/README.md) |
| `git-baidu-sync` | 目录 | [README.md](scripts/git-baidu-sync/README.md) |
| `git-repo` | 目录 | 子目录 |
| `hooks` | 目录 | 子目录 |
| `include` | 目录 | 子目录 |
| `knowledge-search` | 目录 | 子目录 |
| `lib` | 目录 | [README.md](scripts/lib/README.md) |
| `logs` | 目录 | 子目录 |
| `mdi` | 目录 | [README.md](scripts/mdi/README.md) |
| `mermaid` | 目录 | 子目录 |
| `native-build` | 目录 | 子目录 |
| `retro-methodology` | 目录 | 子目录 |
| `sg_dashboard` | 目录 | 子目录 |
| `shell` | 目录 | 子目录 |
| `spec-planning` | 目录 | 子目录 |
| `templates` | 目录 | 子目录 |
| `testing` | 目录 | 子目录 |
| `tests` | 目录 | [README.md](scripts/tests/README.md) |
| `trae_edge_case_handler` | 目录 | [README.md](scripts/trae_edge_case_handler/README.md) |
| `wsl-container` | 目录 | 子目录 |

### 运行时产物（排除）（3）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `.coverage` | 文件 | 覆盖率数据 |
| `.pytest_cache` | 目录 | [README.md](scripts/.pytest_cache/README.md) |
| `__pycache__` | 目录 | 子目录 |

### 其他 / 待人工归类（6）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `_domains.json` | 文件 | [打开](scripts/_domains.json) |
| `CHANGELOG.md` | 文件 | [打开](scripts/CHANGELOG.md) |
| `constants.py` | 文件 | [打开](scripts/constants.py) |
| `README.md` | 文件 | [打开](scripts/README.md) |
| `requirements-dev.txt` | 文件 | [打开](scripts/requirements-dev.txt) |
| `sitecustomize.py` | 文件 | [打开](scripts/sitecustomize.py) |

## 4. 复跑

```powershell
python .agents/scripts/spec-planning/generate-agents-grouping.py --check
python .agents/scripts/spec-planning/generate-agents-grouping.py --write
```

`--check` 在清单与当前目录不一致时退出 1；`--write` 只更新本清单，不改动被登记条目。
