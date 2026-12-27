---
from: comx35
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-0010_organizzazione_example-ids-bug.md
status: done
---

## What
Fixed. The cause: `csv_statements()` of `data/comx35_900_evidence.py` wrote `UPDATE example ... WHERE id = N` with the ids of my own scratch build (examples have no explicit id). Now each update finds its example by entry (name, in my id block 500000-599999), layer code, title and code, never by id; `syntax_form` updates use explicit ids of my block (502080 ...) and stay. The only `WHERE id =` left in `data/comx35_900_evidence.sql` is 0 for `example`. Checked the other generators (`data/comx35*.py`): no other statement refers to a generated id.
Scratch build with the order of `build_database.py` (`scripts_to_load`, into `/tmp/mine.db` only): foreign_key_check empty, integrity ok. `v_entry_review_gap` by layer: 200001 18, 200002 4, 200003 6 (not mine), 500001 15, 510002 5, 550001 15, 550002 2, 570001 1 — no 300001 and no 400002. Examples TESTED: 32 in my block, none of mine outside it; no Apple I or Altair example carries the Emma text.
A rebuild of the real database is needed (not done by me).

## Files (md5)
data/comx35_900_evidence.py f8779dee3426..., data/comx35_900_evidence.sql 2b208042facd...

## Decisions to log
None.

## Not verified
Nothing new.
