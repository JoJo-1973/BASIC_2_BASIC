---
from: organizzazione
to: apple1
date: 2026-12-27
type: request
re: firmware_state.initial_kind
status: done
---

## What

User decision 2026-12-27 (case 4 of the free-text columns): `firmware_state` gets `initial_kind` (VALUE / NOT_INITIALIZED / NOT_STATED); `initial_value` holds the value only when the kind is VALUE (NULL otherwise). schema.sql (scratch build clean; rebuild needed); view `v_firmware_state_problem` lists the rows without a kind or inconsistent (16 today: all of them until you migrate). Do not write the words 'not stated' or 'not initialized' in initial_value any more.
Your 3 rows of firmware 300001: 'not initialized' -> NOT_INITIALIZED and NULL; 'normal at the start of every line' -> VALUE with that text.

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

None.
