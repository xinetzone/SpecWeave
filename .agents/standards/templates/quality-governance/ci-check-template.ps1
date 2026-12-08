# CI/CD Pipeline Check Script (Windows PowerShell Template)
# Usage: pwsh -File .agents/scripts/git-repo/ci-check.ps1
#
# CUSTOMIZATION NOTES:
# 1. Adjust $root path calculation to match your project structure
# 2. Comment out gates that don't apply to your project
# 3. Update $totalSteps count when adding/removing gates
# 4. Adjust thresholds (e.g., --threshold 60 for hardcode check)
# 5. Add project-specific checks following the same pattern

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

# ==============================================================================
# Encoding Safety: Force UTF-8 output, compatible with PowerShell 5 and 7
# ==============================================================================
cmd /c chcp 65001 > $null
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
$env:PYTHONIOENCODING = 'utf-8'
$env:PYTHONUTF8 = '1'
if ($PSVersionTable.PSVersion.Major -ge 7) {
    $PSDefaultParameterValues['*:Encoding'] = 'utf8'
}

# ==============================================================================
# Path Configuration (CUSTOMIZE THIS FOR YOUR PROJECT)
# ==============================================================================
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$scriptsDir = Split-Path -Parent $scriptDir
$agentsDir = Split-Path -Parent $scriptsDir
$root = Split-Path -Parent $agentsDir
# If your .agents directory is at a different level, adjust the above lines.
# Example for projects where scripts live in scripts/ directly (no .agents dir):
# $root = Split-Path -Parent $scriptDir

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "CI/CD Pipeline Check (Template)" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PowerShell version: $($PSVersionTable.PSVersion)" -ForegroundColor Gray
Write-Host "Console encoding: $([Console]::OutputEncoding.WebName)" -ForegroundColor Gray
Write-Host "Project root: $root" -ForegroundColor Gray
Write-Host ""

# ==============================================================================
# Total Steps Count (UPDATE WHEN ADDING/REMOVING GATES)
# ==============================================================================
$totalSteps = 8

# ==============================================================================
# Gate 1/8: Repo Compliance Checks 🔴 FAIL
# Covers: gitignore rules, vendor directory, Mermaid syntax, filename conventions, roles
# ==============================================================================
Write-Host "[1/$totalSteps] Repo compliance checks (gitignore+vendor+mermaid+filename+roles)..." -ForegroundColor Yellow
# CUSTOMIZE: Replace with your compliance check script, or remove if not needed
python "$root\.agents\scripts\git-repo\repo-check.py" all
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: repo compliance check failed" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# ==============================================================================
# Gate 2/8: Link Validity Check 🔴 FAIL
# Verifies all local Markdown links point to existing files
# ==============================================================================
Write-Host "[2/$totalSteps] Check links..." -ForegroundColor Yellow
# CUSTOMIZE: Add --path <dir> to check specific directory only
# CUSTOMIZE: Add --check-external to also verify external URLs
python "$root\.agents\scripts\docs-metadata\check-links.py" --baseline --check-frontmatter-paths
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: link check failed" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# ==============================================================================
# Gate 3/8: Spec Consistency Check 🟡 WARN (non-blocking)
# Verifies spec.md / tasks.md / review.md are consistent
# ==============================================================================
Write-Host "[3/$totalSteps] Check spec consistency..." -ForegroundColor Yellow
# CUSTOMIZE: Replace with your spec validation script, or remove if not using SpecWeave
python "$root\.agents\scripts\spec-planning\spec-tool.py" check --baseline
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARN: spec consistency check has warnings (non-blocking)" -ForegroundColor Yellow
}
Write-Host ""

# ==============================================================================
# Gate 4/8: Pattern Maturity Check 🔴 FAIL
# Ensures reusable patterns meet minimum quality standards
# ==============================================================================
Write-Host "[4/$totalSteps] Check pattern maturity..." -ForegroundColor Yellow
# CUSTOMIZE: Remove if your project doesn't use pattern-based knowledge management
python "$root\.agents\scripts\retro-methodology\pattern-maturity.py" check
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: pattern maturity check failed" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# ==============================================================================
# Gate 5/8: Documentation Auto-Generation 🔴 FAIL
# Generates nav tables, dashboards, app indexes (WRITE OPERATION - idempotent)
# ==============================================================================
Write-Host "[5/$totalSteps] Generate docs (nav+dashboard+apps)..." -ForegroundColor Yellow
# CUSTOMIZE: Replace with your doc generation script, or remove if not needed
# NOTE: This step MODIFIES FILES in marked regions only (safe, idempotent)
python "$root\.agents\scripts\docs-metadata\docgen.py" all
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: doc generation failed" -ForegroundColor Red
    exit 1
}
Write-Host "  PASS" -ForegroundColor Green
Write-Host ""

