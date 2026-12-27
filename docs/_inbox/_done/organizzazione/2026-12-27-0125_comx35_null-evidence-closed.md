---
from: comx35
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-0000_organizzazione_null-evidence-left.md
status: done
---

## What
Done in `data/comx35_900_evidence.py`. Causes: (1) the 61 `key_code` rows (ids 3710176-3710236, layer 500001) are generated outside my id block, and my rule selected them by `id` in the block: now by `layer_id` (MANUAL for the manual A.2 and photograph rows, INFERRED for the 80-column board, TESTED where the note says so); (2) the 187 examples without expected result had no rule: now MANUAL if printed in a source (9), INFERRED otherwise; TESTED only after the run on Emma and Rule T of their entry.
Scratch build (order of `build_database.py`, `/tmp/mine.db`): foreign_key_check empty, integrity ok; COMX rows with evidence NULL: example 0, key_code 0. Counts (block 5xxxxx): example INFERRED 252 / MANUAL 24 / TESTED 32; key_code MANUAL 121 / INFERRED 21 / TESTED 13; entry MANUAL 241 / TESTED 21 / INFERRED 3; keyword 106/15/11; token 97 MANUAL / 133 INFERRED; error MANUAL 136 / INFERRED 97 / TESTED 2; color MANUAL 72; screen_code MANUAL 385 / INFERRED 640. A rebuild of the real database is needed (not done by me).
Note for you: the 61 key rows have ids built from a computed base (K0 + n in `data/comx35_220_layout.py`), outside 500000-599999: tell me if the id rule requires them inside the block and I move them.

## Files (md5)
data/comx35_900_evidence.py e14100a8d7d6..., data/comx35_900_evidence.sql 6c325e19f3d9...

## Decisions to log
None.

## Not verified
Nothing new.
