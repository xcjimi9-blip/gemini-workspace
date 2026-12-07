$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$wsDir = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$agyCfgDir = Join-Path $wsDir "_agy-config"
$cet4Dir = Join-Path $wsDir "CET4阅读器"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Antigravity 双端同步：一键从 GitHub 拉取" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# 1. 拉取项目库 gemini-workspace
Write-Host "[gemini-workspace] 正在拉取最新项目文件..." -ForegroundColor Cyan
Push-Location $wsDir
try {
    git pull --rebase origin main
    Write-Host "[gemini-workspace] 项目文件已更新。" -ForegroundColor Green
} finally {
    Pop-Location
}

# 2. 拉取并应用全局配置 agy-config
Write-Host ""
if (-not (Test-Path (Join-Path $agyCfgDir ".git"))) {
    Write-Host "[agy-config] 首次初始化，正在克隆全局配置库..." -ForegroundColor Cyan
    git clone https://github.com/xcjimi9-blip/agy-config.git $agyCfgDir
}
& (Join-Path $agyCfgDir "sync-pull.ps1")

# 3. 如果存在 CET4阅读器 且工作区干净，顺便快速更新
if (Test-Path (Join-Path $cet4Dir ".git")) {
    $cet4Dirty = git -C $cet4Dir status --porcelain
    if (-not $cet4Dirty) {
        Write-Host ""
        Write-Host "[CET4阅读器] 正在同步最新代码..." -ForegroundColor Cyan
        git -C $cet4Dir pull --ff-only origin main 2>&1 | Out-Host
    } else {
        Write-Host ""
        Write-Host "[CET4阅读器] 检测到本地未提交改动，已跳过自动拉取。" -ForegroundColor Yellow
    }
} else {
    Write-Host ""
    Write-Host "[提示] 如需同步 CET4阅读器，可运行：git clone https://github.com/xcjimi9-blip/cet4-reader.git `"$cet4Dir`"" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "全部拉取完成！如全局规则或 Skills 有更新，重启 Antigravity 即可生效。" -ForegroundColor Green