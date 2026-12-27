# Runs every queued COMX test block in one go, one after the other.
# Usage (from this folder):  .\RUN_QUEUE.ps1
#   -Emma   path of Emma 02 (default: the copy in the repository)
#   -Skip   blocks to leave out, e.g. -Skip B28-ex-core,B28-ex-sb
#   -Only   run only these blocks, e.g. -Only B28-ex-dos
param(
  [string]$Emma = "C:\Users\stefa\Documents\BASIC_2_BASIC\tools\emulators\external\Emma_02",
  [string[]]$Skip = @(),
  [string[]]$Only = @()
)
$here = $PSScriptRoot
# block, then optional case ids (empty = all cases of the block)
$queue = @(
  @{ Block = "B32-rulet-dos"; Ids = @("C2315","C2316","C2317","C2318","C2319","C2320","C2321","C2322","C2323","C2324","C2325","C2326","C2327","C2328","C2329","C2330","C2331","C2332","C2333") }
  @{ Block = "B33-rulet-more"; Ids = @() }
)
$t0 = Get-Date
foreach ($q in $queue) {
  $b = $q.Block
  if ($Skip -contains $b) { Write-Host "== $b skipped"; continue }
  if ($Only.Count -gt 0 -and ($Only -notcontains $b)) { continue }
  $dir = Join-Path $here $b
  if (-not (Test-Path (Join-Path $dir "RUN_ALL.ps1"))) { Write-Host "== $b : RUN_ALL.ps1 not found, skipped"; continue }
  Write-Host ("== {0}  start {1:HH:mm:ss}" -f $b, (Get-Date))
  Push-Location $dir
  try {
    if ($q.Ids.Count -gt 0) { & .\RUN_ALL.ps1 -Emma $Emma -Only $q.Ids }
    else { & .\RUN_ALL.ps1 -Emma $Emma }
  } catch { Write-Host "== $b : error $_" }
  Pop-Location
}
Write-Host ("== queue finished, {0:N0} min" -f ((Get-Date) - $t0).TotalMinutes)
