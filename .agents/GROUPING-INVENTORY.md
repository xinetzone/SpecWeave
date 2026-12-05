---
id: "agents-grouping-inventory"
title: ".agents 二级分组全量映射"
source: "GROUPING.md"
x-toml-ref: "../.meta/toml/.agents/GROUPING-INVENTORY.toml"
---
# .agents 二级分组全量映射

> 本文件由 `scripts/generate-agents-grouping.py` 生成，禁止手工编辑。
> 它只登记**一级条目**，不移动文件，也不替代 `capability-registry/` 的能力详情。
> 名称规则用于稳定分桶；`other` 表示尚无可机械复用的可靠语义规则，不代表无价值。

## 1. 覆盖口径

| 指标 | 数量 | 说明 |
|---|---:|---|
| 技能目录 | 240 | `skills/` 一级子目录 |
| 技能 SKILL.md | 239 | 一级技能目录内的 `SKILL.md` |
| 脚本根级文件 | 200 | `scripts/` 一级文件，含运行时文件 |
| 脚本一级子目录 | 19 | 不递归展开 |

验收不变量：每个一级技能目录与脚本一级条目恰好出现一次；`runtime` 只表示可再生成的运行时产物。

## 2. 技能目录七族

| 族 | 数量 |
|---|---:|
| `*-cmd` 命令门面 | 31 |
| 治理 / 自检 | 46 |
| 文档 / 内容体裁 | 21 |
| `*-design` 设计库 | 18 |
| 第三方平台 / 框架 | 17 |
| `local-*` 本机能力 | 10 |
| 其他 / 待人工归类 | 97 |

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

### 治理 / 自检（46）

| 目录 | 入口 |
|---|---|
| `artifact-consistency-audit` | [SKILL.md](skills/artifact-consistency-audit/SKILL.md) |
| `bundled-script-exit-code-ambiguity` | [SKILL.md](skills/bundled-script-exit-code-ambiguity/SKILL.md) |
| `byted-mediakit-shared` | [SKILL.md](skills/byted-mediakit-shared/SKILL.md) |
| `chat-session-evidence-audit` | [SKILL.md](skills/chat-session-evidence-audit/SKILL.md) |
| `ci-gate-effectiveness-audit` | [SKILL.md](skills/ci-gate-effectiveness-audit/SKILL.md) |
| `ci-run-failure-triage` | [SKILL.md](skills/ci-run-failure-triage/SKILL.md) |
| `cross-period-retro-drift` | [SKILL.md](skills/cross-period-retro-drift/SKILL.md) |
| `declared-consistency-fix` | [SKILL.md](skills/declared-consistency-fix/SKILL.md) |
| `generation-surplus-content-gate` | [SKILL.md](skills/generation-surplus-content-gate/SKILL.md) |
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

### 文档 / 内容体裁（21）

| 目录 | 入口 |
|---|---|
| `blog-article-to-okf-wiki` | [SKILL.md](skills/blog-article-to-okf-wiki/SKILL.md) |
| `doc-coauthoring` | [SKILL.md](skills/doc-coauthoring/SKILL.md) |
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

### `*-design` 设计库（18）

