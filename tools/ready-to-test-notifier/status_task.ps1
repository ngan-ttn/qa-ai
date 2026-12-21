$ErrorActionPreference = "Stop"

# Shows whether the scheduled notifier task is installed and how its last run went.
$taskName = "QA-AI Ready to Test Notifier"
$logPath = Join-Path $PSScriptRoot "state\poll.log"

$task = Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
if (-not $task) {
    Write-Host "Task '$taskName' is not installed. Run install_task.ps1 first."
    exit 1
}

$info = Get-ScheduledTaskInfo -TaskName $taskName
[pscustomobject]@{
    Task       = $taskName
    State      = $task.State
    LastRun    = $info.LastRunTime
    LastResult = $info.LastTaskResult
    NextRun    = $info.NextRunTime
} | Format-List

if (Test-Path $logPath) {
    Write-Host "Last log lines (state\poll.log):"
    Get-Content $logPath -Tail 5
} else {
    Write-Host "No poll.log yet."
}

if ($info.LastTaskResult -ne 0) {
    Write-Host "Last result is not 0: the last run failed. Check poll.log above."
    exit 2
}
