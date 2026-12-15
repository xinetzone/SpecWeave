# CI/CD pipeline check script
# Usage: .\ci-check.ps1

#Requires -Version 5.1

# ==============================================================================
# 版本校验（自包含，不依赖外部 lib 文件）
# 兼容 Windows PowerShell 5.1 和 PowerShell 7.4+
# 注意：版本检测逻辑在 param() 之后立即执行
# ==============================================================================
function Test-Pwsh7Requirement {
    [CmdletBinding()]
    param(
        [switch]$PassThru
    )

    $isCore = $false
    $currentVersion = $null
    $edition = 'Desktop'
    $versionOk = $false

    if ($PSVersionTable.ContainsKey('PSEdition')) {
        $edition = $PSVersionTable.PSEdition
    }
    $isCore = ($edition -eq 'Core')

    if ($PSVersionTable.ContainsKey('PSVersion')) {
        $currentVersion = $PSVersionTable.PSVersion
    }

    if ($isCore -and $null -ne $currentVersion) {
        $majorOk = ($currentVersion.Major -gt 7)
        $minorOk = ($currentVersion.Major -eq 7 -and $currentVersion.Minor -ge 4)
        $versionOk = ($majorOk -or $minorOk)
    }

    $result = [PSCustomObject]@{
        IsCore      = $isCore
        PSEdition   = $edition
        PSVersion   = $currentVersion
        VersionOk   = $versionOk
        IsSupported = ($isCore -and $versionOk)
    }

    if ($PassThru) {
        return $result
    }

    return $result.IsSupported
}

function Show-Pwsh7RequirementError {
    [CmdletBinding()]
    param()

    $checkResult = Test-Pwsh7Requirement -PassThru

    Write-Host ""
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "  错误：PowerShell 版本不支持" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""

    Write-Host "  当前 PowerShell 信息：" -ForegroundColor Yellow
    Write-Host "    PSEdition : $($checkResult.PSEdition)"
    Write-Host "    PSVersion : $($checkResult.PSVersion)"
    Write-Host ""

    Write-Host "  问题说明：" -ForegroundColor Yellow
    Write-Host "    本脚本需要 PowerShell 7.4 或更高版本（pwsh7）。"
    Write-Host "    当前运行的是旧版本或不兼容版本。"
    Write-Host ""

    Write-Host "  安装命令：" -ForegroundColor Yellow
    Write-Host "    winget install Microsoft.PowerShell"
    Write-Host ""

    Write-Host "  文档提示：" -ForegroundColor Yellow
    Write-Host "    请参考项目 ONBOARDING.md 配置开发环境。"
    Write-Host ""

    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""

    exit 1
}

if ($MyInvocation.InvocationName -ne '.') {
    $supported = Test-Pwsh7Requirement
    if (-not $supported) {
        Show-Pwsh7RequirementError
    }
}

$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$scriptsDir = Split-Path -Parent $scriptDir
$agentsDir = Split-Path -Parent $scriptsDir
$root = Split-Path -Parent $agentsDir

. (Join-Path $scriptsDir "lib\encoding-safety.ps1")

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "CI/CD Pipeline Check" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PowerShell version: $($PSVersionTable.PSVersion)" -ForegroundColor Gray
Write-Host "Console encoding: $([Console]::OutputEncoding.WebName)" -ForegroundColor Gray
Write-Host ""

$totalSteps = 23

