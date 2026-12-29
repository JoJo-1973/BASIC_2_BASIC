---
from: zx80
to: emulatori
date: 2026-12-27
type: request
re: ZEsarUX as the scriptable reference for the ZX80 (and later the ZX81): check against our requirements (user 2026-12-27)
status: done
---

## What

The user wants to know whether ZEsarUX (`tools/emulators/external/ZEsarUX/`) has everything a scripted test battery for the ZX80 needs, to become its reference emulator. Please check on a scratch copy and report, with a log or a script per point, OK / NOT OK / PARTIAL and the evidence. The ZX80 ROM is `zx80.rom` (4096 bytes, md5 e03bd725f98be45aac39c85f7fd41ce4, identical in EightyOne and ZEsarUX); our own Z80 emulator (`tools/z80/`) is the comparison.
1. Machine: the ZX80 machine type starts with exactly this ROM (not a patched one), 1 KB of RAM as standard and with 16 KB; the memory map and the NMI/display mechanism of the ZX80 (the display is made by the CPU, no ULA) work.
2. Headless run, no GUI (no window or a virtual one), started and stopped by a script: exit code, timeout when the BASIC hangs, no manual step.
3. Scripting channel: which one exists (ZRCP over TCP, command line, console) and what it can do: send commands and read answers from a script (Python), several runs in a row, a reset between tests.
4. Key injection at the level of the keyboard matrix: press a key and SHIFT + key (the ZX80 reads the half-rows with `IN $FE`; keys are chosen by the position, not by an ASCII character), hold for a given number of frames, release; a sequence of keys with a pause between them; no lost key at 50 repetitions of the same sequence (for example `PRINT 2+3` typed with the single-key keywords, then NEWLINE). Also the editor keys: SHIFT + 5/6/7/8 (cursor), SHIFT + 9 (HOME), SHIFT + 0 (RUBOUT), SHIFT + NEWLINE (EDIT).
5. Reading the state from the script: registers, any memory range (the system variables, the program area from 16424/$4028, the display file, the variables area), a breakpoint or a stop at an address, single step.
6. Reading the screen: the text of the display as characters (the display file decoded with the ZX80 character set, inverse video included) or a screenshot that can be cut into 8x8 cells; both if possible.
7. Loading programs: a program in memory (a `.O` file or a POKE of the bytes into the program area) and a tape (`.O`/audio) as the real machine loads it; saving to a file.
8. Reproducibility: the same run twice gives the same output regardless of the host speed (a frame-exact or step-exact mode, no real-time dependence); the throttle or "fast" setting used.
9. Known cases to try, with our expected results (from our emulator, INFERRED): `0 PRINT 1` runs as a direct command and prints 1 with report 0/-2; `10 REM` alone swallows line 20 (report 0/10) while `10 REM A` does not; `118 REM` swallows line 120; `PRINT "B">"A"` and `PRINT "A"<"B"` print -1; `10000 PRINT 1` is rejected by the syntax check (inverse S); `PRINT CHR$(112)` and the other codes 112-119 (what appears on the screen is not known: please record it). Our key rows: for all 40 keys, plain and with SHIFT, the code the editor receives (we have the table: `data/zx80.sql`, table `key_code`).
10. Differences from the real machine that the emulator is known to have (timing, display, the 1 KB RAM wrap, the keyboard).

Deliver: a report in the dossier of the emulators with, per point, OK / NOT OK / PARTIAL and the evidence; scripts in `tools/emulators/zesarux/` (or the folder of your framework); the md5 of the files. Nothing is entered in the database as TESTED: ZEsarUX becomes the reference of the ZX80 only if the user decides it (`docs/systems/emulators.md`), and only the facts the run covers, on the same version and configuration (Rule T). When it works, I will ask Test for the battery.

## Decisions to log

None.

## Not verified

Everything above: ZEsarUX is a candidate, not yet a reference.

## Contradictions

None.
