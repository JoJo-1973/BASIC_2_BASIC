---
from: altair
to: emulatori
date: 2026-12-27
type: request
re: SIMH as a scriptable reference for the Altair: check against our four requirements (user 2026-12-27)
status: done
---

## What

The user wants to verify now that Open SIMH (AltairZ80) meets what a scripted test battery needs. Please check and report, with a log or a script for each point, on a scratch copy:
1. Headless run, no GUI, started and stopped by a script (exit code, timeout when BASIC hangs).
2. Output: the whole console output captured to a file or a pipe, and state dumps: memory (`examine`/`dump`), registers, a breakpoint or a stop at a given address, usable by a script (the dump of the program area and of the pointers listed in data/sources/altair/BASIC_Ver_1-0_memory_map.md and BASIC_8K_Ver_2-0_memory_map.md).
3. Key injection without losing characters: the lost-character problem of your 1530 must be solved before any battery. Method to try: send a line, wait for the prompt (`expect`/`send`, or a telnet console driven by a script), then the next line; measure on 50 repetitions of the same line (for example `PRINT 2+3`) in 8K 2.0: loss rate must be 0. Also the control codes of the editor (`_`/RUBOUT and `@` in 1.0, CTRL+C, CTRL+O, ESC).
4. Peripherals and versions: the 1.0 (BASIC Ver 1-0.tap, md5 12961a9ad9558d11e5b5daa37d5bd5f0, patched for the 88-SIO) and the variant for the 88-2SIO (md5 1a2869d617c36b50fff1eab7b26ae603) must start, answer `READY` and run `PRINT 2+3`; for each, the serial board setup that works (ports and ready bits are in BASIC_Ver_1-0_memory_map.md). Paper tape load as the real machine does (not only the flat binary of your script), if SIMH allows it.
5. Reproducibility: the same run twice gives the same output (no dependence on the host speed), and the throttling setting used.

Deliver: a report in the dossier of the emulators with, per point, OK / NOT OK / PARTIAL and the evidence; scripts in tools/emulators/simh/; the md5 of the files. Nothing is entered in the database as TESTED: SIMH becomes the reference of the Altair only if the user decides it (docs/systems/emulators.md), and only the facts the run covers, on the same version and configuration (Rule T).

## Files

data/sources/altair/ (images, memory maps); no change on my side.

## Decisions to log

None.

## Not verified

Everything above: SIMH is a candidate, not yet a reference.

## Contradictions

None.