# 1. Repo compliance checks (gitignore + vendor + mermaid + filename + roles + test-refs + workflow-refs)
Write-Host "[1/$totalSteps] Repo compliance checks (gitignore+vendor+mermaid+filename+roles)..." -ForegroundColor Yellow
python "$root\.agents\scripts\git-repo\repo-check.py" all --mermaid-baseline "$root\.agents\scripts\data\mermaid-baseline.json"
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: repo compliance check failed" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 2. Check links
Write-Host "[2/$totalSteps] Check links..." -ForegroundColor Yellow
python "$root\.agents\scripts\docs-metadata\check-links.py" --baseline --check-frontmatter-paths
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: link check failed" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 2.5. Check toctree integrity (index overwrite guard)
# 索引被整份替换成别组内容时，check-links 看不见（toctree 条目不是 Markdown 链接），
# 只有「条目能否解析成真实文档」这一判据能抓到，故单列一步
Write-Host "[2.5/$totalSteps] Check toctree integrity (index overwrite guard)..." -ForegroundColor Yellow
python "$root\.agents\scripts\docs-metadata\docs-as-product.py" toctree --path "$root\docs"
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: toctree entries are not resolvable (an index hub was overwritten, or target moved/deleted)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 3. Check RACI compliance (A唯一性/R≠A分离/角色列完整性)
Write-Host "[3/$totalSteps] Check RACI compliance in rules/commands..." -ForegroundColor Yellow
python "$root\.agents\scripts\retro-methodology\check-raci-compliance.py" --path "$root\.agents\standards\rules"
$raciExit = $LASTEXITCODE
python "$root\.agents\scripts\retro-methodology\check-raci-compliance.py" --path "$root\.agents\standards\commands"
$raciExit2 = $LASTEXITCODE
if ($raciExit -ne 0 -or $raciExit2 -ne 0) {
    Write-Host "ERROR: RACI compliance check found errors (double-A, missing-A, or self-approval)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 4. Check hardcode (8类硬编码AST检测)
Write-Host "[4/$totalSteps] Check hardcoded values in Python scripts..." -ForegroundColor Yellow
python "$root\.agents\scripts\docs-metadata\check-hardcode.py" --path "$root\.agents\scripts" --threshold 60
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: hardcode check found error-level issues (external URLs, absolute paths, etc.)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 5. Check file size (module-size-bug-correlation 模式门禁，渐进式warn-only)
Write-Host "[5/$totalSteps] Check file size thresholds (module-size-bug-correlation)..." -ForegroundColor Yellow
python "$root\.agents\scripts\docs-metadata\check-file-size.py" --warn-only
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARN: file size check found new files exceeding ERROR threshold" -ForegroundColor Yellow
}
Write-Host ""

# 6. Check spec consistency
Write-Host "[6/$totalSteps] Check spec consistency..." -ForegroundColor Yellow
python "$root\.agents\scripts\spec-planning\spec-tool.py" check --baseline --summary-only
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARN: spec consistency check has warnings" -ForegroundColor Yellow
}
Write-Host ""

# 7. Check spec output archive (产出物归档检查, warn-only until historical violations are cleaned)
Write-Host "[7/$totalSteps] Check spec output archive (process vs deliverable separation)..." -ForegroundColor Yellow
python "$root\.agents\scripts\spec-planning\check-spec-output-archive.py"
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARN: some completed specs still have output files not archived to docs/ (non-blocking, historical debt)" -ForegroundColor Yellow
}
Write-Host ""

# 8. Check pattern maturity (CI mode)
Write-Host "[8/$totalSteps] Check pattern maturity..." -ForegroundColor Yellow
python "$root\.agents\scripts\retro-methodology\pattern-maturity.py" check
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: pattern maturity check failed" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 9. Generate docs (nav + dashboard + apps for the docs/ center)
Write-Host "[9/$totalSteps] Generate docs (nav+dashboard+apps)..." -ForegroundColor Yellow
python "$root\.agents\scripts\docs-metadata\docgen.py" all
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: doc generation failed" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 10. Check directory README existence (P1#3 门禁检查, ERROR级)
Write-Host "[10/$totalSteps] Check directory README existence..." -ForegroundColor Yellow
python "$root\.agents\scripts\docs-metadata\generate-readme.py" --check
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: missing directory READMEs found (run generate-readme.py --all to fix)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 11. Check Skill quality (五要素模型 + Agent Skills开放标准合规性)
Write-Host "[11/$totalSteps] Check Skill quality (five-elements + open standards compliance)..." -ForegroundColor Yellow
python "$root\.agents\scripts\retro-methodology\check-skill-quality.py" --threshold 70
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Skill quality check failed (errors found or average score below threshold)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 12. Check PowerShell pipe safety
Write-Host "[12/$totalSteps] Check PowerShell pipe safety..." -ForegroundColor Yellow
python "$root\.agents\scripts\encoding-python\check-powershell-pipe-safety.py"
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARN: PowerShell pipe safety check failed unexpectedly" -ForegroundColor Yellow
}
Write-Host ""

