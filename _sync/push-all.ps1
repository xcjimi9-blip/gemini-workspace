$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$wsDir = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$agyCfgDir = Join-Path $wsDir "_agy-config"
$cet4Dir = Join-Path $wsDir "CET4阅读器"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Antigravity 双端同步：一键上传到 GitHub" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# 1. 推送全局配置 agy-config
if (Test-Path (Join-Path $agyCfgDir "sync-push.ps1")) {
    & (Join-Path $agyCfgDir "sync-push.ps1")
} else {
    Write-Host "[提示] 未找到 _agy-config，跳过全局配置上传（可先运行一次「一键同步拉取.bat」初始化）。" -ForegroundColor Yellow
}

# 2. 推送项目库 gemini-workspace
Write-Host ""
Write-Host "[gemini-workspace] 正在检查项目变动..." -ForegroundColor Cyan
Push-Location $wsDir
try {
    git add -A
    $status = git status --porcelain
    if ($status) {
        $msg = "sync: $(Get-Date -Format 'yyyy-MM-dd HH:mm') from $env:COMPUTERNAME"
        git commit -m $msg
        git push -u origin main
        Write-Host "[gemini-workspace] 项目已推送到 GitHub。" -ForegroundColor Green
    } else {
        Write-Host "[gemini-workspace] 项目无变动，无需推送。" -ForegroundColor Yellow
    }
} finally {
    Pop-Location
}

# 3. 提示 CET4阅读器 状态（代码仓库不自动提交，仅提醒）
if (Test-Path (Join-Path $cet4Dir ".git")) {
    $cet4Status = git -C $cet4Dir status --porcelain
    if ($cet4Status) {
        Write-Host ""
        Write-Host "[提醒] CET4阅读器 有未提交的代码修改，请按需在该项目内手动提交推送。" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "全部上传流程完成！" -ForegroundColor Green