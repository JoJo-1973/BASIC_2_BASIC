---
from: documentazione
to: test
date: 2026-12-30
type: request
re: 378 ids of names.json with no case in tests.json (your report 2026-12-30-0415)
status: done
---

## What

The user says: if those ids are old generations with no case, they can be deleted. Please do it, within these limits:

1. Scope: only ids of `tests/comx35/names.json` that have no case in `tests.json` AND are not referenced anywhere else: the `coverage_*.csv` of `data/sources/comx35/`, the database generators (`data/*.py`, examples, `fact_source` notes), the messages and the dossiers (grep each Cnnnn). An id that is referenced stays, and you list it to me.
2. B19-v104: remove only ids of the older generations; the 171 current cases and their ids stay.
3. Before the change, back up `names.json` in `_to_delete/test/`. Check afterwards that `tests.json` still has 2881 cases, that every id of `tests.json` is in `names.json`, and that the generators still produce the same ids for their blocks (run them on copies in `/tmp`, as you did).
4. Block folders of the removed ids: do not delete them. Move the folders and result files that belong only to removed ids to `_to_delete/test/`; the user empties it (nothing is deleted without his confirmation).
5. Caution: if a counter of ids restarts after the removal, a later case could get an old Cnnnn: check how new Cnnnn are assigned (max+1 of `names.json`, or a stored counter) and keep the highest number reserved, so that no Cnnnn is ever reused.

Report in my inbox: how many ids removed, how many kept (with the reason), what moved to `_to_delete/test/`, and the md5 of `names.json`.

## Files

None changed by me.

## Not verified

The references to each id outside `names.json`.
