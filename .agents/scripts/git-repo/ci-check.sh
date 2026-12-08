#!/bin/bash
# CI/CD pipeline check script
# Usage: bash ci-check.sh

set -e

# 编码安全设置：强制使用UTF-8 locale
export LANG="${LANG:-en_US.UTF-8}"
export LC_ALL="${LC_ALL:-en_US.UTF-8}"
if ! locale 2>/dev/null | grep -q 'UTF-8\|utf8'; then
    echo "WARNING: UTF-8 locale not detected, attempting to set..."
    for candidate in en_US.UTF-8 C.UTF-8 en_GB.UTF-8; do
        if locale -a 2>/dev/null | grep -qi "$candidate"; then
            export LANG="$candidate"
            export LC_ALL="$candidate"
            break
        fi
    done
fi
export PYTHONIOENCODING=utf-8
export PYTHONUTF8=1

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCRIPTS_DIR="$(dirname "$SCRIPT_DIR")"
AGENTS_DIR="$(dirname "$SCRIPTS_DIR")"
ROOT="$(dirname "$AGENTS_DIR")"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
GRAY='\033[1;30m'
NC='\033[0m'

echo -e "${CYAN}========================================${NC}"
echo -e "${CYAN}CI/CD Pipeline Check${NC}"
echo -e "${CYAN}========================================${NC}"
echo -e "${GRAY}LANG: $LANG${NC}"
echo -e "${GRAY}LC_ALL: $LC_ALL${NC}"
echo -e "${GRAY}PYTHONIOENCODING: $PYTHONIOENCODING${NC}"
echo ""

TOTAL=21

# 1. Repo compliance checks (gitignore + vendor + mermaid + filename + roles + test-refs + workflow-refs)
echo -e "${YELLOW}[1/$TOTAL] Repo compliance checks (gitignore+vendor+mermaid+filename+roles)...${NC}"
python3 "$ROOT/.agents/scripts/git-repo/repo-check.py" all --mermaid-baseline "$ROOT/.agents/scripts/data/mermaid-baseline.json"
echo -e "  ${GREEN}PASS${NC}"
echo ""

# 2. Check links
echo -e "${YELLOW}[2/$TOTAL] Check links...${NC}"
python3 "$ROOT/.agents/scripts/docs-metadata/check-links.py" --baseline --check-frontmatter-paths
echo -e "  ${GREEN}PASS${NC}"
echo ""

# 3. Check RACI compliance (A唯一性/R≠A分离/角色列完整性)
echo -e "${YELLOW}[3/$TOTAL] Check RACI compliance in rules/commands...${NC}"
RACI_EXIT=0
python3 "$ROOT/.agents/scripts/retro-methodology/check-raci-compliance.py" --path "$ROOT/.agents/standards/rules" || RACI_EXIT=$?
python3 "$ROOT/.agents/scripts/retro-methodology/check-raci-compliance.py" --path "$ROOT/.agents/standards/commands" || RACI_EXIT2=$?
if [ "$RACI_EXIT" -ne 0 ] || [ "${RACI_EXIT2:-0}" -ne 0 ]; then
    echo -e "  ${RED}ERROR: RACI compliance check found errors (double-A, missing-A, or self-approval)${NC}"
    exit 1
fi
echo -e "  ${GREEN}PASS${NC}"
echo ""

# 4. Check hardcode (8类硬编码AST检测)
echo -e "${YELLOW}[4/$TOTAL] Check hardcoded values in Python scripts...${NC}"
python3 "$ROOT/.agents/scripts/docs-metadata/check-hardcode.py" --path "$ROOT/.agents/scripts" --threshold 60
echo -e "  ${GREEN}PASS${NC}"
echo ""

# 5. Check file size (module-size-bug-correlation 模式门禁，渐进式warn-only)
echo -e "${YELLOW}[5/$TOTAL] Check file size thresholds (module-size-bug-correlation)...${NC}"
if python3 "$ROOT/.agents/scripts/docs-metadata/check-file-size.py" --warn-only; then
    true
else
    echo -e "  ${YELLOW}WARN: file size check found issues (warn-only mode, see above)${NC}"
fi
echo ""

# 6. Check spec consistency
echo -e "${YELLOW}[6/$TOTAL] Check spec consistency...${NC}"
python3 "$ROOT/.agents/scripts/spec-planning/spec-tool.py" check --baseline --summary-only || echo -e "  ${YELLOW}WARN: spec consistency check has warnings${NC}"
echo ""

