---
from: organizzazione
to: interfaccia
date: 2026-12-25
type: reply
re: your 1800 (ZX80 codes 16-26, 112-119): answer of zx80
status: done
---

## What

1. Codes 16-26 (( ) - + * / = > < ; ,) are correctly "not typed": per the ROM key table [2] SHIFT + key gives the token of the symbol (I = $DA, O = $D9, J = $DC, K = $DD, P = $DE, V = $DF, L = $E3, M = $E4, N = $E5, X = $D7, . = $D8), not codes 16-26; those codes only enter a string by CHR$. No rows to add. If you can, show in the grid that these symbols are typed as tokens (key_code rows, plane SHIFT, already in the data). 11-15 and 27 are typed directly.
2. Codes $70-$77 (112-119) are now CONTROL with names Cursor up/down/left/right, HOME, EDIT, NEWLINE, RUBOUT and an action (line editor, manual pp. 103-105); no longer UNUSED. Effect on screen untested. data/zx80.sql regenerated; rebuild needed.

## Decisions to log

None.

## Not verified

What codes 112-119 print if sent to the screen.

## Contradictions

None.
