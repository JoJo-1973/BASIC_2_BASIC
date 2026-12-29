---
owner: chat "Emulatori"
scope: checks of external emulators as scripted references (SIMH AltairZ80, ZEsarUX ZX80): requirement tables, evidence
status: draft
last_review: 2026-12-28
cap: 15 KB
---

# Emulators: results on external emulators

Part of the emulators dossier ([emulators.md](emulators.md), [emulators-results.md](emulators-results.md)). INFERRED unless stated; Nothing here is TESTED in the database.

**SIMH AltairZ80 as a scripted reference for the Altair** (candidate, not a reference; `tools/emulators/simh/simh_check.py`, run 2026-12-27 on Open SIMH V4.1-0 git 87eb7d5e, private build `make altairz80` in a scratch copy; INFERRED):

| Point | Verdict | Evidence |
|---|---|---|
| 1 Headless, start/stop by script | OK | no GUI; exit code 0 on a normal run; a hang is killed by `timeout -s KILL` (rc 137). |
| 2 Capture and state dumps | OK | `set console log=` writes the whole console; `e 23c-24b`, `e PC`, `e A`, `e SP`, `e HL` print values (after `10 A=7`, `RUN`: TXTTAB `023E` = `177F`); `break 4e3` stops with `Breakpoint, PC: 004E3`. |
| 3 Key injection | OK | one flat script per run: `expect "<prompt>"`, `go`, `send "<line>\r"` (script `simh_run.py`). 200 lines `PRINT i+7i` in 8K 2.0: 0 lost. `set sio nosleep` is needed (without it a step takes about 3 s of wall time). The earlier loss with `attach sio file` came from the file being delivered faster than BASIC polls. A line entered with a line number gives no `OK`: wait for its echo instead. Editor codes in 2.0: `_` rubout, `@` kills the line, CTRL+C gives `BREAK IN n`, CTRL+O hides the output, ESC is ignored. Not tested: the same codes in 1.0. |
| 4 Versions | OK / PARTIAL | 1.0 patched for the 88-SIO (ports 0/1 set by `set sio port=...`) and the 2SIO variant (default ports 10/11, no setting) both start, answer `READY`, `PRINT 2+3` gives 5, `PRINT SIN(1)` gives .841471. Paper tape: the bytes can be fed with `attach sio <file>`, but the bootstrap toggled in on the real machine is not in the sources: only the flat binary (`load`) is run. PARTIAL. |
| 5 Reproducibility | OK | two runs of 200 lines give identical console logs (md5 573f57009c5943bfc5d328a1789fbb7b); no throttle is set and the run is paced by `expect`, not by the host speed. |

Files: `simh_run.py` (driver), `simh_check.py` (the five checks), `altair_8k20.ini`, `altair_10.ini`, `mits_tap2bin.py`. The binary is not in the repository.

**ZEsarUX as a scripted reference for the ZX80** (candidate; `tools/emulators/zesarux/`, run 2026-12-27; INFERRED). `tools/emulators/external/ZEsarUX/` holds a Windows build (`zesarux.exe`, 13.1 Beta 1) that does not run in the Linux workspace, so the checks use a Linux build of the public source (version 14.0-RC, git 8096570, `configure` with only the `stdout/null` drivers, 22 s with `make -j4`) in a scratch copy: the version differs from the exe, so every result must be repeated on the exe before ZEsarUX becomes a reference.

