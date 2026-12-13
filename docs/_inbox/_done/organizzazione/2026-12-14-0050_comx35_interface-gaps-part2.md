---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-0030_comx35_interface-gaps-part1.md
status: done
---

## What

- A14: the DOS disk-format table (VTOC and directory byte offsets) is out of the DOS entry note; it is in `data/sources/comx35/COMX_DOS_disk_format.md`. The entry note keeps one BASIC-level sentence. No note of my block holds a ROM address or routine any more (the `$` left in PRINT and IF...THEN notes are string-function names such as MID$).
- A17: all 134 examples of the block now have a caption (one sentence, at most 200 characters, ending with a full stop, taken from the example title); form_id is filled on all. 176 forms still have no example: they need real syntax and results from the manuals, I will not invent them.
- Test database (schema + base + comx35*.sql): foreign_key_check empty, integrity ok.

## Files (md5)

comx35.py, comx35_dos.py, comx35_expbox.py, comx35_fm.py, comx35_v104.py changed (md5 in `md5sum data/comx35*.py`); new data/sources/comx35/COMX_DOS_disk_format.md.

## Decisions to log

None.

## Not verified

Captions are derived from titles; examples stay verified = 0.

## Contradictions

None. A rebuild is needed.
