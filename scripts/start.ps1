$ErrorActionPreference = 'Stop'
$repoRoot = Split-Path -Parent $PSScriptRoot
$backendDir = Join-Path $repoRoot 'backend'
$venvPython = Join-Path $repoRoot '.venv'
$venvPython = Join-Path $venvPython 'Scripts/python.exe'

Set-Location $backendDir

if (Test-Path $venvPython) {
  & $venvPython -m uvicorn app.main:app --host 0.0.0.0 --port 8000
} else {
  $pythonCommand = Get-Command python -ErrorAction SilentlyContinue
  if (-not $pythonCommand) {
    $pythonCommand = Get-Command py -ErrorAction SilentlyContinue
  }

  if (-not $pythonCommand) {
    Write-Error 'Python is required but was not found on PATH.'
    exit 1
  }

  & $pythonCommand.Source -m uvicorn app.main:app --host 0.0.0.0 --port 8000
}
