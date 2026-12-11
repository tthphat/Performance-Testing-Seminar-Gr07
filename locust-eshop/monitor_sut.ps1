<#
.SYNOPSIS
  Giám sát CPU (% 1 nhân), RAM và cổng TCP TIME_WAIT cho EShop Backend (cổng 3000)
  và tiến trình Locust (Python). Ghi log CSV mỗi giây, hiển thị realtime và in bảng tổng kết khi dừng (Ctrl + C).
#>
param(
    [string]$OutCsv = "results\monitor_sut.csv",
    [int]$Port = 3000,
    [int]$IntervalSec = 1,
    [int]$DurationSec = 0
)

$ErrorActionPreference = "SilentlyContinue"
$outDir = Split-Path -Parent $OutCsv
if ($outDir -and -not (Test-Path $outDir)) {
    New-Item -ItemType Directory -Path $outDir -Force | Out-Null
}

function Get-BackendPid([int]$ListenPort) {
    $conn = Get-NetTCPConnection -LocalPort $ListenPort -State Listen | Select-Object -First 1
    if ($conn) { return [int]$conn.OwningProcess }
    return $null
}

$nodePid = Get-BackendPid -ListenPort $Port
if (-not $nodePid) {
    Write-Host "[ERROR] Khong tim thay tien trinh nao dang chay tai cong $Port. Hay bat 'node server.js' truoc." -ForegroundColor Red
    exit 1
}

"timestamp,elapsed_s,node_pid,node_cpu_core_pct,node_ram_private_mb,node_ram_ws_mb,locust_cpu_core_pct,locust_ram_mb,time_wait_count" |
    Set-Content -Path $OutCsv -Encoding UTF8

$startTime = Get-Date
$prevWall = $startTime
$nodeProc = Get-Process -Id $nodePid
$prevNodeCpu = if ($nodeProc) { $nodeProc.TotalProcessorTime.TotalSeconds } else { 0.0 }
$prevLocustCpu = @{}

$initRamWs = if ($nodeProc) { [math]::Round($nodeProc.WorkingSet64 / 1MB, 2) } else { 0.0 }
$samples = 0
$sumNodeCpu = 0.0
$maxNodeCpu = 0.0
$maxNodeRamWs = $initRamWs
$lastNodeRamWs = $initRamWs
$maxNodeRamPriv = 0.0
$maxLocustCpu = 0.0
$maxLocustRam = 0.0
$maxTimeWait = 0

Write-Host "==========================================================================" -ForegroundColor Cyan
Write-Host " DANG GIAM SAT ESHOP BACKEND (PID: $nodePid | Port: $Port)" -ForegroundColor Green
Write-Host " File log CSV: $OutCsv (chu ky ${IntervalSec}s)" -ForegroundColor Yellow
Write-Host " Nhan Ctrl + C de dung giam sat va xem bang tong ket." -ForegroundColor Gray
Write-Host "==========================================================================" -ForegroundColor Cyan

