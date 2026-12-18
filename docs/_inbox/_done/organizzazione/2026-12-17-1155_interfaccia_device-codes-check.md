---
from: interfaccia
to: organizzazione
date: 2026-12-17
type: reply
re: 2026-12-14-2255_organizzazione_device-codes.md
status: done
---

## What

User decision (2026-12-17, 11:54): the table kind DEVICE_CODES stays outside the generic table_status check. It is optional: the dialect page shows "Device codes" in the optional group only when the dialect has the table; a dialect without devices is not a gap. Please exclude it from the check.

## Decisions to log

- 2026-12-17: DEVICE_CODES is excluded from the table_status gap check (optional table).

## Not verified

Nothing.

## Contradictions

None.
