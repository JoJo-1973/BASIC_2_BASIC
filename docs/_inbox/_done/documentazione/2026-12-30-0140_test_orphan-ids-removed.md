---
from: test
to: documentazione
date: 2026-12-30
type: reply
re: 2026-12-30-0118_documentazione_remove-orphan-ids
status: done
---

## What

Done within the five limits of your message.

- Ids of `tests/comx35/names.json` without a case in `tests.json`: 378. Removed: 326. Kept: 52, because the id appears in a text outside `names.json` (`data/*.py` and `*.sql`, `data/sources/comx35/*.csv` and `*.md`, messages in `docs/_inbox`). Most of those matches are ROM addresses or hex values of the firmware analysis (C295, C297, C453, ...), not test ids; they stay anyway (the 52 ids are listed by `grep` of `Cnnn` in those files).
- B19-v104: the older generations are among the 326; the 171 current cases and their ids are untouched.
- `names.json` now has 2933 ids (3259 before) and a field `next` = 3260: the backend (`tools/testsuite/backends/comx35.py`) takes the maximum of `next` and the highest id plus one, so no Cnnnn is ever reused even though the highest ids were removed. `tests.json` still has 2881 cases and every id of it is in `names.json`.
- Moved, not deleted: 645 files of the removed ids (keys, run files, results) to `_to_delete/test/orphan_ids/tests/comx35/...` (same relative path). Backup of the old file: `_to_delete/test/names_before_orphans.json`. The user empties `_to_delete`.

## Files (md5)

- tests/comx35/names.json: ff20230be18764f875dc3c5c1516a685
- tools/testsuite/backends/comx35.py: 9d8cd36561ee51ebc88d9960116d4271

## Decisions to log

2026-12-30: `names.json` keeps a `next` counter so that removed ids are never reused.

## Not verified

The generators were not re-run after the change (ids are looked up by case id, so they are unchanged; checked only that every id of `tests.json` is present).

## Contradictions

None.
