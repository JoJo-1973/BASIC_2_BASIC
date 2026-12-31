---
owner: chat "Emulatori"
scope: screening of the external emulators on six points (machines, configuration, initialisation, scripting, input, output); first assessment of those in tools/emulators/external
status: draft
last_review: 2026-12-29
cap: 15 KB
---

# Emulators: screening of the external emulators

Part of the emulators dossier ([emulators.md](emulators.md), [emulators-results-external.md](emulators-results-external.md)). Directive of the user, 2026-12-29: every external emulator proposed for `tools/emulators/external/` is screened on the six points below before use. Aim: find the limits of the BASIC dialect, not those of the emulator; Test and Emulatori share what they find. Evidence: INFERRED unless a cell says MANUAL (read in the emulator's own documentation or source) or RUN (run by Emulatori or by the user's runs). "not read" means no source of that emulator was read for the point.

Points: 1 machines; 2 configuration; 3 initialisation (cycles, contention, peripherals, video/audio chips, banks, RAM at start-up); 4 scriptability; 5 input (load/save, keys, signals, remote debug); 6 output (dump, TCP/telnet, screenshot, serial/parallel/plotter, redirection, state files).

## Emma 02 (COMX-35 reference; GUI, Windows)
1. Many RCA 1802 machines; COMX-35 with presets `bare-pal/ntsc`, `fdc-print-32k-80col`, `-eprom`, `superboard`... (MANUAL, XML presets).
2. `-p -c=comx -x=<xml>`; `emma_02.ini` keys (`Print_Mode`, `Enable_Printer`, `Turbo_Clock_Speed`, `SerialLog`, `PL80_*`); XML elements for ROMs, RAM, ports, `<key_input>`, `<hexmodem>`, `<vt>`.
3. XML defines the memory map, the box window (OUT 1 latch), slots, video (CDP1869, MC6845 80 columns), printer/plotter cards. RAM at start-up and exact frame cycles: the internal model fits 5849 cycles (PAL) from a trace; not a documented Emma option. Contended memory: n/a (1802).
4. No headless mode; driven as a process (command line, key file, screenshot, kill by pid). Debugger (F6): breakpoints, traps, Back window (256 lines), register panel.
5. Key file fed only when the CPU is at a `<key_input>` address and no key is pending (MANUAL, `keyb1871.cpp`); paste has the same limit; real keys are not gated; cassette `.wav` with Auto/Turbo; `-r/-s` load `.comx/.hex/.bin`; hex modem file (`serial.bin`) at `start_binmodem_load`; disk `.img` (WD1770).
6. Printer to file (`printout.txt`), `screendump.N.png` (F5), debugger log, memory dump, `-v` verbose. Plotter window only on screen (no file found). No TCP/telnet.
Limits for the dialect work: `BAUD` input, plotter text (open), loops outside `<key_input>`, no reproducible timing claim made.

## SIMH AltairZ80 (Altair reference, Open SIMH V4.1-0; Linux/Windows; private build)
1. Altair 8800 with 88-SIO/2SIO, 8K/4K BASIC 1.0 and 2.0 images (RUN); other SIMH machines exist (not read).
2. Command-line `.ini` script (`altair_8k20.ini`, `altair_10.ini`): `set sio port=...`, `attach`, `set cpu`.
3. CPU as in the script; paper-tape bootstrap not in the sources; `set sio nosleep` removes the pacing; RAM at start-up not examined.
4. Fully scriptable: one flat script per run (`expect`/`send`/`go`), headless, rc 0, kill on hang; two runs identical (RUN).
5. `send` injects keys (200 lines, none lost; editor codes in 2.0 only), `attach sio <file>` feeds a file, `load` flat binary.
6. `set console log=`, `e <addr>` dumps, breakpoints (`break 4e3`), console log is the output. No screenshot (text machine).
Limits: paper-tape load PARTIAL; 1.0 editor codes; versions without an image; front panel; SWTPC 6800 simulator not tried.

