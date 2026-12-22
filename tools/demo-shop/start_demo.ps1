$ErrorActionPreference = "Stop"

# Serves the Demo Shop locally: http://127.0.0.1:8780/?v=1.0.0  (also 1.0.1 and 1.0.2)
$toolDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = (Get-Command python -ErrorAction Stop).Source
$app = Join-Path $toolDir "app"
$port = 8780

if (Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue) {
    Write-Host "Port $port is already in use. Demo Shop is probably running: http://127.0.0.1:$port/?v=1.0.0"
    exit 0
}

Write-Host "Demo Shop: http://127.0.0.1:$port/?v=1.0.0   (Ctrl+C to stop)"
& $python -m http.server $port --bind 127.0.0.1 --directory $app
