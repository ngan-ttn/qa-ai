$ErrorActionPreference = "Stop"

$taskName = "QA-AI Ready to Test Notifier"
$toolDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = (Get-Command python -ErrorAction Stop).Source
# Prefer pythonw.exe (no console window every 5 minutes). Output still goes to state\poll.log.
$pythonw = Join-Path (Split-Path -Parent $python) "pythonw.exe"
if (Test-Path $pythonw) { $python = $pythonw }
$poller = Join-Path $toolDir "poll.py"

if (-not (Test-Path $poller)) {
    throw "poll.py not found: $poller"
}

$action = New-ScheduledTaskAction -Execute $python -Argument "`"$poller`"" -WorkingDirectory $toolDir
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).Date -RepetitionInterval (New-TimeSpan -Minutes 5) -RepetitionDuration (New-TimeSpan -Days 3650)
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -MultipleInstances IgnoreNew

Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Force | Out-Null
Start-ScheduledTask -TaskName $taskName

Write-Host "Installed scheduled task '$taskName'."
Write-Host "Runs every 5 minutes while this Windows user is logged on."
Write-Host "Python: $python"
Write-Host "Script: $poller"