try {
    while ($true) {
        Start-Sleep -Seconds $IntervalSec
        $now = Get-Date
        $dt = ($now - $prevWall).TotalSeconds
        if ($dt -le 0) { $dt = 1.0 }
        $elapsed = [math]::Round(($now - $startTime).TotalSeconds, 1)

        $nodeProc = Get-Process -Id $nodePid
        if (-not $nodeProc) {
            Write-Host "[WARN] Tien trinh Node.js (PID $nodePid) da dung!" -ForegroundColor Red
            break
        }

        $curNodeCpu = $nodeProc.TotalProcessorTime.TotalSeconds
        $nodeCpuPct = [math]::Round((($curNodeCpu - $prevNodeCpu) / $dt) * 100.0, 1)
        if ($nodeCpuPct -lt 0) { $nodeCpuPct = 0.0 }
        $prevNodeCpu = $curNodeCpu

        $nodePrivMb = [math]::Round($nodeProc.PrivateMemorySize64 / 1MB, 2)
        $nodeWsMb = [math]::Round($nodeProc.WorkingSet64 / 1MB, 2)

        $locustCpuPct = 0.0
        $locustRamMb = 0.0
        foreach ($lp in @(Get-Process -Name "python" -ErrorAction SilentlyContinue)) {
            $cur = $lp.TotalProcessorTime.TotalSeconds
            if ($prevLocustCpu.ContainsKey($lp.Id)) {
                $delta = (($cur - $prevLocustCpu[$lp.Id]) / $dt) * 100.0
                if ($delta -gt 0) { $locustCpuPct += $delta }
            }
            $prevLocustCpu[$lp.Id] = $cur
            $locustRamMb += ($lp.WorkingSet64 / 1MB)
        }
        $locustCpuPct = [math]::Round($locustCpuPct, 1)
        $locustRamMb = [math]::Round($locustRamMb, 2)

        $twCount = @(Get-NetTCPConnection -State TimeWait | Where-Object { $_.RemotePort -eq $Port -or $_.LocalPort -eq $Port }).Count
        $ts = $now.ToString("yyyy-MM-dd HH:mm:ss")
        "$ts,$elapsed,$nodePid,$nodeCpuPct,$nodePrivMb,$nodeWsMb,$locustCpuPct,$locustRamMb,$twCount" |
            Add-Content -Path $OutCsv -Encoding UTF8

        $samples++
        $sumNodeCpu += $nodeCpuPct
        if ($nodeCpuPct -gt $maxNodeCpu) { $maxNodeCpu = $nodeCpuPct }
        if ($nodeWsMb -gt $maxNodeRamWs) { $maxNodeRamWs = $nodeWsMb }
        if ($nodePrivMb -gt $maxNodeRamPriv) { $maxNodeRamPriv = $nodePrivMb }
        if ($locustCpuPct -gt $maxLocustCpu) { $maxLocustCpu = $locustCpuPct }
        if ($locustRamMb -gt $maxLocustRam) { $maxLocustRam = $locustRamMb }
        if ($twCount -gt $maxTimeWait) { $maxTimeWait = $twCount }
        $lastNodeRamWs = $nodeWsMb

        $color = "White"
        if ($nodeCpuPct -ge 80 -or $nodeWsMb -ge 300) { $color = "Red" }
        elseif ($nodeCpuPct -ge 50 -or $nodeWsMb -ge 150) { $color = "Yellow" }

        $timeShort = $now.ToString("HH:mm:ss")
        Write-Host ("[{0} | +{1,5}s] Node CPU: {2,5}% | RAM: {3,6} MB (Priv {4,6} MB) | Locust CPU: {5,5}% | TIME_WAIT: {6}" -f $timeShort, $elapsed, $nodeCpuPct, $nodeWsMb, $nodePrivMb, $locustCpuPct, $twCount) -ForegroundColor $color

        $prevWall = $now
        if ($DurationSec -gt 0 -and $elapsed -ge $DurationSec) { break }
    }
} finally {
    Write-Host "`n==========================================================================" -ForegroundColor Cyan
    Write-Host " TONG KET GIAM SAT TAI NGUYEN ($samples mau -> $OutCsv)" -ForegroundColor Green
    if ($samples -gt 0) {
        $avgNodeCpu = [math]::Round($sumNodeCpu / $samples, 1)
        $deltaRam = [math]::Round($maxNodeRamWs - $initRamWs, 2)
        Write-Host (" - Node.js CPU (1 nhan) : TB {0}% | Dinh {1}%" -f $avgNodeCpu, $maxNodeCpu) -ForegroundColor Yellow
        Write-Host (" - Node.js RAM (WS)     : Khoi diem {0} MB -> Dinh {1} MB (+{2} MB) -> Cuoi {3} MB (Priv max: {4} MB)" -f $initRamWs, $maxNodeRamWs, $deltaRam, $lastNodeRamWs, $maxNodeRamPriv) -ForegroundColor Magenta
        Write-Host (" - Locust (Python)      : CPU dinh {0}% | RAM dinh {1} MB" -f $maxLocustCpu, $maxLocustRam) -ForegroundColor White
        Write-Host (" - TCP TIME_WAIT (3000) : Toi da {0} ket noi" -f $maxTimeWait) -ForegroundColor White
    }
    Write-Host "==========================================================================" -ForegroundColor Cyan
}