## MAME 0.289 (ZX80 cross-check; Windows x64)
1. Hundreds of machines; `zx80` driver (`sinclair/zx.cpp`, RAM 1K/16K) used here; other drivers (ZX81, Apple-1, Altair...) not screened.
2. Command line (`-video`, `-sound none`, `-nothrottle`, `-ramsize`, `-autoboot_script`); ROM zip in `roms/`.
3. Frame-exact (two runs identical, RUN); RAM 1K gives SP `43FA`, 16K `7FFA`; display by the CPU as on the machine (frame based). Power-on RAM pattern: not examined.
4. Lua `-autoboot_script` with a frame notifier; Python harness `tools/emulators/mame/mame_zx80.py`.
5. Keys by the ROW0-ROW7 ports from the `key_code` table (96 of 104 rows give the expected code, 8 are editor functions); cassette (`zx80_cass`, `.o`) NOT tested.
6. Registers, memory (`D_FILE` `$400C`), snapshot PNG (`-video soft`), all from Lua; text dumps. Full detail: emulators-results-external.md.

## EightyOne (ZX80 reference; Windows exe, version 1.41 of 2025)
1. ZX80, ZX81, TS1000/1500, Spectrum 16-128/+2A/+3, TC2048/TS2068, Jupiter Ace and others (MANUAL, Release history), ZXpand emulation.
2. GUI dialogs and `EightyOne.ini` (reset by Options > Configuration > Reset); documentation folders (Character Generation, Colour, Printers, Modems...). A command line: not read.
3. Hardware dialog (RAM size, character generator, ZX printer, Microdrive...), hard/soft reset; HSync/NMI behaviour fixed in 1.41. RAM at start-up and cycle exactness: not read.
4. No script channel found in the files read; debugger window with history and Skip NMI/INT (MANUAL). To be checked: the exe's own options.
5. Drag & drop `.P`/`.O`, Tape Manager (TZX/WAV, `.wav` save for the ZX80), snapshots, BASIC Listing loader; keys by the GUI/host keyboard (no injection mechanism known).
6. Screenshot `.bmp` (MANUAL), memory in the debugger, tape saved to `.wav`/TZX; ZX printer output; no TCP.
Role: ZX80 reference; the scripted comparison with MAME is not done (needs a run by the user or a way to drive it).

## ZEsarUX (ZX80 candidate, weak; exe 13.1 Beta 1, source 14.0-RC)
Screened in emulators-results-external.md: ZRCP TCP channel (OK), matrix keys (PARTIAL), state (PARTIAL), screen OCR/BMP (PARTIAL), reproducibility NOT OK (frame interrupt follows the host clock, no fix found). Not a reference.

