@echo off
rem Checks ZEsarUX (ZX80) with the exe of tools\emulators\external\ZEsarUX. Needs Python. Writes zesarux_report.txt here.
rem Optional argument: another zesarux.exe path.
python -B "%~dp0zesarux_win_check.py" %*
echo.
echo Report: %~dp0zesarux_report.txt
pause