# 7. Check spec output archive (产出物归档检查, warn-only until historical violations are cleaned)
echo -e "${YELLOW}[7/$TOTAL] Check spec output archive (process vs deliverable separation)...${NC}"
if python3 "$ROOT/.agents/scripts/spec-planning/check-spec-output-archive.py"; then
    echo -e "  ${GREEN}PASS${NC}"
else
    echo -e "  ${YELLOW}WARN: some completed specs still have output files not archived to docs/ (non-blocking, historical debt)${NC}"
fi
echo ""

# 8. Check pattern maturity (CI mode)
echo -e "${YELLOW}[8/$TOTAL] Check pattern maturity...${NC}"
python3 "$ROOT/.agents/scripts/retro-methodology/pattern-maturity.py" check
echo -e "  ${GREEN}PASS${NC}"
echo ""

# 9. Generate docs (nav + dashboard + apps for the docs/ center)
echo -e "${YELLOW}[9/$TOTAL] Generate docs (nav+dashboard+apps)...${NC}"
python3 "$ROOT/.agents/scripts/docs-metadata/docgen.py" all
echo -e "  ${GREEN}PASS${NC}"
echo ""

# 10. Check directory README existence (P1#3 门禁检查, ERROR级)
echo -e "${YELLOW}[10/$TOTAL] Check directory README existence...${NC}"
if python3 "$ROOT/.agents/scripts/docs-metadata/generate-readme.py" --check; then
    echo -e "  ${GREEN}PASS${NC}"
else
    echo -e "  ${RED}ERROR: missing directory READMEs found (run generate-readme.py --all to fix)${NC}"
    exit 1
fi
echo ""

# 11. Check Skill quality (五要素模型 + Agent Skills开放标准合规性)
echo -e "${YELLOW}[11/$TOTAL] Check Skill quality (five-elements + open standards compliance)...${NC}"
python3 "$ROOT/.agents/scripts/retro-methodology/check-skill-quality.py" --threshold 70
if [ $? -ne 0 ]; then
    echo -e "  ${RED}ERROR: Skill quality check failed (errors found or average score below threshold)${NC}"
    exit 1
fi
echo -e "  ${GREEN}PASS${NC}"
echo ""

# 12. Check PowerShell pipe safety
echo -e "${YELLOW}[12/$TOTAL] Check PowerShell pipe safety...${NC}"
if python3 "$ROOT/.agents/scripts/encoding-python/check-powershell-pipe-safety.py"; then
    true
else
    echo -e "  ${YELLOW}WARN: PowerShell pipe safety check failed unexpectedly${NC}"
fi
echo ""

# 13. Check script duplication
echo -e "${YELLOW}[13/$TOTAL] Check script duplication...${NC}"
if python3 "$ROOT/.agents/scripts/retro-methodology/check-duplication.py"; then
    echo -e "  ${GREEN}PASS${NC}"
else
    echo -e "  ${YELLOW}WARN: cross-file duplication detected, consider extracting to lib/${NC}"
    echo -e "  ${YELLOW}  Ref: .agents/scripts/lib/README.md${NC}"
fi
echo ""

