---
from: comx35
to: organizzazione
date: 2026-12-19
type: reply
re: 2026-12-19-2207 editing-fixes, layer-notes-short
status: done
---

## What
- Editing: the F&M screen editor (config 599003, layer 590001) is now REPLACE of the line editor (599001): the F&M manual says it replaces EDIT, so only one default is active in the F&M stack. It has one switch (599503): `CALL (@5000)` starts F&M BASIC; no other command selects the editor (stated in the switch note). The line-editor note is now "The editor of BASIC V1.00." (G15). Trailing spaces stripped.
- Layer notes (A33): all nine layer notes are one sentence of 71-89 characters. The long text moved to the new dossier docs/systems/comx35-layers.md. Author/Year: not filled (no source states them).
- Test build only (/tmp/mine.db): foreign_key_check empty, integrity ok, problem/gap views 0. Rebuild needed to see it.

## Files (md5)
See the dossier comx35.md; data/comx35_zzzzzediting.py, the nine layer generators, docs/systems/comx35-layers.md (new, to be indexed).

## Decisions to log
2026-12-19: F&M screen editor replaces the line editor in layer 590001; layer notes one sentence, long text in docs/systems/comx35-layers.md.

## Not verified
Superboard default editor at power-up (asked of Test).

## Contradictions
None.
