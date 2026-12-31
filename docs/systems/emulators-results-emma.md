---
owner: chat "Emulatori"
scope: Emma 02 (COMX-35 reference) survey: what a run can show or write, key feed, plotter text, hex modem input (source reading, not run)
status: draft
last_review: 2026-12-31
cap: 15 KB
---

# Emulators: Emma 02 survey (moved from emulators-results-external.md)

Other external emulators: [emulators-results-external.md](emulators-results-external.md). Screening on six points: [emulators-screening.md](emulators-screening.md).

## What a run can show or write (survey, 2026-12-28)

Read from the help (`emma_02.htb`), the XML presets of the Emma folder (data, Xml, Comx), the strings of the exe and the source (github etxmato/emma_02). Nothing here was run by Emulatori; each line is MANUAL (a document says it) or INFERRED.

| Item | What it gives |
|---|---|
| Start without GUI | `-p -c=comx -x=<xml>` (`-p` portable: data and ini in `data` beside the exe); `-r <file>` loads and runs, `-s` loads only; `-v` verbose. `-c` needs no window. |
| Presets (Comx folder of the Emma XML presets) | `bare-pal/ntsc`, `diagnostic-*(-v1.1)`, `fdc-print-32k-80col` and `-eprom` (parallel printer, PL-80 plotter), `fdc-serial-32k-eprom` (serial), `fdc-thermal-32k-joy` (thermal), `superboard`, `superboard-80col` (parallel + plotter), `*high_speed_direct_connect`. `Comix` has the same set minus serial. |
| Printer | `emma_02.ini`: `Computer/Enable_Printer` (0/1), `Computer/Print_Mode` (0 file, 1 window, 2 plotter; the Windows list lacks the third item, see the plotter message to `test`). File mode: `printerout.txt`, then `printerout.1.txt` ... each start. Window mode: window "Printer Output" (F4 or the printer button); thermal card: window "COMX Thermal Printer Output"; plotter: window "Plotter Output" (ROM `pl80.bin`, character ROM selectable; Print/Preview/Setup buttons). |
| Video | F5 or the Save button: `screendump.N.png` (the extension sets the format); F3 full screen; the 80-column card is a second window/mode. |
| Cassette | `.wav` file with Auto and Turbo options (fast load/save); VU bar; "Memory Access" LOAD/SAVE/RUN of `.comx`, `.hex`, `.bin` ... at chosen addresses. |
| Disk | WD1770/1793 drives 0-3 as `.img` (FDC GUI); HD mode maps a host directory (128 files, ~300 KB each). |
| Keys | Key file (text typed at start or reset; COMX: one extra empty first line); paste CTRL+V; F1 help, F2 main window, F4 printer window, F5 video dump, F6 debug, F7 runtime menu, F12 reset. |
| Other ini keys | `Computer/Volume`, `Turbo_Clock_Speed`, `Enable_Real_Cassette`, `DisableNvRam`, `SerialLog`, `Enable_Vt_*` (serial terminal), `Dir/Computer/XmlFile`, `Computer/XmlGui/*`. |
| Debugger | trace, breakpoints, memory dump (the `.log` and dump outputs are those used by `test`: see tests/PROCEDURE.md). |
Not checked: that each F-key works in `-c` mode (the runtime menu F7 says some panels are reached from there); the serial terminal output file names.

**Plotter text and hex modem input (source reading, 2026-12-28/29, not run on Emma).** Plotter window (`Print_Mode=2`): text goes through `PrinterCanvas::printCharacter`, which silently draws nothing when the system ROM `pl80.bin` was not found (`readPlotterRom` opens `dir + file`, no separator added); graphics lines need no ROM. `pl80.bin` of our copy parses to 224 glyphs (characters 32-255). Set 0 needs no CHAR ROM (that one adds sets 1-5, selected by `CHR$(12)` + number). ini keys `PL80_Rom_Files` (directory), `PL80_Rom_File`, `PL80_Extension_Rom_File`; the Windows ini files of our copy do not hold them. Hex modem on the COMX: `<hexmodem>` of the `hsdc` XML is empty (no baud); the baud values are in `<vt>` (9600). The feed of `serial.bin` is started by `start_binmodem_load 0xe15`; its code was not found in the source reached. Cause of the blank plotter text is OPEN (ROM path suspected; check by choosing `pl80.bin` with the ROM button).

