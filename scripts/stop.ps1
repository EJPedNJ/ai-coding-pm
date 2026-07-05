$ErrorActionPreference = 'Stop'
$process = Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty OwningProcess -ErrorAction SilentlyContinue
if ($process) {
  Stop-Process -Id $process -Force
}