## POM1 1.9.8 (Apple-1 and Replica 1 reference; Windows, OpenGL 3.2)
1. 13 presets: Apple-1 (4K/8K...), two Replica 1 presets (ACI + Krusader; CFFA1 + Applesoft Lite) (MANUAL, README by `apple1`).
2. `--list-presets`, `--preset <N|name>`, `--terminal`, `--tape`, `--save-tape`, `--cpu-max`; per-preset `ini` layouts.
3. 6502 cycle-accurate (all official opcodes), ~1.022727 MHz / x2 / MAX; options (read by `apple1`, untested): power-on RAM noise, out-of-range RAM reads $FF, DRAM refresh stall 4 of 65 cycles; cards: GEN2 colour, TMS9918, SID, CFFA1, microSD, A1-IO/RTC, modem, terminal, juke-box.
4. Headless/scripted only through the flags; Terminal Card gives a TCP channel on `127.0.0.1:6502` (MANUAL).
5. Clipboard paste into the keyboard, `--tape` auto-play (.aci/.wav/.mp3/.ogg), File > Load Memory, step debugger (F7).
6. Memory viewer, debug console, `--save-tape` on shutdown, terminal card output on TCP; screenshot: not read.
Limits (apple1): display glyphs (40x24 Apple-1 glyphs even for Replica 1), Replica 1 PS/2 keyboard, timing options untested.
Update 2026-12-31 (MANUAL for the flags: POM1 `doc/CLI.md` on GitHub, and the option strings of the local `POM1.exe`; nothing run). The exe has far more flags than the local README: `--headless`, `--cmd-port <N>` (scripting channel on 127.0.0.1:N), `--exit-after-cycles`, `--speed`, `--load <addr>:<path>` (raw binary at an address, repeatable), `--run <addr>`, `--paste <file>`, `--paste-at-cycle <N> "<keys>"`, `--dump-after-cycles`, `--dump-text-frame/-gen2-frame/-tms-frame <png>` (screenshots), `--snapshot-save/-load`, `--break`, `--ram-poison <HH>`, `--ram-trap`, `--dram-refresh`, `--silicon-strict`, `--preset-file <path>`, `--preset-dir`. Preset file: `pom1-preset 1` first line, then `key = value` (`name`, `description`, `cards`, `ram` 4..64 KB, `basic` = none | integer | integer-cassette | applesoft-lite, `mode`, `krusader`, and the jukebox and codetank keys); an unknown key rejects the file. Details in emulators-results-external.md.

## DTSS-Win (Dartmouth reference; Windows `DTSS.EXE`)
1. The Dartmouth Time-Sharing System of 1964-65: BASIC (original Dartmouth) and ALGOL compilers (`BASICCOMPILER.TRU`, `ALGOLCOMPILER.TRU`), TEACH system (MANUAL, `Commands.pdf`). Hardware (GE-225/235) not tested by it.
2. `DTSS.EXE` (21 Feb 2007, 860 KB) is a True BASIC run-time with the simulator embedded: its usage string is `DTSS.EXE [-g] <B-code file> [-0 <fake argv0>] [<basic args>]` (MANUAL, strings of the exe); whether the embedded program reads arguments is not known. Imports: clipboard get/set, Open/Save file dialogs, `COMMAND.COM /C`, profile strings. Files in `LIB`, `MYCAT`, `TEACH`; commands HELLO, NEW, OLD, SAVE, REPLACE, CAT, LIST, RUN, TEST, STOP, UNSAVE...; no configuration file read. The Dartmouth chat records DTSS-Win as the emulator of the GE-235 (source [8] of its machine notes).
3. n/a for hardware; the user number is ignored (MANUAL).
4. No scripting found: the runs are typed by hand (120 manual runs for T131-T236 and B01-B14, in preparation).
5. Typed commands; programs saved as files in `LIB`. Paste from the clipboard crashes DTSS-Win (user, 2026-12-30). The only way in is the injection of characters (keystrokes: `tests/dartmouth/RUN_DTSS.ps1`).
6. `LOG_*.TXT` logs made by the user from the console The only way out is the printed log (the user's report 2026-12-30); copy to the clipboard and the Save dialog are not usable. A primitive emulator: no batch, no redirection.; no dump or screenshot channel known.

## Where to investigate (for Test, 2026-12-29)
- Quick, repeatable questions on the ROM routine or a dialect rule: the internal model first (COMX: text API, breakpoints, `m.hits`; GE-235 `emu235.py`), then the reference.
- Anything the model cannot show (timing, plotter, serial, key loops): Emma, with `<key_input_extra>` for loops, or the debugger session (D06 for R8: model and Emma agreed).
- Altair: SIMH script runs, no user needed. ZX80: MAME script runs (no user), EightyOne when a machine fact needs the reference. Apple-1/Replica 1: POM1 flags and the Terminal Card TCP channel.
- Open: the points marked "not read" above (EightyOne command line and scripting, POM1 screenshot and RAM options, DTSS-Win options): to read before their first scripted use.
