# ============================================================================
# SCRIPT GIÁM SÁT CPU & RAM TIẾN TRÌNH ESHOP BACKEND (PORT 3000)
# Ví dụ:
#   .\monitor_server.ps1
#   .\monitor_server.ps1 -LogFile spike_hw.csv -IntervalSeconds 2
# ============================================================================

param (
    [int]$Port = 3000,
    [int]$IntervalSeconds = 2,
    [string]$LogFile = "server_hardware_metrics.csv"
)

$conn = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
$pid3000 = $null
if ($conn) {
    $pid3000 = ($conn | Select-Object -First 1).OwningProcess
}

if (-not $pid3000) {
    Write-Host "[ERROR] Khong tim thay server dang chay tai Port $Port! Hay bat 'node server.js' truoc." -ForegroundColor Red
    exit 1
}

$proc = Get-Process -Id $pid3000
$cores = [Environment]::ProcessorCount
$logFile = $LogFile

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host " DANG GIAM SAT ESHOP BACKEND (PID: $pid3000 - $($proc.ProcessName))" -ForegroundColor Green
Write-Host " So luong CPU (Logical Cores): $cores (Node.js Event Loop = 1 Core)" -ForegroundColor Yellow
Write-Host " Du lieu ghi lien tuc vao: $logFile" -ForegroundColor Yellow
Write-Host " Nhan Ctrl + C de dung giam sat va xem tong ket." -ForegroundColor Gray
Write-Host "==================================================================" -ForegroundColor Cyan

"Timestamp,PID,ProcessName,CPU_Percent,Node_Core_CPU_Percent,RAM_MB" | Out-File -FilePath $logFile -Encoding utf8

$prevCpu = $proc.CPU
$prevTime = Get-Date

$samples = 0
$sumSysCpu = 0.0
$sumCoreCpu = 0.0
$maxSysCpu = 0.0
$maxCoreCpu = 0.0
$initRam = [math]::Round($proc.WorkingSet64 / 1MB, 2)
$maxRam = $initRam
$lastRam = $initRam

try {
    while ($true) {
        Start-Sleep -Seconds $IntervalSeconds
        $proc.Refresh()
        if ($proc.HasExited) {
            Write-Host "[WARN] Tien trinh Node.js (PID $pid3000) da dung!" -ForegroundColor Red
            break
        }

        $curCpu = $proc.CPU
        $curTime = Get-Date

        $timeDelta = ($curTime - $prevTime).TotalSeconds
        $cpuDelta = $curCpu - $prevCpu

        $sysCpuUsage = 0.0
        $nodeCoreCpuUsage = 0.0
        if ($timeDelta -gt 0 -and $cpuDelta -ge 0) {
            $sysCpuUsage = [math]::Round(($cpuDelta / ($timeDelta * $cores)) * 100, 2)
            $nodeCoreCpuUsage = [math]::Round(($cpuDelta / $timeDelta) * 100, 2)
        }

        $ramMB = [math]::Round($proc.WorkingSet64 / 1MB, 2)
        $nowStr = Get-Date -Format "HH:mm:ss"

        $samples++
        $sumSysCpu += $sysCpuUsage
        $sumCoreCpu += $nodeCoreCpuUsage
        if ($sysCpuUsage -gt $maxSysCpu) { $maxSysCpu = $sysCpuUsage }
        if ($nodeCoreCpuUsage -gt $maxCoreCpu) { $maxCoreCpu = $nodeCoreCpuUsage }
        if ($ramMB -gt $maxRam) { $maxRam = $ramMB }
        $lastRam = $ramMB

        $color = "White"
        if ($ramMB -ge 300 -or $nodeCoreCpuUsage -ge 80) { $color = "Red" }
        elseif ($ramMB -ge 150 -or $nodeCoreCpuUsage -ge 50) { $color = "Yellow" }

        Write-Host "[$nowStr] Backend EShop -> System CPU: $sysCpuUsage% ($cores cores) | Node Core CPU: $nodeCoreCpuUsage% | RAM: $ramMB MB" -ForegroundColor $color
        "$nowStr,$pid3000,$($proc.ProcessName),$sysCpuUsage,$nodeCoreCpuUsage,$ramMB" | Out-File -FilePath $logFile -Append -Encoding utf8

        $prevCpu = $curCpu
        $prevTime = $curTime
    }
} finally {
    Write-Host "`n==================================================================" -ForegroundColor Cyan
    Write-Host " TONG KET GIAM SAT TAI NGUYEN ($samples mau -> $logFile)" -ForegroundColor Green
    if ($samples -gt 0) {
        $avgSys = [math]::Round($sumSysCpu / $samples, 2)
        $avgCore = [math]::Round($sumCoreCpu / $samples, 2)
        $deltaRam = [math]::Round($maxRam - $initRam, 2)
        Write-Host " - System CPU ($cores cores): TB $avgSys% | Dinh $maxSysCpu%" -ForegroundColor White
        Write-Host " - Node.js Core CPU (1 core): TB $avgCore% | Dinh $maxCoreCpu%" -ForegroundColor Yellow
        Write-Host " - RAM: Khoi diem $initRam MB -> Dinh $maxRam MB (+$deltaRam MB) -> Cuoi $lastRam MB" -ForegroundColor Magenta
    }
    Write-Host "==================================================================" -ForegroundColor Cyan
}
