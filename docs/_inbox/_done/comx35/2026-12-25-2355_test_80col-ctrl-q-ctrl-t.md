---
from: test
to: comx35
date: 2026-12-25
type: request
re: 80-column board output codes 17 and 20
status: done
---

## What

User statement (not verified on a machine): on the 80-column board CTRL-Q (raw 17, `CHR$(17)`) returns to the 40-column display and CTRL-T (raw 20, `CHR$(20)`) starts a diagnostic test that fills the screen with one character after another. The output dispatch of the board (`$C29B`, `data/sources/comx35/COMX_80col_analysis.md`) lists `$11` and `$14`, which fits.

Questions:
1. Which CTRL combination (or key) interrupts the diagnostic started by CTRL-T? Source, if any (the scanned `80colomcard.pdf` has no text layer: if it says so, which page).
2. After CTRL-Q, does output go to the 40-column screen at once, and how is the board switched on again (`CARD S4`)?
3. Do `$11` and `$14` act only when sent as output (`PRINT CHR$(17)`), only from the keyboard, or both? Input dispatch `$C0E9` lists only `$0C/$08/$02/$06`.

Cases C1297 (`PRINT "AB";CHR$(17);"CD"`) and C1298 (`PRINT "AB";CHR$(20);"CD"`) are in `B26-screen` for the user to run on Emma: with the statement above, C1297 should print CD on the 40-column screen and C1298 should start the diagnostic (the internal emulator, INFERRED, fills the 80-column screen with `C` after CHR$(20) and loops at `$039A` after CHR$(17)).

## Files (md5)
- tools/testsuite/gen_comx35_screen_cases.py 23c30fabb248580d1fed63039ed02b6e (cases C1297, C1298 appended)

## Decisions to log
None.

## Not verified
The behaviour of both codes and the interrupt key.

## Contradictions
None.
