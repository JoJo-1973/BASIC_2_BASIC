# DBG_START.ps1 - starts Emma 02 for ONE hand-run debugger session (D01..D05) and leaves it open. NOT RUN YET (written 21/12/2026).
# Usage (PowerShell, from this folder):  .\DBG_START.ps1 -Id D01 -Emma "C:\...\Emma_02" -Hand
# Uses the same private copy of Emma as RUN_ALL.ps1 (default %LOCALAPPDATA%\B2B_comx35_emma, created from -Emma if missing); the original is not touched.
# Emma is NOT stopped by this script: close it yourself when the session is done. Debugger steps: tests/PROCEDURE.md, section "Emma debugger sessions".
param([Parameter(Mandatory=$true)][ValidateSet("D01","D02","D03","D04","D05","D06","D07","D08","D09","K01","K02")][string]$Id, [Parameter(Mandatory=$true)][string]$Emma, [string]$Work = "$env:LOCALAPPDATA\B2B_comx35_emma", [switch]$Hand, [switch]$Gui)   # -Hand: no key file, you type the keys of the session yourself (recommended: the debugger can be armed before the first key)
$app = Join-Path $Work "emma"
if (-not (Test-Path $app)) { Copy-Item $Emma $app -Recurse }
$vt = Join-Path $app "data\Comx\vt100.bin"; if (-not (Test-Path $vt)) { Copy-Item (Join-Path $app "data\Elf\vt100.bin") $vt }
# ESC and CTRL+V must reach the emulated COMX (D7 keys, CNTL+V) and not end Emma / paste text: Use_Exit_Key=0 and Use_Ctrlv_Key=0 (names from Emulatori, the 0 value assumed by analogy, not read) in the private copy (RUN_ALL.ps1 sets it to 1 again at its next run)
$ini = Join-Path $app "emma_02.ini"
if (Test-Path $ini) { $t = Get-Content $ini -Raw; $t = $t -replace "(?m)^Use_Exit_Key=.*$", "Use_Exit_Key=0"; $t = $t -replace "(?m)^Use_Ctrlv_Key=.*$", "Use_Ctrlv_Key=0"; Set-Content $ini $t -NoNewline } else { Write-Warning "no emma_02.ini yet in the private copy: after the first run check Use_Exit_Key in it" }
$dir = Join-Path $app "data\Comx\b2b\run\$Id"
New-Item -ItemType Directory -Force $dir | Out-Null
Copy-Item (Join-Path $PSScriptRoot "$Id.key.txt") $dir -Force
$xmlName = if ($Hand) { "b2b_${Id}_hand.xml" } else { "b2b_$Id.xml" }
Copy-Item (Join-Path $PSScriptRoot $xmlName) (Join-Path $app "data\Xml\Comx") -Force
if ($Gui) {
  # -Gui: starts the main Emma window (with the Debugger tab). With -c=comx Emma starts WITHOUT the GUI (help page MainCommandLine), so no Debugger tab. In the window: COMX-35, configuration file $xmlName, then Start (menu path not verified).
  Start-Process (Join-Path $app "Emma 02.exe") -ArgumentList "-p","-ns" -WorkingDirectory $app
  Write-Host "Emma GUI started. Choose the COMX-35, load the configuration $xmlName (folder data\Xml\Comx) and start it; then use the Debugger tab."
} else {
  Start-Process (Join-Path $app "Emma 02.exe") -ArgumentList "-p","-c=comx","-x=$xmlName" -WorkingDirectory $app
}
Write-Host "Emma started with $Id. Trace logs: save them with the Log button of the Debugger tab (1802 sub-tab) into this folder as $Id-<step>.log"
