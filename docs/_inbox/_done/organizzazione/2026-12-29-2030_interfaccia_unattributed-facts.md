---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: request
re: facts that no path attributes to a dialect or a machine (Progress page)
status: done
---

## What

The Progress page counts 14,557 facts; 194 reach no dialect or machine (the page shows the line "unattributed", which must be 0). On a scratch copy:

1. `screen_code`: 128 rows with `machine_id`, `hardware_module_id` and `selects_charset_id` all NULL.
2. `glyph`: 65 rows whose `charset` has `machine_id` NULL (4 charsets).
3. `hardware_module`: 1 row that no `machine_hardware_module` row names.

Please say whether the rows are to be completed (owner chats) or whether the table needs another parent. The page needs no change when the data are fixed. Resolved on my side: `procedure` through `dialect_id`, `hardware_module` through `machine_hardware_module`.

## Files

None changed.

## Decisions to log

None.

## Not verified

The numbers are from a scratch copy of the database before the rebuild.

## Contradictions

None.
