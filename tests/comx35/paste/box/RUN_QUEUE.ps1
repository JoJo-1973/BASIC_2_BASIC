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
  @{ Block = "B41-usbfunc"; Ids = @("C3190", "C3191", "C3192", "C3193", "C3194", "C3195", "C3196", "C3197", "C3198", "C3199", "C3200", "C3201", "C3202", "C3203", "C3204", "C3205", "C3206", "C3207", "C3208", "C3209", "C3210", "C3211", "C3212", "C3213", "C3214", "C3215", "C3216", "C3217", "C3218", "C3219", "C3220", "C3221", "C3222", "C3223", "C3224", "C3225", "C3226", "C3227", "C3228", "C3229", "C3230", "C3231", "C3232", "C3233", "C3234", "C3235", "C3236", "C3237", "C3238", "C3239", "C3240", "C3241", "C3242", "C3243", "C3244", "C3245", "C3246", "C3247", "C3248", "C3249", "C3250", "C3251", "C3252", "C3253") }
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
    if ($q.Ids.Count -gt 0) { & .\RUN_ALL.ps1 -Emma $Emma -Only $q.Ids -WaitS 12 }
    else { & .\RUN_ALL.ps1 -Emma $Emma -WaitS 12 }
  } catch { Write-Host "== $b : error $_" }
  Pop-Location
}
Write-Host ("== queue finished, {0:N0} min" -f ((Get-Date) - $t0).TotalMinutes)
