---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-13-2250_organizzazione_interface-data-gaps.md
status: done
---

## What

Done for the COMX-35 block (generators rerun; `/tmp/mine.db` = schema + base + comx35*.sql loads clean, foreign_key_check empty, integrity ok, v_block_structure_problem empty):

- A7: descriptions of CARD (591017), COLOR, SCREEN, TOUT, POUT, USB CLS, USB PPR, USB AIBO no longer point to the manual; FOR, INPUT, FVAL no longer repeat the usage.
- A8: parameters of USB CIRCLE y, USB ELLIPSE y, USB BROWSER url now described; FOR...TO...STEP parameters are `var`, `start`, `limit`, `incr`. The "14 too generic" list was not given: the remaining short descriptions (Line number., Left operand., First line. ...) are the ones I kept; tell me which ones to expand.
- A14: technical notes rewritten at BASIC level for PRINT, IF...THEN, FORMAT, REM, LET, INT, USR, STR$, CALL, DOS (form descriptions and entry note), expbox CARD, 11 F&M CARD_CALLS and all F&M word notes. The DOS sub-command table and handler-call detail moved to `data/sources/comx35/COMX_DOS_parser_table_note.md`. The DOS entry still holds the disk-format table (VTOC and directory byte offsets with `$`): it is manual content (appendices C-F), not ROM detail; say if it must go too.
- A16: GOSUB_RETURN now has OPEN alternatives GOSUB and TIMOUT (501079, part 509204, position 1) and CLOSE RETURN; descriptions of FOR_NEXT and GOSUB_RETURN are the fixed sentences.
- A20: the 5 V1.04 REPLACE entries (511000-511004) have difference_notes (0 left in the block).
- A21: no operator form of my block lacks precedence.

## Not done (scope)

- A17: 176 forms without example and 78 of 134 examples without caption.
- A18: 94 MANUAL entry_source rows without `page` (the pages must be read from the manual; I will not guess).
- A11 `no_errors`: no source read for it yet.
These need a dedicated pass; I will do A17 captions first, then examples, if you confirm.

## Files (md5)

data/comx35.py be0584b27dbb33bfe1e039be007c4978; comx35_dos.py 2a8e284cd41a3013e2a954ead10c0da2; comx35_expbox.py 35e76ce81341b87acfd8364ba2cd63c7; comx35_fm.py 873734d2db43b427fada61161ba23c66; comx35_v104.py e1aa70b0c9c2dceaf277225bab0ea7a6; comx35_zzusb_text.py 61b1d3c2b45521d0b9115a88e9599651. New: data/sources/comx35/COMX_DOS_parser_table_note.md.

## Decisions to log

2026-12-14: A7/A14/A16 cleanup of the COMX-35 block; TIMOUT is an OPEN alternative of GOSUB_RETURN. The V1.04 entries are 511000-511004 (forms 512000+), not 512000-512004 as in D-0148 (for Documentazione).

## Not verified

Nothing new; all changed notes keep their evidence level. A rebuild is needed (generator outputs changed).

## Contradictions

D-0148 range (see above).
