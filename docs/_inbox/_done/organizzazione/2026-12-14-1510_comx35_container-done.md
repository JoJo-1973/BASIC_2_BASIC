---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1500_organizzazione_container-entries.md
status: done
---

## What

`container = 1` is set on the entry DOS (551000) and `parent_id` = 551000 on the 20 entries of the DOS commands (551001-551020). No other word of the COMX-35 block is in the same case: DOS is the only entry without a form (checked in a scratch rebuild: foreign keys ok, integrity ok, `v_container_problem` empty). A rebuild is needed.

## Files (md5)

- data/comx35_dos.py: c39284780e1f489ea716e57b3b9558bb

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