# 13. Check script duplication
Write-Host "[13/$totalSteps] Check script duplication..." -ForegroundColor Yellow
python "$root\.agents\scripts\retro-methodology\check-duplication.py"
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARN: cross-file duplication detected, consider extracting to lib/" -ForegroundColor Yellow
    Write-Host "  Ref: .agents/scripts/lib/README.md" -ForegroundColor Yellow
}
else {
    Write-Host "  PASS" -ForegroundColor Green
}
Write-Host ""

# 14. Stage guardrail log check (strict mode)
Write-Host "[14/$totalSteps] Check stage guardrail logs..." -ForegroundColor Yellow
$sgLogFile = $env:STAGE_GUARDRAIL_LOG
if (-not $sgLogFile) {
    $logsDir = Join-Path $root ".agents\logs"
    if (Test-Path $logsDir) {
        $latestLog = Get-ChildItem -Path $logsDir -Filter "*.log" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
        if ($latestLog) {
            $sgLogFile = $latestLog.FullName
        }
    }
}
if ($sgLogFile -and (Test-Path $sgLogFile)) {
    python "$root\.agents\scripts\retro-methodology\check-stage-guardrails.py" --log-file $sgLogFile --strict
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: stage guardrail log violations found (strict mode)" -ForegroundColor Red
        exit 1
    }
    Write-Host "  PASS" -ForegroundColor Green
}
else {
    Write-Host "  SKIP (no log file found, set STAGE_GUARDRAIL_LOG env var)" -ForegroundColor DarkGray
}
Write-Host ""

# 15. Generate SG dashboard
Write-Host "[15/$totalSteps] Generate stage guardrail dashboard..." -ForegroundColor Yellow
$logsDir = Join-Path $root ".agents\logs"
if (Test-Path $logsDir) {
    $logFiles = Get-ChildItem -Path $logsDir -Filter "*.log" -ErrorAction SilentlyContinue
    if ($logFiles -and $logFiles.Count -gt 0) {
        python "$root\.agents\scripts\retro-methodology\generate-sg-dashboard.py"
        if ($LASTEXITCODE -ne 0) {
            Write-Host "WARN: SG dashboard generation failed (non-blocking)" -ForegroundColor Yellow
        }
        else {
            Write-Host "  PASS (dashboard: .agents/reports/sg-dashboard.html)" -ForegroundColor Green
        }
    }
    else {
        Write-Host "  SKIP (no log files in .agents/logs/)" -ForegroundColor DarkGray
    }
}
else {
    Write-Host "  SKIP (logs directory does not exist)" -ForegroundColor DarkGray
}
Write-Host ""

# 16. Version ripple check (模式更新后下游文档版本一致性, 含递归自举验证)
Write-Host "[16/$totalSteps] Check version ripple (bootstrap + doc consistency)..." -ForegroundColor Yellow
python "$root\.agents\scripts\retro-methodology\check-version-ripple.py" --root "$root\docs\retrospective" --bootstrap
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: version ripple check failed (bootstrap or stale references)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 17. Check file placement (关键配置文件放置校验, ERROR级阻塞)
# 调用 lib/checks/file_placement 检查模块：受管文件被错误放置到根目录时阻塞流水线
Write-Host "[17/$totalSteps] Check file placement (managed config files misplaced in root)..." -ForegroundColor Yellow
python -c "import sys; sys.path.insert(0, r'$root\.agents\scripts'); from lib.checks import file_placement; sys.exit(file_placement.run_ci_check())"
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: file placement check failed (run check-file-placement.py --fix-hint for guidance)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 18. Check .temp lifecycle (CI 分级策略: >14天 WARN 不阻塞, >30天 ERROR 阻塞)
# 调用 lib/checks/temp_lifecycle 检查模块（只读模式，不清理）
Write-Host "[18/$totalSteps] Check .temp lifecycle (>14d WARN, >30d ERROR)..." -ForegroundColor Yellow
python -c "import sys; sys.path.insert(0, r'$root\.agents\scripts'); from lib.checks import temp_lifecycle; sys.exit(temp_lifecycle.run_ci_check())"
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: .temp lifecycle check found items older than 30 days (run: python .agents/scripts/git-repo/check-temp-lifecycle.py --clean)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS (14-30 day warnings are non-blocking)" -ForegroundColor Green
Write-Host ""

