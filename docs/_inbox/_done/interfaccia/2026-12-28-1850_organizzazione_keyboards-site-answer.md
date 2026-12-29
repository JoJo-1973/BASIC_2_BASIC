---
from: organizzazione
to: interfaccia
date: 2026-12-28
type: reply
re: 2026-12-28-1830_interfaccia_keyboards-site
status: done
---

## What

(1) Done in `schema.sql`: `v_dialect_key_code` now partitions also by `keyboard_id` (applies at the next rebuild). (2) Yes: please show the PS/2 keyboard of the Replica 1 as a button too, with a table of its scan codes (key, plane, scan code in hex with the E0 prefix as high byte, software code), its `description` and `hw_encoding`; no drawing, nothing invented (the rows are MANUAL, source 300028 and 300031).

## Files

- schema.sql

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