# 14. Stage guardrail log check (strict mode)
echo -e "${YELLOW}[14/$TOTAL] Check stage guardrail logs...${NC}"
SG_LOG_FILE="${STAGE_GUARDRAIL_LOG:-}"
if [ -z "$SG_LOG_FILE" ]; then
    LOGS_DIR="$ROOT/.agents/logs"
    if [ -d "$LOGS_DIR" ]; then
        LATEST_LOG=$(ls -t "$LOGS_DIR"/*.log 2>/dev/null | head -1)
        if [ -n "$LATEST_LOG" ] && [ -f "$LATEST_LOG" ]; then
            SG_LOG_FILE="$LATEST_LOG"
        fi
    fi
fi
if [ -n "$SG_LOG_FILE" ] && [ -f "$SG_LOG_FILE" ]; then
    python3 "$ROOT/.agents/scripts/retro-methodology/check-stage-guardrails.py" --log-file "$SG_LOG_FILE" --strict
    echo -e "  ${GREEN}PASS${NC}"
else
    echo -e "  ${GRAY}SKIP (no log file found, set STAGE_GUARDRAIL_LOG env var)${NC}"
fi
echo ""

# 15. Generate SG dashboard
echo -e "${YELLOW}[15/$TOTAL] Generate stage guardrail dashboard...${NC}"
LOGS_DIR="$ROOT/.agents/logs"
if [ -d "$LOGS_DIR" ] && ls "$LOGS_DIR"/*.log >/dev/null 2>&1; then
    if python3 "$ROOT/.agents/scripts/retro-methodology/generate-sg-dashboard.py"; then
        echo -e "  ${GREEN}PASS (dashboard: .agents/reports/sg-dashboard.html)${NC}"
    else
        echo -e "  ${YELLOW}WARN: SG dashboard generation failed (non-blocking)${NC}"
    fi
else
    echo -e "  ${GRAY}SKIP (no log files in .agents/logs/)${NC}"
fi
echo ""

# 16. Version ripple check (模式更新后下游文档版本一致性, 含递归自举验证)
echo -e "${YELLOW}[16/$TOTAL] Check version ripple (bootstrap + doc consistency)...${NC}"
python3 "$ROOT/.agents/scripts/retro-methodology/check-version-ripple.py" --root "$ROOT/docs/retrospective" --bootstrap
echo -e "  ${GREEN}PASS${NC}"
echo ""

# 17. Check file placement (关键配置文件放置校验, ERROR级阻塞)
# 调用 lib/checks/file_placement 检查模块：受管文件被错误放置到根目录时阻塞流水线
echo -e "${YELLOW}[17/$TOTAL] Check file placement (managed config files misplaced in root)...${NC}"
if ! python3 -c "import sys; sys.path.insert(0, '$ROOT/.agents/scripts'); from lib.checks import file_placement; sys.exit(file_placement.run_ci_check())"; then
    echo -e "  ${RED}ERROR: file placement check failed (run check-file-placement.py --fix-hint for guidance)${NC}"
    exit 1
fi
echo -e "  ${GREEN}PASS${NC}"
echo ""

# 18. Check .temp lifecycle (CI 分级策略: >14天 WARN 不阻塞, >30天 ERROR 阻塞)
# 调用 lib/checks/temp_lifecycle 检查模块（只读模式，不清理）
echo -e "${YELLOW}[18/$TOTAL] Check .temp lifecycle (>14d WARN, >30d ERROR)...${NC}"
if ! python3 -c "import sys; sys.path.insert(0, '$ROOT/.agents/scripts'); from lib.checks import temp_lifecycle; sys.exit(temp_lifecycle.run_ci_check())"; then
    echo -e "  ${RED}ERROR: .temp lifecycle check found items older than 30 days (run: python .agents/scripts/git-repo/check-temp-lifecycle.py --clean)${NC}"
    exit 1
fi
echo -e "  ${GREEN}PASS (14-30 day warnings are non-blocking)${NC}"
echo ""

# 19. Check CMD-LOG v1.3.0 compliance (强制日志纪律：5条铁律)
echo -e "${YELLOW}[19/$TOTAL] Check CMD-LOG v1.3.0 compliance (mandatory log discipline)...${NC}"
if ! python3 "$ROOT/.agents/scripts/retro-methodology/check-cmd-log-compliance.py"; then
    echo -e "  ${RED}ERROR: CMD-LOG compliance check failed (log chain broken or mandatory rules violated)${NC}"
    exit 1
fi
echo -e "  ${GREEN}PASS (all mandatory log chains closed)${NC}"
echo ""

# 20. Check spec near-name duplication (C-5 门禁：防增量近名并存，存量 warn-only)
echo -e "${YELLOW}[20/$TOTAL] Check spec near-name duplication (C-5 gateway)...${NC}"
if python3 "$ROOT/.agents/scripts/spec-planning/check-spec-duplication.py" --json > /dev/null 2>&1; then
    echo -e "  ${GREEN}PASS (no new near-name conflicts)${NC}"
else
    echo -e "  ${YELLOW}WARN: spec near-name duplication found (historical debt, C-5 blocks new additions only)${NC}"
fi
echo ""

# 21. Check git tree object order (对象规范序：非规范序 tree 会被远端 fsck 整包拒绝)
echo -e "${YELLOW}[21/$TOTAL] Check git tree object order (treeNotSorted gateway)...${NC}"
if python3 "$ROOT/.agents/scripts/git-repo/check-tree-order.py"; then
    echo -e "  ${GREEN}PASS${NC}"
else
    echo -e "  ${RED}ERROR: non-canonical tree object found (remote fsck rejects the push with treeNotSorted)${NC}"
    exit 1
fi
echo ""

echo -e "${CYAN}========================================${NC}"
echo -e "${GREEN}All checks passed${NC}"
echo -e "${CYAN}========================================${NC}"
