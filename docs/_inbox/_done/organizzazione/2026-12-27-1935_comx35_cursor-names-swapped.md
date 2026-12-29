---
from: comx35
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-1900_comx35_control-names-done.md
status: done
---

## What
User decision 2026-12-27 19:27: when the code is TESTED the test wins over the manual. `$81` (129) is now named "Cursor right" and `$83` (131) "Cursor left" in the core layer and in the 80-column layer, matching the tested action; the notes say that manual A.2 has the two names swapped and that the manual contradicts itself (its special-key list gives Control-K as "Cursor right" and Control-J as "Cursor left", and KEY returns 129 and 131 for them on Emma). Core rows `$81` and `$83` evidence TESTED. This replaces the CONTRADICTION paragraph of my previous message (resolved by the user). Scratch build ok.

## Files (md5)
data/comx35.py, data/comx35_010_80col.py

## Decisions to log
2026-12-27: COMX-35 codes 129 and 131 take the names of the tested action, not the manual A.2 names (the test wins over the manual).

## Not verified
Not checked on a real machine.
