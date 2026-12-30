# Runs the queued cases that need a person: Emma stays open after each case (-Hold) so that the keys (SPACE at the 16th entry of DOS CAT) are pressed by hand; press Enter here to close it and go on.
# Usage (from this folder):  .\RUN_QUEUE_HOLD.ps1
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
  @{ Block = "B37-redo"; Ids = @("C3079", "C3089", "C3092", "C3094", "C3095", "C3096", "C3097", "C3098", "C3099", "C3100", "C3101") },
  @{ Block = "B38-fix"; Ids = @("C3135", "C3139", "C3140") },
  @{ Block = "B39-keys"; Ids = @("C3158", "C3159", "C3160", "C3161", "C3162", "C3163", "C3164", "C3165", "C3166", "C3167", "C3168", "C3169", "C3170", "C3171", "C3172", "C3173", "C3174") }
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
    if ($q.Ids.Count -gt 0) { & .\RUN_ALL.ps1 -Emma $Emma -Only $q.Ids -WaitS 15 -Hold }
    else { & .\RUN_ALL.ps1 -Emma $Emma -WaitS 15 -Hold }
  } catch { Write-Host "== $b : error $_" }
  Pop-Location
}
Write-Host ("== queue finished, {0:N0} min" -f ((Get-Date) - $t0).TotalMinutes)
