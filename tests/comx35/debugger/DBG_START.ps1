# DBG_START.ps1 - starts Emma 02 for ONE hand-run debugger session (D01..D04) and leaves it open. NOT RUN YET (written 21/12/2026).
# Usage (PowerShell, from this folder):  .\DBG_START.ps1 -Id D01 -Emma "C:\...\Emma_02" -Hand
# Uses the same private copy of Emma as RUN_ALL.ps1 (default %LOCALAPPDATA%\B2B_comx35_emma, created from -Emma if missing); the original is not touched.
# Emma is NOT stopped by this script: close it yourself when the session is done. Debugger steps: tests/PROCEDURE.md, section "Emma debugger sessions".
param([Parameter(Mandatory=$true)][ValidateSet("D01","D02","D03","D04")][string]$Id, [Parameter(Mandatory=$true)][string]$Emma, [string]$Work = "$env:LOCALAPPDATA\B2B_comx35_emma", [switch]$Hand)   # -Hand: no key file, you type the keys of the session yourself (recommended: the debugger can be armed before the first key)
$app = Join-Path $Work "emma"
if (-not (Test-Path $app)) { Copy-Item $Emma $app -Recurse }
$vt = Join-Path $app "data\Comx\vt100.bin"; if (-not (Test-Path $vt)) { Copy-Item (Join-Path $app "data\Elf\vt100.bin") $vt }
$dir = Join-Path $app "data\Comx\b2b\run\$Id"
New-Item -ItemType Directory -Force $dir | Out-Null
Copy-Item (Join-Path $PSScriptRoot "$Id.key.txt") $dir -Force
$xmlName = if ($Hand) { "b2b_${Id}_hand.xml" } else { "b2b_$Id.xml" }
Copy-Item (Join-Path $PSScriptRoot $xmlName) (Join-Path $app "data\Xml\Comx") -Force
Start-Process (Join-Path $app "Emma 02.exe") -ArgumentList "-p","-c=comx","-x=$xmlName" -WorkingDirectory $app
Write-Host "Emma started with $Id. Trace logs: save them with the Log button of the Debugger tab (1802 sub-tab) into this folder as $Id-<step>.log"