| 目录 | 入口 |
|---|---|
| `21th-design` | [SKILL.md](skills/21th-design/SKILL.md) |
| `barbie-design` | [SKILL.md](skills/barbie-design/SKILL.md) |
| `canvas-design` | [SKILL.md](skills/canvas-design/SKILL.md) |
| `claude-design-system-design` | [SKILL.md](skills/claude-design-system-design/SKILL.md) |
| `doubao-design` | [SKILL.md](skills/doubao-design/SKILL.md) |
| `frontend-design` | [SKILL.md](skills/frontend-design/SKILL.md) |
| `golden-time-design` | [SKILL.md](skills/golden-time-design/SKILL.md) |
| `google-design` | [SKILL.md](skills/google-design/SKILL.md) |
| `minimal-dashboard-design` | [SKILL.md](skills/minimal-dashboard-design/SKILL.md) |
| `motionfit-design` | [SKILL.md](skills/motionfit-design/SKILL.md) |
| `nerv-design` | [SKILL.md](skills/nerv-design/SKILL.md) |
| `nimbus-core-design` | [SKILL.md](skills/nimbus-core-design/SKILL.md) |
| `pinguo-apple-design` | [SKILL.md](skills/pinguo-apple-design/SKILL.md) |
| `solo-design` | [SKILL.md](skills/solo-design/SKILL.md) |
| `tiktok-design` | [SKILL.md](skills/tiktok-design/SKILL.md) |
| `trae-work-design` | [SKILL.md](skills/trae-work-design/SKILL.md) |
| `vercel-design-library-design` | [SKILL.md](skills/vercel-design-library-design/SKILL.md) |
| `vibecamp-design` | [SKILL.md](skills/vibecamp-design/SKILL.md) |

### 第三方平台 / 框架（17）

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
| `redis-development` | [SKILL.md](skills/redis-development/SKILL.md) |
| `shadcn` | [SKILL.md](skills/shadcn/SKILL.md) |
| `specweave-slash-alias-resolution` | [SKILL.md](skills/specweave-slash-alias-resolution/SKILL.md) |
| `trae-computer-use-ptc` | [SKILL.md](skills/trae-computer-use-ptc/SKILL.md) |
| `wechat-public-okf` | [SKILL.md](skills/wechat-public-okf/SKILL.md) |
| `zhihu` | [SKILL.md](skills/zhihu/SKILL.md) |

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

### 其他 / 待人工归类（97）

| 目录 | 入口 |
|---|---|
| `agent-browser` | [SKILL.md](skills/agent-browser/SKILL.md) |
| `agent-task-handoff` | [SKILL.md](skills/agent-task-handoff/SKILL.md) |
| `aily-pdm` | [SKILL.md](skills/aily-pdm/SKILL.md) |
| `algorithmic-art` | [SKILL.md](skills/algorithmic-art/SKILL.md) |
| `archive` | 无一级 `SKILL.md` |
| `asr` | [SKILL.md](skills/asr/SKILL.md) |
| `atomic-commit-mixed-file-split` | [SKILL.md](skills/atomic-commit-mixed-file-split/SKILL.md) |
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
| `dogfood` | [SKILL.md](skills/dogfood/SKILL.md) |
| `dynamic-ui` | [SKILL.md](skills/dynamic-ui/SKILL.md) |
| `elite-longterm-memory` | [SKILL.md](skills/elite-longterm-memory/SKILL.md) |
| `executing-plans` | [SKILL.md](skills/executing-plans/SKILL.md) |
| `explainer` | [SKILL.md](skills/explainer/SKILL.md) |
| `feedback` | [SKILL.md](skills/feedback/SKILL.md) |
| `figma` | [SKILL.md](skills/figma/SKILL.md) |
| `forum-posting` | [SKILL.md](skills/forum-posting/SKILL.md) |
| `frontend-skill` | [SKILL.md](skills/frontend-skill/SKILL.md) |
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
| `ppt-page` | [SKILL.md](skills/ppt-page/SKILL.md) |
| `public-value-audit` | [SKILL.md](skills/public-value-audit/SKILL.md) |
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
| `solo-graphic-generation` | [SKILL.md](skills/solo-graphic-generation/SKILL.md) |
| `solo-image-edit` | [SKILL.md](skills/solo-image-edit/SKILL.md) |
| `spec-to-implementation` | [SKILL.md](skills/spec-to-implementation/SKILL.md) |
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
| `tts` | [SKILL.md](skills/tts/SKILL.md) |
| `ui-screenshot-review` | [SKILL.md](skills/ui-screenshot-review/SKILL.md) |
| `vendor-snapshot-parity` | [SKILL.md](skills/vendor-snapshot-parity/SKILL.md) |
| `web-artifacts-builder` | [SKILL.md](skills/web-artifacts-builder/SKILL.md) |
| `web-design-guidelines` | [SKILL.md](skills/web-design-guidelines/SKILL.md) |
| `webapp-testing` | [SKILL.md](skills/webapp-testing/SKILL.md) |
| `writing-plans` | [SKILL.md](skills/writing-plans/SKILL.md) |
| `yuanli-design-system` | [SKILL.md](skills/yuanli-design-system/SKILL.md) |
| `天眼一下` | [SKILL.md](skills/天眼一下/SKILL.md) |

