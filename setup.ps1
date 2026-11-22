# Offline install: checks the vendored files, then installs them into .venv.
$ErrorActionPreference = "Stop"
$root = $PSScriptRoot

foreach ($line in Get-Content -LiteralPath (Join-Path $root "SHA256SUMS")) {
    if (-not $line.Trim()) { continue }
    $want, $file = $line.Trim() -split "\s+", 2
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $root $file)).Hash
    if ($actual -ne $want) { throw "Checksum failed: $file" }
    Write-Host "ok  $file"
}

$venv = Join-Path $root ".venv"
& py -3.12 -m venv $venv
if ($LASTEXITCODE -ne 0) { throw "Could not create .venv. 64-bit Python 3.12 is required." }

$python = Join-Path $venv "Scripts\python.exe"
$wheels = @(Get-ChildItem -LiteralPath (Join-Path $root "wheels") -Filter "*.whl" | ForEach-Object { $_.FullName })

# --no-deps: huggingface_hub is only used for downloading, which this repo never does.
& $python -m pip install --disable-pip-version-check --no-index --no-deps $wheels
if ($LASTEXITCODE -ne 0) { throw "Install failed." }

Write-Host ""
Write-Host "Ready. Try:  .\.venv\Scripts\python.exe mirage.py C:\path\to\photo.jpg"
