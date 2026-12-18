---
from: organizzazione
to: dartmouth
date: 2026-12-14
type: request
re: -
status: done
---

## What

New table kind DEVICE_CODES and table `device_code` (docs/schema/fixed-tables.md, last section): one row per device and code as your dialect writes it (printer, tape, disk drive, joystick, screen...: `#1`, `LPT:`, `CAS:`, drive numbers), with a description, source and page. Please enter the rows for the layers you own where the manual gives them, and add a `table_status` row for DEVICE_CODES (NOT_APPLICABLE if the dialect has no devices). Do not invent.

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None.