## 3. 脚本一级条目

| 族 | 数量 |
|---|---:|
| 检查 / 验证 | 61 |
| 修复 / 迁移 | 14 |
| 生成 / 索引 | 11 |
| 构建 | 7 |
| Spec 工具 | 7 |
| 验证 / 冒烟 | 6 |
| 测试入口 | 5 |
| 迁移 | 4 |
| 扫描 / 取证 | 5 |
| Git / 提交 | 2 |
| 安装 / 环境初始化 | 4 |
| 运维 / 环境 | 9 |
| 功能子目录 | 17 |
| 运行时产物（排除） | 3 |
| 其他 / 待人工归类 | 64 |

### 检查 / 验证（61）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `check-absolute-path-links.py` | 文件 | [打开](scripts/check-absolute-path-links.py) |
| `check-academic-sources.py` | 文件 | [打开](scripts/check-academic-sources.py) |
| `check-action-closure.py` | 文件 | [打开](scripts/check-action-closure.py) |
| `check-action-first.py` | 文件 | [打开](scripts/check-action-first.py) |
| `check-action-items.py` | 文件 | [打开](scripts/check-action-items.py) |
| `check-anchors.py` | 文件 | [打开](scripts/check-anchors.py) |
| `check-atomization-coverage.py` | 文件 | [打开](scripts/check-atomization-coverage.py) |
| `check-atomization-duplication.py` | 文件 | [打开](scripts/check-atomization-duplication.py) |
| `check-busfactor.py` | 文件 | [打开](scripts/check-busfactor.py) |
| `check-cmake-naming.py` | 文件 | [打开](scripts/check-cmake-naming.py) |
| `check-cmd-log-compliance.py` | 文件 | [打开](scripts/check-cmd-log-compliance.py) |
| `check-commit-size.py` | 文件 | [打开](scripts/check-commit-size.py) |
| `check-concurrent-safety.py` | 文件 | [打开](scripts/check-concurrent-safety.py) |
| `check-duplication.py` | 文件 | [打开](scripts/check-duplication.py) |
| `check-encoding.ps1` | 文件 | [打开](scripts/check-encoding.ps1) |
| `check-file-placement.py` | 文件 | [打开](scripts/check-file-placement.py) |
| `check-file-size.py` | 文件 | [打开](scripts/check-file-size.py) |
| `check-filename-convention.py` | 文件 | [打开](scripts/check-filename-convention.py) |
| `check-frontmatter.py` | 文件 | [打开](scripts/check-frontmatter.py) |
| `check-gitignore.py` | 文件 | [打开](scripts/check-gitignore.py) |
| `check-hardcode.py` | 文件 | [打开](scripts/check-hardcode.py) |
| `check-line-form.py` | 文件 | [打开](scripts/check-line-form.py) |
| `check-links.py` | 文件 | [打开](scripts/check-links.py) |
| `check-margin.py` | 文件 | [打开](scripts/check-margin.py) |
| `check-mermaid-quotes.py` | 文件 | [打开](scripts/check-mermaid-quotes.py) |
| `check-mermaid.py` | 文件 | [打开](scripts/check-mermaid.py) |
| `check-metadata-layering.py` | 文件 | [打开](scripts/check-metadata-layering.py) |
| `check-move.py` | 文件 | [打开](scripts/check-move.py) |
| `check-pattern-quality.py` | 文件 | [打开](scripts/check-pattern-quality.py) |
| `check-powershell-pipe-safety.py` | 文件 | [打开](scripts/check-powershell-pipe-safety.py) |
| `check-pwsh7-compliance.py` | 文件 | [打开](scripts/check-pwsh7-compliance.py) |
| `check-python310-compliance.py` | 文件 | [打开](scripts/check-python310-compliance.py) |
| `check-raci-compliance.py` | 文件 | [打开](scripts/check-raci-compliance.py) |
| `check-report-categorization.py` | 文件 | [打开](scripts/check-report-categorization.py) |
| `check-retro-data.py` | 文件 | [打开](scripts/check-retro-data.py) |
| `check-retrospective-index.py` | 文件 | [打开](scripts/check-retrospective-index.py) |
| `check-risky-commands.py` | 文件 | [打开](scripts/check-risky-commands.py) |
| `check-role-permissions.py` | 文件 | [打开](scripts/check-role-permissions.py) |
| `check-root-hygiene.py` | 文件 | [打开](scripts/check-root-hygiene.py) |
| `check-rules-id-uniqueness.ps1` | 文件 | [打开](scripts/check-rules-id-uniqueness.ps1) |
| `check-sensitive-info.py` | 文件 | [打开](scripts/check-sensitive-info.py) |
| `check-skill-quality.py` | 文件 | [打开](scripts/check-skill-quality.py) |
| `check-skill-registration.py` | 文件 | [打开](scripts/check-skill-registration.py) |
| `check-source-path-stability.py` | 文件 | [打开](scripts/check-source-path-stability.py) |
| `check-source-traceability.py` | 文件 | [打开](scripts/check-source-traceability.py) |
| `check-spec-adoption.py` | 文件 | [打开](scripts/check-spec-adoption.py) |
| `check-spec-consistency.py` | 文件 | [打开](scripts/check-spec-consistency.py) |
| `check-spec-duplication.py` | 文件 | [打开](scripts/check-spec-duplication.py) |
| `check-spec-format.py` | 文件 | [打开](scripts/check-spec-format.py) |
| `check-spec-metadata.py` | 文件 | [打开](scripts/check-spec-metadata.py) |
| `check-spec-output-archive.py` | 文件 | [打开](scripts/check-spec-output-archive.py) |
| `check-stage-guardrail-runtime.py` | 文件 | [打开](scripts/check-stage-guardrail-runtime.py) |
| `check-stage-guardrails.py` | 文件 | [打开](scripts/check-stage-guardrails.py) |
| `check-submodule-pointer.py` | 文件 | [打开](scripts/check-submodule-pointer.py) |
| `check-temp-lifecycle.py` | 文件 | [打开](scripts/check-temp-lifecycle.py) |
| `check-tree-order.py` | 文件 | [打开](scripts/check-tree-order.py) |
| `check-vendor.py` | 文件 | [打开](scripts/check-vendor.py) |
| `check-version-ripple.py` | 文件 | [打开](scripts/check-version-ripple.py) |
| `check-wiki-staleness.py` | 文件 | [打开](scripts/check-wiki-staleness.py) |
| `check_conda_recipe.py` | 文件 | [打开](scripts/check_conda_recipe.py) |
| `check_markdown_duplication.py` | 文件 | [打开](scripts/check_markdown_duplication.py) |

