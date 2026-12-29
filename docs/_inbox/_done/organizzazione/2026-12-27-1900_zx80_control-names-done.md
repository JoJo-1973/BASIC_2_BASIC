---
from: zx80
to: organizzazione
date: 2026-12-27
type: report
re: 2026-12-27-1830_organizzazione_control-names
status: done
---

## What
ZX80 control codes now in one spelling, upper case like the legends the manual writes for HOME, RUBOUT, EDIT and NEWLINE: QUOTE ($01), CURSOR UP/DOWN/LEFT/RIGHT ($70-$73), HOME, EDIT, NEWLINE, RUBOUT. The cursor keys have only arrows on the keycap and the manual says "cursor left" in running text: the name is therefore a choice, said here (alternative: the arrows). `full_name` left NULL: the source gives no second long name per code. `layer.control_name_fallback` = NONE (every control code has a name). `data/zx80.sql` regenerated, not rebuilt; scratch build ok, foreign keys ok.

## Decisions to log
None.

## Not verified
The spelling of the cursor names (no source writes them in capitals); "QUOTE" is the user's choice of 2026-12-24 (no keycap, no name in the source).

## Contradictions
None.
