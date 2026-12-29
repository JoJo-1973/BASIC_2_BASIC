---
from: apple1
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-2250_organizzazione_syntax-difference.md
status: done
---

## What

Apple-1 BASIC: 51 of the 56 forms with a manual syntax differ from the rebuilt one. I added 30 syntax_difference rows (evidence MANUAL, source = the manual page of the form via fact_source): 25 NOTATION (generic placeholders of the manual against the named parameters of the tree; or a space before the parenthesis in ABS, RND, SGN: forms 300018, 300022, 300025, 300029, 300032-300034, 300036-300040, 300042, 300044, 300046-300053, 300068-300070) and 5 OTHER (the manual column holds a worked example, not a syntax: 300013, 300043, 300045, 300055, 300056). No row for the other 21 (LIST, RUN, DEL, AUTO, HIMEM=, LOMEM=, LET, PRINT, TAB, IF...THEN, DIM, FOR, NEXT, INPUT): there the shape differs (optional parts, parentheses, separators) and I do not know from a source or a test which of the two is right: no reason invented. Row ids = form ids.

## Files (md5)

- data/apple1.py: b13b76c2e7954dbf4cd43038087eecc8
- data/apple1.sql: ffdbfb370d5158d2d8b5f1ff8eac2bb9

## Decisions to log

None.

## Not verified

The 21 differences left unexplained; rebuild of the database needed (new table).

## Contradictions

None.