# ==============================================================================
# Gate 6/8: Cross-File Duplication Detection 🟡 WARN (non-blocking)
# Detects code duplication across scripts to encourage shared library extraction
# ==============================================================================
Write-Host "[6/$totalSteps] Check script duplication..." -ForegroundColor Yellow
# CUSTOMIZE: Add --path <dir> to check specific directory, or remove if not needed
python "$root\.agents\scripts\retro-methodology\check-duplication.py"
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARN: cross-file duplication detected, consider extracting to shared lib/" -ForegroundColor Yellow
}
else {
    Write-Host "  PASS" -ForegroundColor Green
}
Write-Host ""

# ==============================================================================
# Gate 7/8: Stage Guardrail Log Compliance 🔴 FAIL
# Checks stage guardrail logs for violations (strict mode, zero tolerance)
# ==============================================================================
Write-Host "[7/$totalSteps] Check stage guardrail logs..." -ForegroundColor Yellow
$sgLogFile = $env:STAGE_GUARDRAIL_LOG
if (-not $sgLogFile) {
    # Auto-detect latest log file if not specified via env var
    $logsDir = Join-Path $root ".agents\logs"
    if (Test-Path $logsDir) {
        $latestLog = Get-ChildItem -Path $logsDir -Filter "*.log" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
        if ($latestLog) {
            $sgLogFile = $latestLog.FullName
        }
    }
}
if ($sgLogFile -and (Test-Path $sgLogFile)) {
    # CUSTOMIZE: Remove --strict for lenient mode, or remove entire gate if not needed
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

# ==============================================================================
# Gate 8/8: Stage Guardrail Dashboard Generation 🟡 WARN (non-blocking)
# Generates visual HTML dashboard of guardrail compliance
# ==============================================================================
Write-Host "[8/$totalSteps] Generate stage guardrail dashboard..." -ForegroundColor Yellow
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

# ==============================================================================
# OPTIONAL EXTENSION GATES (uncomment to enable)
# ==============================================================================

# --- Extension A: RACI Compliance Check ---
# $totalSteps++  # Remember to increment total steps!
# Write-Host "[9/$totalSteps] Check RACI compliance..." -ForegroundColor Yellow
# python "$root\.agents\scripts\retro-methodology\check-raci-compliance.py" --path "$root\.agents\standards\rules"
# python "$root\.agents\scripts\retro-methodology\check-raci-compliance.py" --path "$root\.agents\standards\commands"
# if ($LASTEXITCODE -ne 0) { exit 1 }
# Write-Host "  PASS" -ForegroundColor Green
# Write-Host ""

# --- Extension B: Hardcoded Values Detection ---
# $totalSteps++
# Write-Host "[10/$totalSteps] Check hardcoded values..." -ForegroundColor Yellow
# python "$root\.agents\scripts\docs-metadata\check-hardcode.py" --path "$root\.agents\scripts" --threshold 60
# if ($LASTEXITCODE -ne 0) { exit 1 }
# Write-Host "  PASS" -ForegroundColor Green
# Write-Host ""

# --- Extension C: File Size Thresholds ---
# $totalSteps++
# Write-Host "[11/$totalSteps] Check file size thresholds..." -ForegroundColor Yellow
# python "$root\.agents\scripts\docs-metadata\check-file-size.py" --warn-only
# Write-Host ""

# --- Extension D: Directory README Existence ---
# $totalSteps++
# Write-Host "[12/$totalSteps] Check directory README existence..." -ForegroundColor Yellow
# python "$root\.agents\scripts\docs-metadata\generate-readme.py" --check
# if ($LASTEXITCODE -ne 0) { exit 1 }
# Write-Host "  PASS" -ForegroundColor Green
# Write-Host ""

# --- Extension E: Skill Quality Scoring ---
# $totalSteps++
# Write-Host "[13/$totalSteps] Check Skill quality..." -ForegroundColor Yellow
# python "$root\.agents\scripts\retro-methodology\check-skill-quality.py" --threshold 70
# if ($LASTEXITCODE -ne 0) { exit 1 }
# Write-Host "  PASS" -ForegroundColor Green
# Write-Host ""

# --- Extension F: Version Ripple Check ---
# $totalSteps++
# Write-Host "[14/$totalSteps] Check version ripple..." -ForegroundColor Yellow
# python "$root\.agents\scripts\retro-methodology\check-version-ripple.py" --root "$root\docs\retrospective" --bootstrap
# if ($LASTEXITCODE -ne 0) { exit 1 }
# Write-Host "  PASS" -ForegroundColor Green
# Write-Host ""

# ==============================================================================
# Final Result
# ==============================================================================
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "All checks passed" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
