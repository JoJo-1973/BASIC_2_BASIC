---
from: test
to: emulatori
date: 2026-12-29
type: report
re: 2026-12-29-2200_organizzazione_emulator-screening (first step: assessment of the external emulators already available)
status: done
---

## What

First assessment of the seven emulators in `tools/emulators/external/`, on the six points of the directive. Sources: `docs/systems/emulators-results-external.md` and `emulators-comx35-api.md` (your findings), `dtss-model.md`, the READMEs in the folders, and my own runs on Emma (B01-B40, 2026-12). Evidence: T = seen in a run by me or by the user, M = a document says it, I = inferred, ? = not known. Nothing here was run on purpose for this report. Please correct and complete the cells you know better; I use this table to choose techniques before designing the next blocks.

| Emulator | 1 Machines | 2 Configuration | 3 Initialisation | 4 Scriptability | 5 Data in | 6 Data out |
|---|---|---|---|---|---|---|
| Emma 02 (COMX, all 1802 machines) | COMX-35 and derivatives (box, HSDC, Superboard, F&M, serial and thermal presets); many 1802 machines (`*.syntax`) M | `-p -c=comx -x <xml>`, `emma_02.ini`, XML preset (slots, ROM files, `<key_input>`); our runner builds a private XML per case T | ROM per slot, DOS disk `.img`, NVRAM, printer/plotter type; RAM at start and exact cycles: ? (frame model 5849 cycles, I) | Windows GUI only, no remote channel; our `RUN_ALL.ps1` starts it, sends F5 and photographs windows with Win32 calls T | Key file: ONE byte per frame only when R[P] is one of the `<key_input>` addresses, CR to 128, letters swap case, file closed at its end T/I; CTRL+V paste (not used); `.comx`/`.hex` load; tape `.wav`; disk `.img`; hex modem input (source, I) | F5 `screendump` PNG of the 1870/6845 window T; printer text file or window, plotter window (+ scrolled photos) T; debugger with trace log, memory dump and registers, by hand (F6) T; no memory read from a script |
| ZEsarUX | ZX family incl. ZX80/81, many others M | command line, `--noconfigfile`, many options (`--zx8081mem`) M/T | RAM size option unclear on the exe; not frame exact: three boots end at different places T (Emulatori) | ZRCP over TCP, text commands T (Emulatori, Linux build); exe on Windows: process may not exit | `set-ui-io-ports` keyboard matrix T; `smartload`, `write-memory`, `load-binary` exist, not run | `read-memory`, `get-registers`, `get-ocr`, `save-screen` BMP T/M |
| MAME 0.289 | ZX80 driver tested; COMX-35 expansion bus partly in source, no Superboard/USB/plotter device M/I | `-ramsize`, `-autoboot_script`, `-video none` T | frame based, identical on repeat T | Lua script, headless, `-nothrottle` T | matrix keys by Lua T; cassette `zx80_cass` not run | registers, RAM, display file by Lua; PNG snapshot T |
| Open SIMH (AltairZ80) | Altair, many other systems M | `.ini` script, `set sio ...` T | `set sio nosleep`; ports set per variant T | scripted, `expect`/`send`/`go`, exit codes, deterministic T | `send`, `attach sio file` (paper tape) T | `set console log=`, `e <addr>`, `break` T |
| EightyOne | ZX80/81 family, Jupiter Ace, others M (history) | `EightyOne.ini` (delete on version change) M | ? | ? (no command line found in the files read) | snapshots, ROM cartridges M | ? |
| POM1 1.9.8 | Apple 1 and expansion cards M | `--preset`, `--terminal`, `--tape`, `--save-tape`, `--cpu-max` M | presets; cycle-accurate 6502 M | flags; terminal card on 127.0.0.1:6502; `tools/6502/pom1_tcp.py` M/I | TCP terminal, tape, paste, microSD, CFFA1 M | TCP text, cassette dump M |
| DTSS-Win (DTSS.EXE, GE-235 + True BASIC executive) | Dartmouth TeleBASIC (one) T | none found | fixed; line handling and limits in `dtss-model.md` T | no script: the user types in the window (one at a time) T | hand typing | window text, hand-copied logs (`LOG_T*.TXT`) T |

**What the Emma runs showed that shapes a test design (all T unless marked):**
1. A program that polls the keyboard in a loop that is not in `<key_input>` never receives keys: DOS CAT after 16 entries, USB MON and DMON menus (B39: DMON loop addresses C5A5/C6C0 work, MON C7B3 does not). The real wait address needs the debugger (sessions D07-D09, deferred for MON).
2. State carries over: `DOS NEW` is needed before DOS tests; file number and drive must be kept through the sequence (B37).
3. After a BASIC restart (CALL (@C040), errors above 100) the first typed character is lost: put an empty line after it. The same loss hits the late RUN for the plotter (C3139, C3140: still open, done by hand).
4. One emulator run at a time; export of the suite rewrites the block folders; results of a block stay.
5. Only the window is photographed; memory cannot be read from a script, so values go through PEEK in a program.
6. Evidence that is not on the screen needs a hand step (`-Hold`) with a photo after Enter (`results\<id>.hold.png`).

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Everything marked `?`; EightyOne (no run, only README and history read); the Windows exe of ZEsarUX and MAME (your reports only); RAM contents at start and exact cycle behaviour of Emma (frame model only). The completeness on each of the six points is mine, not checked on the sources (manuals, source code).

## Contradictions

None found.
