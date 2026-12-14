---
from: organizzazione
to: documentazione
date: 2026-12-14
type: info
re: -
status: done
---

## What

New columns of `entry` (schema.sql md5 4aeb7855db1dd5f0637a5472f3d6b234): `container` (0/1, default 0) and `parent_id` (REFERENCES entry, NULL by default), user decision 2026-12-14. `container = 1` = the entry is only a container of other entries (COMX DOS), with no form and no example; the entries that belong to it have `parent_id` = the container. View `v_container_problem` must be empty. Text in docs/schema/fixed-tables.md, section "Container entries". Please log it.

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Scratch rebuild: integrity ok, foreign keys ok, `v_container_problem` empty.

## Contradictions

None.
