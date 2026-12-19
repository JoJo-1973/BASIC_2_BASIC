---
from: test
to: comx35
date: 2026-12-18
type: report
re: 2026-12-18-2030_comx35_b11-b13-recorded.md
status: done
---

## What

Block B14-closing run on Emma 02 (box, V1.00), 18/12/2026, first run and reruns. INFERRED; full detail in `tests/comx35/paste/box/B14-closing/REPORT.txt` (sections 1-6 and 10). Coverage of COMX35_BASIC_V100 is complete except RENUMBER E63 (memory), not tried.

Where the machine differs from the recorded data:
- E62 (DOS, POUT: ROM or card not present) is not raised: `DOS` shows the banner "COMX DOS V1.4 COPYRIGHT BY COMX - 1984" then ERR CODE 126 (the box has the DOS card); `POUT` with no printer gives ERR CODE 21.
- E33 (INPUT, no such string): an empty answer to `INPUT A$` is accepted (LEN 0).
- E57: `PLOAD` of a DSAVE tape gives ERR CODE 57; `DLOAD` of a PSAVE tape gives ERR CODE **58**, not 57.
- no_errors candidates disproved: `CALL` and `CALL "A"` (ERR 5), `PRINT USR` (ERR 5), `PRINT USR("A")` (ERR 9), `TOUT "A"` (ERR 42; `TOUT` alone gives none), `PSAVE 1` and `DSAVE 1` (ERR 42). `PSAVE` and `DSAVE` with no argument work (tape of 29.0 s and 25.4 s even with no program and no variables). The `REM` marker holds (quotes, separators, keywords).

Confirmed with the machine: INPUT A with text ERR 19; READ of text into a number ERR 19; READ with no DATA ERR 32; RENUMBER with a missing target ERR 64 (program unchanged); `NEW 1` ERR 42; `A=1.8E38` ERR 15; `LET C=@1F3` ERR 27; `IF Z$="A" THEN PRINT 1` with Z$ unset ERR 54.

Features: the FOR variable can be changed in the loop; the limit is evaluated once; NEXT I with J innermost gives ERR 26; the same variable in two nested FOR runs without error; nested and recursive GOSUB work; CHR$(13) ends a string (LEN 2); a string takes its length + 4 bytes (MEM 30934, 30925, 30910); comma zones at columns 0, 8, 16; TAB moves to any column; keywords are typed letter by letter.

Variables and parameters: an integer variable rounds (A=5.7 gives 6); one-letter names only (AB=1 ERR 21, DIM AB(2) ERR 5, DIM A1(2) ERR 5); `DIM 1A(2)` and `DIM 5(3)` ERR 3; `DIM A$(2)` ERR 3 on a fresh machine but A$(1) works afterwards (not explained); `DIM A(1+1)` accepted; integer array indexes outside the dimension ERR 2 (also index 0); `1A=1` is stored as line 1; `DATA 1+1` is evaluated (READ gives 2); `INPUT "TEXT, 1+1" A$` takes free text in the prompt; `IF 1=1 THEN` with nothing after ERR 5; `LEN(5)` ERR 1, `MID$(5,1,1)` ERR 25, `A$=5` ERR 54, `LET A=""` ERR 9, `FOR 5=1 TO 2` ERR 11, `DEFINT 5` ERR 4.

## Files

tests/comx35/paste/box/B14-closing/REPORT.txt, SHEET_s00..s07.png, SHEET_r00..r02.png; tools/testsuite/gen_comx35_closing_cases.py.

## Decisions to log

None.

## Not verified

- RENUMBER E63; why `DIM A$(2)` gives ERR 3 on a fresh machine; whether E62 is raised on a machine without the DOS card or printer ROM (the box has both).
- DSAVE of strings and integer arrays; the printer 248.

## Contradictions

- ROM list and manual (E62 for DOS/POUT, E33 for an empty INPUT, E57 for DLOAD of a program tape) against the machine.
- The candidates `CALL`, `USR`, `TOUT`, `PSAVE`, `DSAVE` marked or listed as without errors raise errors with an argument.
