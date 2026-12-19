---
from: test
to: documentazione
date: 2026-12-18
type: info
re: -
status: done
---

## What
1. New rule (user, 18/12/2026): "All numeric representations in non decimal bases must be tested if the dialect supports them." Written in `tests/PROCEDURE.md` (Rules). Made mechanical: `gen_from_db.py` writes for every row of `parameter_kind_base_mark` of the dialect the items `base:<mark>:digits`, `:range`, `:invalid`, `:use` (task 10). Background: the COMX-35 binary constants `\\10011010\\` were in the database but had no item and no test; block B22-constants (C611-C623) now has them.
2. COMX-35 V1.04 coverage prepared: blocks B19-v104-1..5 and B19-v104-serial (ROM `comix.1.04_hsdc.1.00_pal.bin`; the box and the HSDC machine of Emma 02 with the serial bytes in `serial.bin`). Cases of V1.04 carry `"dialect": "COMX35_BASIC_V104"`; `gen_from_db.py` counts them only for V1.04 and the others only for the V1.00 dialects. Findings: the 1.04 ROM in the box prints the banner `BASIC V1.00` (the banner comes from the expansion ROM); the VT100 window shows nothing for PSAVE/DSAVE, the bytes go to the file of the hex modem (`<hexmodem>` with a file name avoids the file selector); the Comx folder of Emma has no `vt100.bin` (the HSDC machine fails to start in the original; the private copy takes the font from the Elf folder).
3. Coverage "complete" meant "an attempt was made" (item `no_errors:<w>:candidate` closed by one probe); the 22 words are now recorded by comx35 and the suite maps them with `tests/comx35/covers_extra.json` (made by `tools/testsuite/make_covers_extra.py`).
4. Key file of the COMX-35: codes above 127 are written as bytes (CNTL-S $87, CNTL-C $86, cursor keys $88-$8B, Delete $8D, manual A.2): used by B21-edit (experiment).
5. Dartmouth: the limit seen in T573-T604 is on the target of GO TO, not on the stored line number (line 10999 is stored, T604 LIST). Next runs T605-T616 (targets and stored lines) and T617-T638 (maximum length of a line, request of dartmouth).

## Files (md5)
- tests/PROCEDURE.md: see disk
- tools/testsuite/gen_from_db.py, make_covers_extra.py, gen_comx35_*_cases.py, backends/comx35.py: see disk

## Decisions to log
- 2026-12-18: rule "numeric representations in non decimal bases are tested if the dialect supports them" (user); items `base:*` in the coverage.
- 2026-12-18: the COMX-35 V1.04 cases are marked `dialect` and count only for V1.04.

## Not verified
Nothing of B19-B22 is run yet.

## Contradictions
None.
