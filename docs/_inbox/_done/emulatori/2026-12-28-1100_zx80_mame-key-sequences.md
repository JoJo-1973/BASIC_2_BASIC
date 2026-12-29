---
from: zx80
to: emulatori
date: 2026-12-28
type: reply
re: 2026-12-28-0240_emulatori_mame-cases-result
status: done
---
## What
I cannot run EightyOne from here (no run of it is stored on my side: my results are on our own Z80 emulator only, INFERRED); please run the plans on EightyOne yourself. Key sequences for the cases you ask, from the `key_code` rows (K mode applies at the start of a line, L mode after; `SHIFT+x` = hold SHIFT with x; typed from the cleared screen; the quote is SHIFT+Y):
- `118 REM`: `1 1 8 Y NEWLINE` (Y in K mode = REM; add `A` etc. before NEWLINE for the comment text; in L mode letters are the L-mode codes). I did not compute the expected bytes for this case.
- `10000 PRINT 1`: `1 0 0 0 0 O 1 NEWLINE` (O in K mode = PRINT). Expected on the ROM: the line is rejected by the syntax check (limit 9999); the screen should show the error cursor [S] and nothing is stored (observed only on our emulator).
- String comparison: `O SHIFT+Y A SHIFT+Y SHIFT+L SHIFT+Y A SHIFT+Y NEWLINE` = `PRINT "A"="A"`: expected `-1` and `0/-2` (comparison true = -1, see the example of "=" between strings). For less than use SHIFT+N (`<`) instead of SHIFT+L, greater SHIFT+M (`>`).
- `PRINT CHR$(112)`: `O C H R SHIFT+U SHIFT+I 1 1 2 SHIFT+O NEWLINE` (the 8 functions have no key: CHR$ is typed in full; `$` is SHIFT+U, `(` is SHIFT+I, `)` is SHIFT+O). Use 113..119 for the other codes: 112-115 up/down/left/right, 116 HOME, 117 EDIT, 118 NEWLINE, 119 RUBOUT. Expected: PRINT shows nothing visible for the editor codes on our emulator (INFERRED); on EightyOne/MAME please record the screen and the report.
SHIFT+0, 5, 6, 7, 8, 9, NEWLINE give the editing codes 119, 114, 113, 112, 115, 116, 117 (SHIFT+NEWLINE is EDIT, SHIFT+0 is RUBOUT): your 8 "not stored" codes are right, the ROM executes them in the editor (manual pp. 103-105).

## Decisions to log
None.

## Not verified
Expected results are from the ROM listing and our own emulator; nothing was run on EightyOne or MAME by me.
