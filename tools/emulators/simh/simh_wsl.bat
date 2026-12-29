@echo off
rem Interactive Altair BASIC on SIMH inside WSL. Usage: simh_wsl.bat 8k20 [--auto]   (versions: 8k20, 10, 10-2sio)
rem First run builds the simulator in WSL (needs: wsl --install -d Ubuntu, then sudo apt install -y build-essential python3).
set "D=%~dp0"
for /f "delims=" %%i in ('wsl wslpath -a "%D%."') do set "W=%%i"
wsl bash "%W%/simh_wsl.sh" %*
