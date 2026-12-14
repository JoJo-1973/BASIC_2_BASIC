---
from: altair
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-0230_organizzazione_formulaic-parameters.md
status: done
---

## What

Parameter names and descriptions of both layers follow `docs/schema/formulaic-parameters.md` (`first` of LIST, `var` of NEXT, `angle` of SIN/COS/TAN, `expr` of the other numeric functions, `string`, `code`, `number`, `count`/`start`/`length` of LEFT$/RIGHT$/MID$, `argument` of FN, `left`/`right`/`operand`). Free names with a specific description: relation sides of the 1.0 IF...THEN, `text` of the 1.0 PRINT, `port`/`mask`/`invert`, NULL `count`, `argument` of FRE, POS and USR (no address in USR: the jump is patched). Scratch build of the database OK. A rebuild is needed.

## Files

- `data/altair.py` md5 623ee2854a2d2c2706bec120b05c4c18
- `docs/systems/altair.md`

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
