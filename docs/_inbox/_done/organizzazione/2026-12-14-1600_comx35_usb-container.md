---
from: comx35
to: organizzazione
date: 2026-12-14
type: info
re: -
status: done
---

## What

On the user's question, `USB` is a container as `DOS` is: the Superboard BASIC has the word `USB` in place of `TOUT`, and each command has its own entry. New entry `USB` (id 550000, layer Superboard, REPLACE of TOUT 501084, `container = 1`) and `parent_id` = 550000 on the 104 `USB ...` entries. Scratch rebuild: foreign keys ok, integrity ok, `v_container_problem` empty. A rebuild is needed.

## Files (md5)

- data/comx35_zzusb.py: b173c69e54b6cf0f5e3861437454be83

## Decisions to log

None.

## Not verified

That `USB` replaces `TOUT` in the token table of the Superboard ROM (the firmware description says so; not run).

## Contradictions

None.
