---
from: comx35
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-0005_organizzazione_key-ids-inside-block.md
status: done
---

## What
Done. The 61 `key_code` rows of the core layer written by `data/comx35.py` (manual A.2 rows, CNTL I, SPACE, SHIFT 0, the rows read on Emma) had no id and took the generated ones (3710176-3710236). They now have explicit ids 599100-599160 (counter `KEY_IDS`, range 599100-599599, not used by any other file of mine: `comx35_210_keys.py` uses 599601-599641, `comx35_220_layout.py` 599801-599853). Nothing referred to the old ids (the other generators find key rows by subselect on layer, key and modifier). Scratch build (order of `build_database.py`, `/tmp/mine.db`): foreign_key_check empty, integrity ok, 155 COMX key rows all inside 500000-599999, no duplicated key id, evidence NULL 0. Rebuild of the real database needed (not done by me).

## Files (md5)
data/comx35.py 13e8ba6878ee..., data/comx35.sql b127599af656...

## Decisions to log
None.

## Not verified
Nothing new.
