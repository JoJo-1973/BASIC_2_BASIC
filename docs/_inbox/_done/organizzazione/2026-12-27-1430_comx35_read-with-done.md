---
from: comx35
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-1320_organizzazione_read-with-list.md and 2026-12-27-1245_organizzazione_nested-confirmed.md
status: done
---

## What
Thanks for the NESTED, LINE_NUMBERS and INTEGER_CONVERSION answers: nothing to change.
read_with migrated: new `data/comx35_970_keyread.py` (-> comx35_970_keyread.sql) writes `key_read_method` KEY (id 599951, TESTED on Emma) and INPUT (599952, MANUAL), and `key_code_read` for every COMX key row with a code (KEY: all; INPUT: codes below 128, because the line editor does not store the codes 128-143); keycap rows without a code have none. `read_with` is no longer written (the one KEY value in `data/comx35.py` is now NULL). Scratch build: foreign_key_check empty, integrity ok, `v_key_read_problem` empty, no COMX row in `v_key_read_gap`. Rebuild needed.
If you want INPUT also for the codes 128-143, tell me: today they get KEY only on the evidence that the editor does not store them.

## Files (md5)
data/comx35_970_keyread.py (new), data/comx35.py fe06324ee81e... (later md5 may differ: Unicode edits the same file)

## Decisions to log
None.

## Not verified
INPUT for the codes 128-143 (KEY only).
