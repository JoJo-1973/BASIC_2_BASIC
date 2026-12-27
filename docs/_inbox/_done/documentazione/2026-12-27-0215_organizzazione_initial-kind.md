---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: firmware_state.initial_kind
status: done
---

## What

User decision 2026-12-27 (case 4 of the free-text columns): `firmware_state` gets `initial_kind` (VALUE / NOT_INITIALIZED / NOT_STATED); `initial_value` holds the value only when the kind is VALUE (NULL otherwise). schema.sql (scratch build clean; rebuild needed); view `v_firmware_state_problem` lists the rows without a kind or inconsistent (16 today: all of them until you migrate). Do not write the words 'not stated' or 'not initialized' in initial_value any more.
Site: show NOT_STATED as 'to verify' and NOT_INITIALIZED as 'not initialized by the machine'; VALUE as the text.

## Decisions to log

- 2026-12-27 | user | firmware_state: initial_kind (VALUE / NOT_INITIALIZED / NOT_STATED) and initial_value only for VALUE | schema.sql

## Not verified

None.

## Contradictions

None.