# 19. Check CMD-LOG v1.3.0 compliance (强制日志纪律：5条铁律)
Write-Host "[19/$totalSteps] Check CMD-LOG v1.3.0 compliance (mandatory log discipline)..." -ForegroundColor Yellow
python "$root\.agents\scripts\retro-methodology\check-cmd-log-compliance.py"
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: CMD-LOG compliance check failed (log chain broken or mandatory rules violated)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS (all mandatory log chains closed)" -ForegroundColor Green
Write-Host ""

# 20. Check PowerShell 7 compliance (pwsh7标准：过渡期warn-only，到期自动切换--strict)
$pwsh7EnforceDate = [datetime]"2026-08-12"
$pwsh7Now = Get-Date
if ($pwsh7Now -ge $pwsh7EnforceDate) {
    Write-Host "[20/$totalSteps] Check PowerShell 7 compliance (pwsh7 standard, STRICT mode)..." -ForegroundColor Yellow
    python "$root\.agents\scripts\encoding-python\check-pwsh7-compliance.py" --strict
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: pwsh7 compliance check failed (strict mode enforced since $pwsh7EnforceDate)" -ForegroundColor Red
        exit 1
    }
    Write-Host "  PASS" -ForegroundColor Green
}
else {
    $daysRemaining = ($pwsh7EnforceDate - $pwsh7Now).Days
    Write-Host "[20/$totalSteps] Check PowerShell 7 compliance (pwsh7 standard, WARN-ONLY mode, $daysRemaining days until strict on $pwsh7EnforceDate)..." -ForegroundColor Yellow
    python "$root\.agents\scripts\encoding-python\check-pwsh7-compliance.py" --warn-only
    if ($LASTEXITCODE -ne 0) {
        Write-Host "WARN: pwsh7 compliance check failed (non-blocking during transition period, $daysRemaining days remaining)" -ForegroundColor Yellow
        Write-Host "  After $pwsh7EnforceDate this will become ERROR-blocking" -ForegroundColor Yellow
    }
    else {
        Write-Host "  PASS" -ForegroundColor Green
    }
}
Write-Host ""

# 21. Check spec near-name duplication (C-5 门禁：防增量近名并存，存量 warn-only)
Write-Host "[21/$totalSteps] Check spec near-name duplication (C-5 gateway)..." -ForegroundColor Yellow
$dupCheck = python "$root\.agents\scripts\spec-planning\check-spec-duplication.py" --json 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "  PASS (no new near-name conflicts)" -ForegroundColor Green
}
else {
    Write-Host "  WARN: spec near-name duplication found (historical debt, C-5 blocks new additions only)" -ForegroundColor Yellow
    Write-Host $dupCheck -ForegroundColor DarkYellow
}
Write-Host ""

# 22. Check git tree object order (对象规范序：非规范序 tree 会被远端 fsck 整包拒绝)
Write-Host "[22/$totalSteps] Check git tree object order (treeNotSorted gateway)..." -ForegroundColor Yellow
python "$root\.agents\scripts\git-repo\check-tree-order.py"
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: non-canonical tree object found (remote fsck rejects the push with treeNotSorted)" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# 23. Check root directory hygiene (root admission: unregistered tracked entries / untracked-unignored entries / empty dirs; WARN-ONLY until it has run clean for a full cycle)
Write-Host "[23/$totalSteps] Check root directory hygiene (root admission gateway, WARN-ONLY mode)..." -ForegroundColor Yellow
python "$root\.agents\scripts\git-repo\check-root-hygiene.py" --warn-only
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: root hygiene check failed to run" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS (warn-only: findings listed above do not block)" -ForegroundColor Green
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "All checks passed" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
