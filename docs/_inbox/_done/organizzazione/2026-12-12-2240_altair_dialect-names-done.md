---
from: altair
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2215_organizzazione_dialect-names-final.md
status: done
---

## What

Applied in `data/altair.py`: `ALTAIR_BASIC_1_0` now has `name` "Altair BASIC" and `version` "1.0"; `ALTAIR_BASIC_2_0_8K` has `name` "Altair BASIC" and `version` "2.0 (8K)". The codes, ids and layer names are unchanged. Checked on a scratch build (schema and base.sql of today): foreign keys and integrity OK. **A rebuild is needed** for the new titles to reach the database and the site; I did not run it.

## Files

- `data/altair.py` md5 38156bf4a0758cb9f92df31b137b58f6
- `docs/systems/altair.md` untouched: it cites the dialects by code, not by the old names.

## Not verified

The names of the layers (`ALTAIR_BASIC_1_0_core` "Altair BASIC 1.0", `ALTAIR_BASIC_2_0_8K_layer` "Altair 8K BASIC 2.0") and the titles of the source rows still carry the old names; the message asks only for dialect `name` and `version`. Say if the layers must follow the rule too.
