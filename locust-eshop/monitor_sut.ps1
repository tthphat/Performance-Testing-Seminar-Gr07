<#
.SYNOPSIS
  PID-accurate resource monitor for EShop backend (`node server.js` on port 3000)
  and Locust Python generator. Captures every 1s:
    - node_cpu_core_pct (% of 1 CPU core; 100% = 1 core saturated)
    - node_ram_private_mb & node_ram_ws_mb (MB)
    - locust_cpu_core_pct & locust_ram_mb
    - time_wait_count (TCP TIME_WAIT sockets on target port)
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
    Write-Error "No process listening on port $Port. Start `node server.js` first."
    exit 1
}

"timestamp,elapsed_s,node_pid,node_cpu_core_pct,node_ram_private_mb,node_ram_ws_mb,locust_cpu_core_pct,locust_ram_mb,time_wait_count" |
    Set-Content -Path $OutCsv -Encoding UTF8

Write-Host "=== Monitoring EShop Backend (PID=$nodePid, Port=$Port) -> $OutCsv (Press Ctrl+C to stop) ===" -ForegroundColor Cyan

$startTime = Get-Date
$prevWall = $startTime
$nodeProc = Get-Process -Id $nodePid
$prevNodeCpu = if ($nodeProc) { $nodeProc.TotalProcessorTime.TotalSeconds } else { 0.0 }
$prevLocustCpu = @{}

$samples = 0
$sumNodeCpu = 0.0
$maxNodeCpu = 0.0
$startNodeRam = 0.0
$maxNodeRam = 0.0
$endNodeRam = 0.0
$maxLocustCpu = 0.0
$maxTimeWait = 0

try {
    while ($true) {
        Start-Sleep -Seconds $IntervalSec
        $now = Get-Date
        $dt = ($now - $prevWall).TotalSeconds
        if ($dt -le 0) { $dt = 1.0 }
        $elapsed = [math]::Round(($now - $startTime).TotalSeconds, 1)

        $nodeProc = Get-Process -Id $nodePid
        if (-not $nodeProc) {
            Write-Warning "Backend process PID=$nodePid stopped."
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
        if ($samples -eq 1) { $startNodeRam = $nodeWsMb }
        $endNodeRam = $nodeWsMb
        $sumNodeCpu += $nodeCpuPct
        if ($nodeCpuPct -gt $maxNodeCpu) { $maxNodeCpu = $nodeCpuPct }
        if ($nodeWsMb -gt $maxNodeRam) { $maxNodeRam = $nodeWsMb }
        if ($locustCpuPct -gt $maxLocustCpu) { $maxLocustCpu = $locustCpuPct }
        if ($twCount -gt $maxTimeWait) { $maxTimeWait = $twCount }

        Write-Host ("[{0,6:F1}s] Node CPU: {1,5:F1}% | Node RAM: {2,6:F2} MB | Locust CPU: {3,5:F1}% | TIME_WAIT: {4}" -f $elapsed, $nodeCpuPct, $nodeWsMb, $locustCpuPct, $twCount)

        $prevWall = $now
        if ($DurationSec -gt 0 -and $elapsed -ge $DurationSec) { break }
    }
}
finally {
    if ($samples -gt 0) {
        $avgCpu = [math]::Round($sumNodeCpu / $samples, 2)
        $deltaRam = [math]::Round($endNodeRam - $startNodeRam, 2)
        Write-Host "`n================ SUT HARDWARE MONITOR SUMMARY ================" -ForegroundColor Green
        Write-Host ("Samples collected : {0} (saved to {1})" -f $samples, $OutCsv)
        Write-Host ("Node.js CPU (1c)  : Avg = {0}% | Peak = {1}% (SLO < 80%)" -f $avgCpu, $maxNodeCpu)
        Write-Host ("Node.js RAM (WS)  : Start = {0} MB | Peak = {1} MB | End = {2} MB (Delta = {3} MB, SLO < 300 MB)" -f $startNodeRam, $maxNodeRam, $endNodeRam, $deltaRam)
        Write-Host ("Locust Generator  : Peak CPU = {0}% | Peak TIME_WAIT sockets = {1}" -f $maxLocustCpu, $maxTimeWait)
        Write-Host "==============================================================" -ForegroundColor Green
    }
}
