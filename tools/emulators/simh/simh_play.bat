@echo off
rem Interactive Altair BASIC on SIMH. Usage: simh_play.bat 8k20 [--auto]   (versions: 8k20, 10, 10-2sio)
rem Set SIMH_BIN to the full path of altairz80.exe first (or put it on PATH).
python -B "%~dp0simh_play.py" %*
