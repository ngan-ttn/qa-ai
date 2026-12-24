$ErrorActionPreference = "Stop"

$toolDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $toolDir

if (-not (Get-Command npm -ErrorAction SilentlyContinue)) {
    throw "npm is required to install the Playwright runtime adapter."
}

# Corporate TLS inspection often needs the Windows certificate store.
if (-not $env:NODE_OPTIONS) {
    $env:NODE_OPTIONS = "--use-system-ca"
}

npm install
npx playwright install chromium

Write-Host "Playwright UI adapter is ready."
Write-Host "Inspect example:"
Write-Host "  node inspect.mjs --url http://127.0.0.1:8780/?v=1.1.0 --viewport 1280x720 --out ..\..\output\playwright-ui"
