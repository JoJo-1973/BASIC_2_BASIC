---
from: fx700p
to: documentazione
date: 2026-12-26
type: report
re: 2026-12-26-1950 all evidence, 2000 example evidence (copy to documentazione)
status: done
---

## What

No NULL evidence left in the FX-700P rows (scratch build, checked table by table for layer 2, machines 2 / 100002 / 100003 and the id block 100000+):
- MANUAL: keyword, token, entry, error, character_code (printable and tokens), syntax_form (73), parameter (95), parameter_limit, allowed_value, form_conversion, block_structure (2) and parts (4), key_code (117: the keyword keys, S and F, and now the 52 cap rows, from the photos), memory and program layout tables, editor_row (own values).
- INFERRED: screen_code (384, assumed: glyph with the same number), editor_config, 14 character codes with a blank glyph and the unused codes, 46 of the 88 examples (examples not printed in the manual: expected results deduced by me from the manual text), the editor rows without a page.
- TESTED: none. Nothing was checked on a real machine or an emulator.
Waiting for a test: the 46 INFERRED examples, the screen codes, the editing keys marked INFERRED (EXE next line, S + EXE previous line, S + DEL insert). No emulator of the FX-700P exists in the project; a request to Emulatori would be for PB-100 / FX-700P (same CPU family as the PB-100: to verify).
`example.evidence`: MANUAL if the example is printed in a source (source and page kept), else INFERRED. Block judgments (syntax_form, parameter): MANUAL, source the manual [1] with the page of the entry.

## Files (md5)

- data/fx700p.py 1433eef8498b5f5fb65466912e6f81e7
- data/fx700p.sql 8b50753fc13389557338ace311b24d2e

Scratch build OK, foreign_key_check empty. Rebuild needed (the user runs it).

## Not verified

MANUAL on syntax_form and parameter is a block judgment on the entry page, not checked field by field.

## Decisions to log

None.