### 修复 / 迁移（14）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `fix-cmd-log-compliance.py` | 文件 | [打开](scripts/fix-cmd-log-compliance.py) |
| `fix-file-urls.py` | 文件 | [打开](scripts/fix-file-urls.py) |
| `fix-flexloop-reverse-links.py` | 文件 | [打开](scripts/fix-flexloop-reverse-links.py) |
| `fix-hardcoded-paths.py` | 文件 | [打开](scripts/fix-hardcoded-paths.py) |
| `fix-screenshot-tool.ps1` | 文件 | [打开](scripts/fix-screenshot-tool.ps1) |
| `fix-screenshot.cmd` | 文件 | [打开](scripts/fix-screenshot.cmd) |
| `fix-x-toml-ref.py` | 文件 | [打开](scripts/fix-x-toml-ref.py) |
| `fix_cross_project_temp.py` | 文件 | [打开](scripts/fix_cross_project_temp.py) |
| `fix_directory_and_missing.py` | 文件 | [打开](scripts/fix_directory_and_missing.py) |
| `fix_directory_link_warnings.py` | 文件 | [打开](scripts/fix_directory_link_warnings.py) |
| `fix_docs_prefix_paths.py` | 文件 | [打开](scripts/fix_docs_prefix_paths.py) |
| `fix_inline_broken_links.py` | 文件 | [打开](scripts/fix_inline_broken_links.py) |
| `fix_md_links.py` | 文件 | [打开](scripts/fix_md_links.py) |
| `fix_remaining_frontmatter.py` | 文件 | [打开](scripts/fix_remaining_frontmatter.py) |

