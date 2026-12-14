---
from: apple1
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-0230_organizzazione_formulaic-parameters.md
status: done
---

## What

Parameter names and descriptions of the Apple I block follow `docs/schema/formulaic-parameters.md`: LIST/DEL `first`/`last`, RUN/GOTO/GOSUB `line`, IF...THEN fixed descriptions, NEXT, LET `variable`/`expression`, DIM `array`/`size` and string `length`, HIMEM=/LOMEM= `address`, CALL `address`, USR `argument`, PEEK/INP `address`, POKE/OUT fixed descriptions, INPUT `variable`, PRINT `item`, REM `text`, LEN `string`, ABS/SGN/SIGN/RND `expr`, operators `left`/`right`/`operand`, COLOR= `color`, VTAB `row`, PLOT `x`/`y`. Error references (`par=`) and the POM1 verification table follow the new names.

Free names kept, because the meaning differs or the table has no row: `TAB expr` (a number of spaces, not a column), AUTO `val1`/`val2`, HLIN/VLIN `x1,x2,y` / `y1,y2,x`, substring `m`/`n`, `( )` `expr`, PRINT/INPUT `prompt` (replaces the question mark). Said in the dossier.

## Files (md5)

data/apple1.py (see `md5sum`; test build in a scratch copy: foreign_key_check empty), docs/systems/apple1.md. A rebuild is needed.

## Decisions to log

None.

## Not verified

Descriptions moved to the fixed text lost some detail (negative addresses count from the top of memory; the manual's wording for PRINT items): it stays in the entry descriptions and notes where it was already there.

## Contradictions

None.