| Point | Verdict | Evidence |
|---|---|---|
| 1 Machine | PARTIAL | On the exe `--zx8081mem 16` still gives SP `43FA` (1 KB): the option has no effect there or the stack is not at the top of RAM, to check. `--machine ZX80`: ROM 4096 bytes, md5 e03bd725f98be45aac39c85f7fd41ce4 (as `zx80.rom`); `--zx8081mem 1` gives SP `43FA` after the boot, `16` gives `7FFA`; the display is made by the CPU (the ROM runs a HALT loop in the mirror at `C02C-C048`). The NMI mechanism and the memory wrap were not examined. |
| 2 Headless | OK / PARTIAL | `--vo null --ao null --noconfigfile`; ends with `exit-emulator` (rc 0 on Linux; on the Windows exe the process was still alive after 5 s and was killed, rc -9: wait longer); started and killed by the script. |
| 3 Scripting channel | OK | ZRCP over TCP (`--enable-remoteprotocol --remoteprotocol-port`), text commands, a Python client (`zrcp.py`); several runs in a row (a new process each), `reset-cpu` and `hard-reset-cpu` exist (not tried). |
| 4 Keys | PARTIAL | `set-ui-io-ports <8 half-rows + joystick>` sets the keyboard matrix directly (bit = 0 pressed), so keys are chosen by position, SHIFT included; `zx80_keys.py` presses (row, bit) for a number of opcodes. Pressing P and the digit changed the display file. The 50-repetition loss test, the editor keys and the codes of the 40 keys were not run. |
| 5 State | PARTIAL | `get-registers`, `read-memory a n`, `enter-cpu-step`, `run N` (N opcodes), `cpu-step`, `set-breakpoint` / `enable-breakpoints` exist. A breakpoint stop was not confirmed (the test run ended at its opcode limit). |
| 6 Screen | PARTIAL | The display file is read from memory (`D_FILE` at `$400C`, end `$4010`) and decoded by our code; `get-ocr` returns text and `save-screen` writes a BMP (312630 bytes) with the null driver and with a window, on the Linux build and on the exe (the first test of 2026-12-27 used a wrong path); the OCR is not yet checked against the display file (3 non-blank characters after P, 2, +, 3 on the exe). |
| 7 Loading | NOT TESTED | `smartload`, `write-memory`, `load-binary`, `save-binary`, `realtape-open` exist; none was run. |
| 8 Reproducibility | NOT OK | Three boots with `run 1000000` end at different places (`C02C`, `0046`, `C036`): the interrupt/display timing depends on the host, also with `--disable-autoframeskip`. A frame-exact mode was not found. Same on the user's exe (13.1 Beta 1, `zesarux_win_check.py`, 2026-12-27): five option sets (default, no autoframeskip, frameskip 0, realvideo, speed 10000%), none reproducible. Causes found (Linux build, 2026-12-27): the emulator runs free for an unpredictable number of opcodes before ZRCP can stop it (starting in step mode, a breakpoint at `PC=0` or `PC=0261`, `hard-reset-cpu` do not give a fixed start); after `snapshot-load` the start is identical and `run 1000` gives identical states, but `run 50000` does not: the frame interrupt of the ZX80 falls at different opcodes, so it follows the host clock. No option to fix it was found. |
| 9-10 Known cases, differences | NOT TESTED | needs 4, 6 and 8 first. |

Files: `zrcp.py` (client), `zx80_keys.py` (matrix), `zesarux_probe.py` (points 1, 2, 5, 8).

## MAME as a scripted reference for the ZX80 (2026-12-28)

MAME 0.289 (official Windows x64 build), driver `zx80` (`sinclair/zx.cpp`), ROM `zx80.zip` made from our `zx80.rom` (CRC 4c7fc597). Tools: `tools/emulators/mame/` (`mame_zx80.py` plus the check scripts). Lua plan through `-autoboot_script`, `-nothrottle`, `-video none`. Results INFERRED; the ZX80 reference stays EightyOne until the user decides.

| Point | Result | Notes |
|---|---|---|
| 1 Machine | OK | `-ramsize 1K` gives SP `43FA`, `16K` gives `7FFA`. `-verifyroms` reports "bad" only because the alternate BIOS `aszmic.rom` is not in the zip (not needed to run). |
| 2 Headless | OK | no window, no sound, ends by itself, rc 0. |
| 3 Scripting channel | OK | Lua file generated by Python, results in a text dump (registers, memory ranges, display file) at chosen frames. |
| 4 Keys | OK | the 8 half-rows are set from the `key_code` positions (`hw_y` = row, `hw_x` = bit); hold 3, 6 or 12 frames gives identical results. |
| 5 State | OK | registers, RAM and the display file (`D_FILE` `$400C`) are read at chosen frames. |
| 6 Screen | OK | display file decoded with `glyph` of charset 1; PNG snapshot also works (`-video soft`). |
| 7 Loading | NOT TESTED | the machine has a cassette (`zx80_cass`, `.o` format); not run. |
| 8 Reproducibility | OK | two runs of the same plan give identical registers, RAM and display file (frame based, independent of the host speed). |
| 9 Known cases | PARTIAL | `PRINT 1` shows `1` and `0/-2`; `PRINT 1+2` shows `3` and `0/-2`; `10 PRINT 1` is stored as `00 0A F4 1D 76`, as in the dossier. Key table: 96 of the 104 rows of `key_code` give the expected code (K, L and SHIFT planes). The other 8 (SHIFT+0, 5, 6, 7, 8, 9, NEWLINE, SHIFT+NEWLINE: codes 112-119) are editing functions that are executed and not stored in the edit line: not comparable this way. Part C (all as predicted by the ROM reading of `zx80`, except the last line): `118 REM A` is stored and listed as `118>REM A`; `10000 PRINT 1` is rejected (error cursor `S`, nothing stored); `"A"="A"`, `"A"<"B"`, `"B">"A"` print `-1` and `0/-2`; `PRINT CHR$(112)` to `CHR$(119)` print one `?` (screen code `$0F`) and `0/-2`, also for 118 (explained by `zx80` from the ROM listing: PRINT sends string bytes with bit 6 set to PO-TOKEN, which prints `?` below `$D4`, so 118 prints `?` too; EightyOne still to compare). |
| 10 Differences | NOT TESTED | needs EightyOne on the same plans. |

Note: PRINT is the key O in K mode (code `$F4`); P gives `$F5`, a `?` token (message of `zx80`, 2026-12-28).

## Emma 02 (COMX reference): what a run can show or write (survey, 2026-12-28)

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