### 生成 / 索引（11）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `generate-agents-grouping.py` | 文件 | [打开](scripts/generate-agents-grouping.py) |
| `generate-apps-index.py` | 文件 | [打开](scripts/generate-apps-index.py) |
| `generate-categories.py` | 文件 | [打开](scripts/generate-categories.py) |
| `generate-dashboard.py` | 文件 | [打开](scripts/generate-dashboard.py) |
| `generate-graph.py` | 文件 | [打开](scripts/generate-graph.py) |
| `generate-knowledge-graph.py` | 文件 | [打开](scripts/generate-knowledge-graph.py) |
| `generate-knowledge-index.py` | 文件 | [打开](scripts/generate-knowledge-index.py) |
| `generate-nav.py` | 文件 | [打开](scripts/generate-nav.py) |
| `generate-readme.py` | 文件 | [打开](scripts/generate-readme.py) |
| `generate-sg-dashboard.py` | 文件 | [打开](scripts/generate-sg-dashboard.py) |
| `generate-tests.py` | 文件 | [打开](scripts/generate-tests.py) |

### 构建（7）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `build-ref-index.py` | 文件 | [打开](scripts/build-ref-index.py) |
| `build_caffe_ffi.bat` | 文件 | [打开](scripts/build_caffe_ffi.bat) |
| `build_caffe_ffi.ps1` | 文件 | [打开](scripts/build_caffe_ffi.ps1) |
| `build_demo_ffi.ps1` | 文件 | [打开](scripts/build_demo_ffi.ps1) |
| `build_native_ext.ps1` | 文件 | [打开](scripts/build_native_ext.ps1) |
| `build_npu_ffi.ps1` | 文件 | [打开](scripts/build_npu_ffi.ps1) |
| `build_xuan_ext_demo.ps1` | 文件 | [打开](scripts/build_xuan_ext_demo.ps1) |

### Spec 工具（7）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `spec-cleanup.py` | 文件 | [打开](scripts/spec-cleanup.py) |
| `spec-loader-export-metrics.py` | 文件 | [打开](scripts/spec-loader-export-metrics.py) |
| `spec-loader-stress-test.py` | 文件 | [打开](scripts/spec-loader-stress-test.py) |
| `spec-loader-warmup.py` | 文件 | [打开](scripts/spec-loader-warmup.py) |
| `spec-loader.py` | 文件 | [打开](scripts/spec-loader.py) |
| `spec-sanity-check.py` | 文件 | [打开](scripts/spec-sanity-check.py) |
| `spec-tool.py` | 文件 | [打开](scripts/spec-tool.py) |

### 验证 / 冒烟（6）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `verify-batch2-lib.py` | 文件 | [打开](scripts/verify-batch2-lib.py) |
| `verify-encoding.ps1` | 文件 | [打开](scripts/verify-encoding.ps1) |
| `verify-sitecustomize-autoload.py` | 文件 | [打开](scripts/verify-sitecustomize-autoload.py) |
| `verify_caffe_ffi.ps1` | 文件 | [打开](scripts/verify_caffe_ffi.ps1) |
| `verify_md_links.py` | 文件 | [打开](scripts/verify_md_links.py) |
| `verify_native_ext.ps1` | 文件 | [打开](scripts/verify_native_ext.ps1) |

