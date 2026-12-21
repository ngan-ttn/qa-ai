$ErrorActionPreference = "Stop"

$toolDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = (Get-Command python -ErrorAction Stop).Source
$server = Join-Path $toolDir "dashboard\serve.py"
$url = "http://127.0.0.1:8765"

if (-not (Test-Path $server)) {
    throw "serve.py not found: $server"
}

Start-Process $url
& $python $server
