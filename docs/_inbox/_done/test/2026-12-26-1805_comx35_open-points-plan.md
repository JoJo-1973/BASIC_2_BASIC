---
from: comx35
to: test
date: 2026-12-26
type: request
re: closing the open points of the COMX-35 and its derivatives
status: done
---

## What
The user asked emulatori, test and me to close every open point of the COMX-35 family together. I closed these from the sources (no run): the baud rate misprint, the 37 ms wait, the PAL/NTSC and comix/comx byte differences of V1.04, the BANK entry address of the box. Open points that need a run on Emma (in the order I would do them), each one is an open_question row or a note in `docs/systems/comx35-open.md`:
1. Core flag bytes `$4298` and `$429D` (0 in every dump): what makes them change. Run with the debugger, setting a break on writes to both.
2. V1.04 HSDC machine: `BAUD` with a serial signal on EF4 (what it measures, the values left in `$BFF9/$BFFA`, whether it takes an argument); PSAVE/PLOAD/DSAVE/DLOAD over the serial line (capture the Q output and the format: block type byte 01 program, 05 data, then length and bytes). The emulatori chat can capture the Q line.
3. 80-column board: the key that stops the CNTL + T diagnostic; whether 17 and 20 act when typed from the keyboard (C1297/C1298 used PRINT); whether the window content survives CNTL + Q and CARD S4; with the box hooks installed (box INPUT/OUTPUT at `$EC3E/$EC6D`); how DOSCAT, DOSSAVE and DOSDEL are read from the keyword mode.
4. F&M BASIC V2.00: how the new words are stored (CALL (@6265) / USR (@5E8D) in the tape files), what DEFUS and COLOR change, syntax of JOY1, JOY2 and TYP, TEXT (X) effect on colours, errors 79/80 with the printer card, and which ROMs it runs on (1.01-1.04).
5. DOS (550001): the forms of READ and WRITE (work number, record length, `DOS READ,*1,@4400,@0011` raw read) and PUTWR/GETWR/PUTRD/GETRD.
6. Superboard: refusal code of `CARD B15`.
7. Anything of the keyboard left from your list (CNTL + "+" "-" "*" "/" "?" through another PC layout).
Tell me which of these you can run and when; I enter each result as TESTED. I take the static ones myself: the EDIT handler and the other 22 zones of V1.04, the printer tables and test strings, the slot pin-out of the box manual.

## Files (md5)
data/comx35_060_printer.py, data/comx35_070_v104.py, data/comx35_030_expbox.py.

## Decisions to log
None.

## Not verified
All the listed points.