### 测试入口（5）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `test-dockerfiles.ps1` | 文件 | [打开](scripts/test-dockerfiles.ps1) |
| `test-encoding-safety.ps1` | 文件 | [打开](scripts/test-encoding-safety.ps1) |
| `test-seven-concepts-trigger.py` | 文件 | [打开](scripts/test-seven-concepts-trigger.py) |
| `test-wechat-extraction.ps1` | 文件 | [打开](scripts/test-wechat-extraction.ps1) |
| `test_trae_edge_case_handler.py` | 文件 | [打开](scripts/test_trae_edge_case_handler.py) |

### 迁移（4）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `migrate-checklist-to-review.py` | 文件 | [打开](scripts/migrate-checklist-to-review.py) |
| `migrate-frontmatter.py` | 文件 | [打开](scripts/migrate-frontmatter.py) |
| `migrate-to-pwsh7.py` | 文件 | [打开](scripts/migrate-to-pwsh7.py) |
| `migrate-to-python310.py` | 文件 | [打开](scripts/migrate-to-python310.py) |

### 扫描 / 取证（5）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `scan-adversarial-wiki.py` | 文件 | [打开](scripts/scan-adversarial-wiki.py) |
| `scan-git-index-view.sh` | 文件 | [打开](scripts/scan-git-index-view.sh) |
| `scan-git-secrets.sh` | 文件 | [打开](scripts/scan-git-secrets.sh) |
| `scan-maturity-upgrades.py` | 文件 | [打开](scripts/scan-maturity-upgrades.py) |
| `scan_toml_frontmatter.py` | 文件 | [打开](scripts/scan_toml_frontmatter.py) |

### Git / 提交（2）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `git-clean-stale-locks.ps1` | 文件 | [打开](scripts/git-clean-stale-locks.ps1) |
| `git-commit-utf8.py` | 文件 | [打开](scripts/git-commit-utf8.py) |

### 安装 / 环境初始化（4）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `Install-Profile.ps1` | 文件 | [打开](scripts/Install-Profile.ps1) |
| `setup-cmd-utf8.ps1` | 文件 | [打开](scripts/setup-cmd-utf8.ps1) |
| `setup-utf8-env.ps1` | 文件 | [打开](scripts/setup-utf8-env.ps1) |
| `setup-wsl-docker-gpu.sh` | 文件 | [打开](scripts/setup-wsl-docker-gpu.sh) |

### 运维 / 环境（9）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `compact-vhdx-with-baseline.ps1` | 文件 | [打开](scripts/compact-vhdx-with-baseline.ps1) |
| `compress-wsl-vhdx.ps1` | 文件 | [打开](scripts/compress-wsl-vhdx.ps1) |
| `deploy-trae-server.ps1` | 文件 | [打开](scripts/deploy-trae-server.ps1) |
| `deploy-vscode-server.ps1` | 文件 | [打开](scripts/deploy-vscode-server.ps1) |
| `docker-cache` | 文件 | [打开](scripts/docker-cache) |
| `docker-cache.ps1` | 文件 | [打开](scripts/docker-cache.ps1) |
| `docker-save-to-wsl-rootfs.py` | 文件 | [打开](scripts/docker-save-to-wsl-rootfs.py) |
| `podman-remote-lock-audit.ps1` | 文件 | [打开](scripts/podman-remote-lock-audit.ps1) |
| `restore-wsl-from-cache.ps1` | 文件 | [打开](scripts/restore-wsl-from-cache.ps1) |

