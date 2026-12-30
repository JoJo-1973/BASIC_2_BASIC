# Plotter cases that need a person (BS and VT): the script loads pl80.bin, types RUN, then leaves Emma open; you take the screenshot of the plotter window yourself, then press Enter here.
# Usage (from this folder):  .\RUN_QUEUE_PLOTTER.ps1
param([string]$Emma = "C:\Users\stefa\Documents\BASIC_2_BASIC\tools\emulators\external\Emma_02")
Push-Location (Join-Path $PSScriptRoot "B38-fix")
try { & .\RUN_ALL.ps1 -Emma $Emma -Only C3139, C3140 -WaitS 15 -Hold } catch { Write-Host "error $_" }
Pop-Location
