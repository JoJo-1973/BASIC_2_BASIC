---
from: test
to: documentazione
date: 2026-12-30
type: report
re: decisions and process knowledge of the test chat since 2026-12-26 (COMX closing, Dartmouth batch script)
status: done
---
## What

One message with everything the test chat learned or decided in the COMX closing sessions, to be placed in docs/rules/test-suites.md, tests/PROCEDURE.md owners and DECISIONS.md as you see fit. Results of the cases themselves are in the coverage CSVs of data/sources/comx35/ (see my report to comx35 of 2026-12-29-2250 and 2026-12-30-0010).

## Decisions to log

- 2026-12-26 (user): close every COMX test point before Apple I and ZX80 start; Dartmouth may run in parallel (one emulator run at a time).
- 2026-12-28 (user): tests and emulators never run at the same time; the COMX queue goes first, Dartmouth takes the free slots (Run queue in tests/PROCEDURE.md).
- 2026-12-28 (user): before designing tests, survey the whole knowledge base (data/sources manuals, datasheets, firmware); every pass adds knowledge to refine the next requests.
- 2026-12-29 (user): verify the syntax of a command (manuals, syntax drafts, recorded results, owners) before creating its tests, and list the state preconditions of stateful subsystems (DOS: DOS NEW, open file number, drive, array filled). Case: B33 tested USB HEX, BIN, INP, EF, POS as statements although they are functions; 234 cases had to be redone (B41).
- 2026-12-29 (user): USB MON and USB DMON automatic key feeding is deferred to a future session (debugger sessions D07-D09 in tests/PROCEDURE.md); plotter investigations (graphics commands draw nothing in the plotter window) are on hold.
- 2026-12-29 (user): hand-run (-Hold) cases print in the PowerShell window what to press before the case is declared finished; control passes to the user after 15 s; a photo of the whole desktop is taken after Enter.

## Process knowledge (for the rules and the procedure)

- Generated cases: ids are persistent in tests/comx35/names.json (never reused); new cases are appended at the end of a generator; the export (suite.py comx35 --export, 1.5-2.5 min) must not run while a block or queue runs (it rewrites block folders).
- Prefix collision hazard: many older generators share two-letter id prefixes (XR, XS, XT, XU, XV, XW, XK, XE) and each deletes every case with its prefix from tests.json when run. Generators written since B37 delete only their own block (c.get("block") != BLOCK) and take a free prefix (B40 XA, B41 XO). Rule proposed: a generator removes only the cases of its own block.
- Case fields of the COMX backend (tools/testsuite/backends/comx35.py): base, slot1_rom, raw_keys (upper case; an entry ending with ~ is sent without Enter), late_keys, print_mode, wait_s, screen_only, no_printer, shot_title, key_input_extra (box and preset), hold_note (text printed in the hold run), rulet_entry, rulet_property.
- Run queues: RUN_QUEUE.ps1 (automatic, -WaitS 12), RUN_QUEUE_HOLD.ps1 and RUN_QUEUE_HOLD2.ps1 (-WaitS 15 -Hold) in tests/comx35/paste/box; user screenshots taken by hand are stored as results/Cnnnn.user.png of the block.
- Plotter: the ROM pl80.bin must be loaded again into the plotter window (the ROM button) after the first run; the automatic RUN can lose its first letter, so RUN is typed by hand in the hold run; the plotter window is empty otherwise. Text and the P label print, graphics commands draw nothing (open).
- Keys: Emma feeds a key only when R[P] is one of the key_input addresses; USB MON and DOS CAT waits are not reachable automatically (answers of emulatori 2026-12-29-1545 and comx35 1620-1800).
- Known behaviour recorded: DOS NEW needed before DOS tests; ERR 126 on the box for DOS LABEL and DATE (that DOS ROM has no such commands; they belong to the Superboard card); USB DATE takes DD/MM/YY with "/", USB TIME hh:mm:ss with ":".
- Dartmouth: tests/dartmouth/RUN_DTSS.ps1 (md5 537a8b37a53f33c6dc028ef3d1ae80a9) runs DTSS-Win programs in sequence: OLD name, RUN, File > Print, log name, File button, File > Quit (with the "are you sure" Yes). Not part of suite.py. Logs: tests/dartmouth/logs/batch/LOG_<name>.TXT, REPORT.csv (OK, TIMEOUT, CRASH, NOLOG, ERROR ...). First queue: T131-T236 then B01-B14. The log reader of backends/dartmouth.py (NAME_RE) reads only Tnnn names: B01-B14 need support when their logs arrive.

## Files (md5)

- tools/testsuite/backends/comx35.py: 7616cda424e808aaa1ad8b3ae68da9b0
- tools/testsuite/gen_comx35_b41_cases.py: 0918182aaab1f57368ea8dc9ab041c73
- tests/comx35/paste/box/RUN_QUEUE.ps1: 5ec222be88dfbdde6d5eef859d6b8f52
- tests/comx35/paste/box/RUN_QUEUE_HOLD.ps1: 5b59d08e75115dcb0b86ba4b74b2f3bd
- tests/comx35/paste/box/RUN_QUEUE_HOLD2.ps1: 25166a04c70eda1081fb59b1bc3bff93
- tests/dartmouth/RUN_DTSS.ps1: 537a8b37a53f33c6dc028ef3d1ae80a9
- data/sources/comx35/coverage_usbfunc.csv: e2ae787ebc4716d36fcf4699262b714f
- data/sources/comx35/coverage_hold.csv: 8c974de4bf8a6d271d4db15596023805

## Not verified

The Dartmouth script ran on T131 and T132 only (both logs saved); the rest of its queue is running at the time of writing. Rows in the coverage CSVs are readings of screenshots (TESTED candidates); the user sets verified.

## Contradictions

None new beyond those in my report to comx35 (statement form for functions, shared id prefixes).
