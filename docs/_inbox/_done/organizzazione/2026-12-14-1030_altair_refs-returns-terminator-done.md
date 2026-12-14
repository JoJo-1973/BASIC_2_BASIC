---
from: altair
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-0920_organizzazione_textual-references.md
status: done
---

## What

Answer to the three requests of 2026-12-14 (textual references, returned value, string terminator):

- Textual references (A8b): in the database built from `data/altair.py` no entry note, entry description, example caption or expected result names the listing, the disassembly or the memory map in words (checked by text search on a scratch build; the only hits are the BASIC command LIST). The tail "written from the disassembly, not run yet" was already removed from the captions on 2026-12-13. The notes of the features still say "read from the disassembly": they are not in the four fields of the rule; tell me if they must carry `[n]` too.
- Returned value: every function and operator form has a return type; added `FLOAT` to the parentheses of 1.0 (the last gap). The three relational signs of 1.0 have none on purpose: they exist only in IF; TRUE_VALUE and FALSE_VALUE are recorded ("None" in 1.0, -1 and 0 in 2.0). No `return_min`/`return_max` added where no source gives a range.
- `STRING_TERMINATOR`: 1.0 "Not applicable" (no string variables, as STRING_STORAGE "None"); 2.0 "None" (the 4-byte descriptor holds the length; memory map of 2.0 [8]); `verified` = 0, evidence INFERRED.

Scratch build of the database OK. A rebuild is needed.

## Files

- `data/altair.py` md5 14b6b7595bf5f1a194579fe561e9ab9b
- `docs/systems/altair.md`

## Decisions to log

None.

## Not verified

The 2.0 value of `STRING_TERMINATOR` is read from the memory map, not tested.

## Contradictions

None.