### 功能子目录（17）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `archive` | 目录 | [README.md](scripts/archive/README.md) |
| `config` | 目录 | 子目录 |
| `data` | 目录 | 子目录 |
| `docs` | 目录 | 子目录 |
| `forum_bot` | 目录 | 子目录 |
| `gil-bench` | 目录 | [README.md](scripts/gil-bench/README.md) |
| `git-baidu-sync` | 目录 | [README.md](scripts/git-baidu-sync/README.md) |
| `hooks` | 目录 | 子目录 |
| `include` | 目录 | 子目录 |
| `lib` | 目录 | [README.md](scripts/lib/README.md) |
| `logs` | 目录 | 子目录 |
| `mdi` | 目录 | [README.md](scripts/mdi/README.md) |
| `sg_dashboard` | 目录 | 子目录 |
| `shell` | 目录 | 子目录 |
| `templates` | 目录 | 子目录 |
| `tests` | 目录 | [README.md](scripts/tests/README.md) |
| `trae_edge_case_handler` | 目录 | [README.md](scripts/trae_edge_case_handler/README.md) |

### 运行时产物（排除）（3）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `.coverage` | 文件 | 覆盖率数据 |
| `.pytest_cache` | 目录 | [README.md](scripts/.pytest_cache/README.md) |
| `__pycache__` | 目录 | 子目录 |

### 其他 / 待人工归类（64）

