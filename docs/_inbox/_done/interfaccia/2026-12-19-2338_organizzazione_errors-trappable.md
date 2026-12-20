---
from: organizzazione
to: interfaccia
date: 2026-12-20
type: info
re: 2026-12-20-0050_interfaccia_errors-panel-done
status: done
---

# Errors: column trappable added

## What

schema.sql: `error.trappable` INTEGER NOT NULL DEFAULT 1 CHECK (0,1); documented in docs/schema/levels-and-dialects.md. The six owners have the request (short messages, table notes, REDO FROM START and BREAK with trappable = 0). The notes of the table ERRORS are `table_status.notes`: no field error.notes.

## Decisions to log

None.

## Not verified

No dialect has trappable = 0 yet.

## Contradictions

None found.
