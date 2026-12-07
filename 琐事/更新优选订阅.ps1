param(
  [string]$SubUrl = "http://155.94.130.204:2096/sub/8fgul4phs86qu531",
  [string]$CsvPath = "d:\浏览器下载\cfst_windows_amd64\result.csv",
  [string]$SakuraConfigPath = "$env:APPDATA\io.github.clash-verge-rev.clash-verge-rev\profiles\Rcji34LkRwaj.yaml",
  [string]$OutPath = "d:\Gemini 项目\琐事\优选订阅.yaml",
  [int]$Count = 10,
  [switch]$UseDomains
)

$ErrorActionPreference = "Stop"

# 1. 获取原 VMess 节点信息（优先复用本地已有配置，避免拉取远程超时；本地不存在时再拉取订阅）
$node = $null
if (Test-Path $OutPath) {
  $existing = Get-Content -Path $OutPath -Raw -Encoding UTF8
  $proxiesPart = if ($existing.IndexOf("proxies:") -ge 0) { $existing.Substring($existing.IndexOf("proxies:")) } else { $existing }
  if ($proxiesPart -match 'uuid:\s*"([^"]+)"') { $uuid = $matches[1] }
  if ($proxiesPart -match '(?m)^\s+port:\s*(\d+)') { $port = [int]$matches[1] }
  if ($proxiesPart -match 'cipher:\s*(\S+)') { $scy = $matches[1] }
  if ($proxiesPart -match 'servername:\s*(\S+)') { $sni = $matches[1] }
  if ($proxiesPart -match 'client-fingerprint:\s*(\S+)') { $fp = $matches[1] }
  if ($proxiesPart -match 'network:\s*(\S+)') { $net = $matches[1] }
  if ($proxiesPart -match 'path:\s*(\S+)') { $path = $matches[1] }
  if ($proxiesPart -match 'Host:\s*(\S+)') { $hostHdr = $matches[1] }
  if ($proxiesPart -match '原直连"[\s\S]*?server:\s*(\S+)') { $origAdd = $matches[1] } else { $origAdd = "155.94.130.204" }
  if ($uuid -and $port -and $sni -and $path -and $hostHdr) {
    $node = [PSCustomObject]@{
      id = $uuid; port = $port; scy = $scy; sni = $sni; fp = $fp; net = $net; path = $path; host = $hostHdr; add = $origAdd
    }
  }
}
if (-not $node) {
  $raw = (Invoke-WebRequest -Uri $SubUrl -TimeoutSec 10 -UseBasicParsing -NoProxy).Content
  $decoded = [System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String($raw.Trim()))
  $vmessLine = ($decoded -split "`r?`n" | Where-Object { $_ -match '^vmess://' } | Select-Object -First 1)
  if (-not $vmessLine) { throw "未在订阅中找到 vmess 节点" }
  $node = [System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String($vmessLine.Substring(8).Trim())) | ConvertFrom-Json
}

# 2. 选择节点地址来源：跨网段优选域名 或 result.csv
$servers = @()
if ($UseDomains) {
  $servers = @(
    "japan.com",
    "singapore.com",
    "time.is",
    "www.ip.sb",
    "www.visa.com.sg",
    "www.visa.co.jp",
    "www.visa.com.tw",
    "www.visa.com.hk",
    "www.visa.com",
    "icook.hk"
  ) | Select-Object -First $Count
} else {
  if (-not (Test-Path $CsvPath)) { throw "找不到优选结果文件: $CsvPath" }
  $csv = Import-Csv -Path $CsvPath -Encoding UTF8
  $servers = ($csv | Select-Object -First $Count | ForEach-Object { $_.'IP 地址'.Trim() } | Where-Object { $_ })
}

# 3. 从本机 SakuraCat 配置提取头部（含 dns）与完整 rules
if (-not (Test-Path $SakuraConfigPath)) { throw "找不到 SakuraCat 配置文件: $SakuraConfigPath" }
$sakuraLines = Get-Content -Path $SakuraConfigPath -Encoding UTF8
$proxiesIdx = [Array]::FindIndex($sakuraLines, [Predicate[string]]{ param($l) $l -match '^proxies:' })
$rulesIdx   = [Array]::FindIndex($sakuraLines, [Predicate[string]]{ param($l) $l -match '^rules:' })
if ($proxiesIdx -lt 0 -or $rulesIdx -lt 0) { throw "SakuraCat 配置文件结构异常" }

$headerBlock = ($sakuraLines[0..($proxiesIdx - 1)]) -join "`r`n"
# 仅保留「节点选择」和「自动选择」，将原 SakuraCat 规则中的其他策略组映射到「节点选择」/ DIRECT
$rulesLines = $sakuraLines[$rulesIdx..($sakuraLines.Count - 1)] | ForEach-Object {
  $_ -replace ',港台番剧', ',节点选择' `
     -replace ',国际媒体', ',节点选择' `
     -replace ',电报代理', ',节点选择' `
     -replace ',蒸汽平台', ',DIRECT'
}
$rulesBlock  = $rulesLines -join "`r`n"

# 4. 构造 10 个优选节点 + 1 个原直连备用节点
$proxyBlocks = @()
$optNames = @()
$basePrefix = "zhongyuliang-lsj"

$idx = 1
foreach ($srv in $servers) {
  $name = "$basePrefix | 优选 | $idx"
  $optNames += $name
  $proxyBlocks += @"
  - name: "$name"
    type: vmess
    server: $srv
    port: $($node.port)
    uuid: "$($node.id)"
    alterId: 0
    cipher: $($node.scy)
    udp: true
    tls: true
    servername: $($node.sni)
    client-fingerprint: $($node.fp)
    network: $($node.net)
    ws-opts:
      path: $($node.path)
      headers:
        Host: $($node.host)
"@
  $idx++
}

$origName = "$basePrefix | 原直连"
$proxyBlocks += @"
  - name: "$origName"
    type: vmess
    server: $($node.add)
    port: $($node.port)
    uuid: "$($node.id)"
    alterId: 0
    cipher: $($node.scy)
    udp: true
    tls: true
    servername: $($node.sni)
    client-fingerprint: $($node.fp)
    network: $($node.net)
    ws-opts:
      path: $($node.path)
      headers:
        Host: $($node.host)
"@

$optListYaml = ($optNames | ForEach-Object { "      - `"$_`"" }) -join "`r`n"
$proxiesYaml = $proxyBlocks -join "`r`n`r`n"

# 5. 组装策略组（仅保留「节点选择」和「自动选择」）+ 完整规则
$yaml = @"
$headerBlock
proxies:
$proxiesYaml

proxy-groups:
  - name: "节点选择"
    type: select
    proxies:
      - "自动选择"
$optListYaml
      - "$origName"
      - DIRECT

  - name: "自动选择"
    type: url-test
    url: http://www.gstatic.com/generate_204
    interval: 300
    tolerance: 50
    proxies:
$optListYaml

$rulesBlock
"@

[System.IO.File]::WriteAllText($OutPath, $yaml, [System.Text.UTF8Encoding]::new($false))
$ruleCount = $sakuraLines.Count - $rulesIdx - 1
Write-Output "生成成功: $OutPath"
Write-Output "节点数: $($optNames.Count) 个优选 + 1 个原直连 | 策略组: 节点选择, 自动选择 | 规则数: $ruleCount 条"
