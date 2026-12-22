$ErrorActionPreference = "Stop"

# Starts the local QC dashboard server (http://127.0.0.1:8765) automatically when this Windows user logs on.
$taskName = "QA-AI QC Dashboard"
$toolDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = (Get-Command python -ErrorAction Stop).Source
# pythonw.exe: no console window stays open for the server.
$pythonw = Join-Path (Split-Path -Parent $python) "pythonw.exe"
if (Test-Path $pythonw) { $python = $pythonw }
$server = Join-Path $toolDir "dashboard\serve.py"

if (-not (Test-Path $server)) {
    throw "serve.py not found: $server"
}

$action = New-ScheduledTaskAction -Execute $python -Argument "`"$server`"" -WorkingDirectory $toolDir
$trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited
# No execution time limit (the server runs until logoff); IgnoreNew avoids a second server on the same port.
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable `
    -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Seconds 0)

Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Force | Out-Null

# Start it now unless something already answers on the port.
$listening = Get-NetTCPConnection -LocalPort 8765 -State Listen -ErrorAction SilentlyContinue
if ($listening) {
    Write-Host "Port 8765 is already in use (dashboard already running?). The task will start at the next logon."
} else {
    Start-ScheduledTask -TaskName $taskName
}

Write-Host "Installed scheduled task '$taskName'. Dashboard: http://127.0.0.1:8765"
Write-Host "Python: $python"
Write-Host "Script: $server"