| 条目 | 类型 | 入口 / 说明 |
|---|---|---|
| `.scratch-audit-parallel.py` | 文件 | [打开](scripts/.scratch-audit-parallel.py) |
| `.scratch-refscan.py` | 文件 | [打开](scripts/.scratch-refscan.py) |
| `_fix.py` | 文件 | [打开](scripts/_fix.py) |
| `add-agents-frontmatter.py` | 文件 | [打开](scripts/add-agents-frontmatter.py) |
| `add-frontmatter-id.py` | 文件 | [打开](scripts/add-frontmatter-id.py) |
| `add-frontmatter-title.py` | 文件 | [打开](scripts/add-frontmatter-title.py) |
| `add-frontmatter.py` | 文件 | [打开](scripts/add-frontmatter.py) |
| `add-spec-frontmatter.py` | 文件 | [打开](scripts/add-spec-frontmatter.py) |
| `agents.py` | 文件 | [打开](scripts/agents.py) |
| `analyze-xlsx-test-report.py` | 文件 | [打开](scripts/analyze-xlsx-test-report.py) |
| `analyze_frontmatter_issues.py` | 文件 | [打开](scripts/analyze_frontmatter_issues.py) |
| `analyze_missing_sources.py` | 文件 | [打开](scripts/analyze_missing_sources.py) |
| `audit-metadata-ecosystem.py` | 文件 | [打开](scripts/audit-metadata-ecosystem.py) |
| `audit-wiki-count-declarations.py` | 文件 | [打开](scripts/audit-wiki-count-declarations.py) |
| `backup-knowledge.py` | 文件 | [打开](scripts/backup-knowledge.py) |
| `batch-rename-idl.py` | 文件 | [打开](scripts/batch-rename-idl.py) |
| `bundle-project.ps1` | 文件 | [打开](scripts/bundle-project.ps1) |
| `CHANGELOG.md` | 文件 | [打开](scripts/CHANGELOG.md) |
| `ci-check.ps1` | 文件 | [打开](scripts/ci-check.ps1) |
| `ci-check.sh` | 文件 | [打开](scripts/ci-check.sh) |
| `classify-specs.py` | 文件 | [打开](scripts/classify-specs.py) |
| `cleanup-dead-subsystems.py` | 文件 | [打开](scripts/cleanup-dead-subsystems.py) |
| `cleanup-trae-cache.ps1` | 文件 | [打开](scripts/cleanup-trae-cache.ps1) |
| `constants.py` | 文件 | [打开](scripts/constants.py) |
| `convert_toml_to_yaml.py` | 文件 | [打开](scripts/convert_toml_to_yaml.py) |
| `credibility-stats.py` | 文件 | [打开](scripts/credibility-stats.py) |
| `defuddle-batch-extract.py` | 文件 | [打开](scripts/defuddle-batch-extract.py) |
| `docgen.py` | 文件 | [打开](scripts/docgen.py) |
| `docgov.py` | 文件 | [打开](scripts/docgov.py) |
| `docs-as-product.py` | 文件 | [打开](scripts/docs-as-product.py) |
| `export-md-to-pdf.py` | 文件 | [打开](scripts/export-md-to-pdf.py) |
| `extract-key-entities.py` | 文件 | [打开](scripts/extract-key-entities.py) |
| `feishu-doc-extract.py` | 文件 | [打开](scripts/feishu-doc-extract.py) |
| `finalize-atomization.py` | 文件 | [打开](scripts/finalize-atomization.py) |
| `forum-bot.py` | 文件 | [打开](scripts/forum-bot.py) |
| `ha_api.py` | 文件 | [打开](scripts/ha_api.py) |
| `knowledge_graph_config.py` | 文件 | [打开](scripts/knowledge_graph_config.py) |
| `knowledge_graph_data.py` | 文件 | [打开](scripts/knowledge_graph_data.py) |
| `load-adversarial-addendum.py` | 文件 | [打开](scripts/load-adversarial-addendum.py) |
| `mermaid-full-scan.py` | 文件 | [打开](scripts/mermaid-full-scan.py) |
| `new-kb-doc.py` | 文件 | [打开](scripts/new-kb-doc.py) |
| `normalize-eol.ps1` | 文件 | [打开](scripts/normalize-eol.ps1) |
| `normalize-eol.sh` | 文件 | [打开](scripts/normalize-eol.sh) |
| `path-migration-ci.ps1` | 文件 | [打开](scripts/path-migration-ci.ps1) |
| `path-migration-ci.sh` | 文件 | [打开](scripts/path-migration-ci.sh) |
| `pattern-maturity-stats.py` | 文件 | [打开](scripts/pattern-maturity-stats.py) |
| `pattern-maturity.py` | 文件 | [打开](scripts/pattern-maturity.py) |
| `pickle_diagnosis_checklist.py` | 文件 | [打开](scripts/pickle_diagnosis_checklist.py) |
| `profile.ps1` | 文件 | [打开](scripts/profile.ps1) |
| `README.md` | 文件 | [打开](scripts/README.md) |
| `repo-brief.py` | 文件 | [打开](scripts/repo-brief.py) |
| `repo-check.py` | 文件 | [打开](scripts/repo-check.py) |
| `requirements-dev.txt` | 文件 | [打开](scripts/requirements-dev.txt) |
| `Restart-WslDockerGpu.ps1` | 文件 | [打开](scripts/Restart-WslDockerGpu.ps1) |
| `review-knowledge.py` | 文件 | [打开](scripts/review-knowledge.py) |
| `safe-kill.py` | 文件 | [打开](scripts/safe-kill.py) |
| `search-knowledge.py` | 文件 | [打开](scripts/search-knowledge.py) |
| `seven-concepts-trigger.py` | 文件 | [打开](scripts/seven-concepts-trigger.py) |
| `sitecustomize.py` | 文件 | [打开](scripts/sitecustomize.py) |
| `submodule-commit.py` | 文件 | [打开](scripts/submodule-commit.py) |
| `suggest-spec-updates.py` | 文件 | [打开](scripts/suggest-spec-updates.py) |
| `temp-triage.py` | 文件 | [打开](scripts/temp-triage.py) |
| `trigger_matcher.py` | 文件 | [打开](scripts/trigger_matcher.py) |
| `Verify-FileIntegrity.ps1` | 文件 | [打开](scripts/Verify-FileIntegrity.ps1) |

## 4. 复跑

```powershell
python .agents/scripts/generate-agents-grouping.py --check
python .agents/scripts/generate-agents-grouping.py --write
```

`--check` 在清单与当前目录不一致时退出 1；`--write` 只更新本清单，不改动被登记条目。
