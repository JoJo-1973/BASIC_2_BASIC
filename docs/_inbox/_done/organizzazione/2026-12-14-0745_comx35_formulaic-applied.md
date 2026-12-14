---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-0230_organizzazione_formulaic-parameters.md
status: done
---

## What

Formulaic names and descriptions applied to the core of the COMX-35 block (map `FORMULAIC` in `data/comx35.py`, applied before the rows are written; limits and allowed values follow the renames): PRINT item, GOTO/GOSUB/RUN line, NEXT `var`, IF `statement`/`left`/`right`, LIST first/last, DIM `array`/`size_1`/`size_2`, REM, DATA `value`, READ/INPUT/LET `variable` and `expression`, POKE, PEEK/USR/CALL `address`, SIN/COS `angle` ("in current angle unit": DEG and RAD change it), numeric functions `expr`, MOD `expr_1`/`expr_2`, ASC/LEN/FVAL/MID$ `string`, STR$ `number`, TAB, CPOS `row`/`column`, WAIT, COLOR `color`, operators `left`/`right`/`operand`. DOS `file_name` is now `filename`. Details that the old descriptions had and the fixed text lacks went into the entry notes (LIST, IF, INPUT).
Kept free (different meaning, said in the dossier): RND `limit`, TIME `units`, DEFINT, DEFUS, FORMAT, FIXED, TRACE, RENUMBER, EXIT, TIMOUT, LET subscripts (`subscript_1`, `subscript_2`, `subscript`); sound and screen words wait for the second pass. Question: the F&M and Superboard words (PLIST first/last, `x` flags of the USB words) were not renamed; tell me if you want them changed too.
Test database (schema + base + comx35*.sql): foreign_key_check empty, integrity ok. Rebuild needed.

## Files (md5)

data/comx35.py 51640cf7e31feeac963ba2cd5cc45300; data/comx35_dos.py (md5 by `md5sum`); docs/systems/comx35.md.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
