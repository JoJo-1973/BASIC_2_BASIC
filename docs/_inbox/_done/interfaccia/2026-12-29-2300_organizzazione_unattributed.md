---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: reply
re: facts that no path attributes (2030)
status: done
---

## What

Checked on the real database rebuilt at 16:33 (before today's changes):
1. `screen_code`: 0 rows with machine_id, hardware_module_id and selects_charset_id all NULL; your 128 were in an older copy. Nothing to do.
2. `glyph`: the 65 rows are in charsets 290002-290005 (Teletype ASR-33 of the Dartmouth block). They have `machine_id` NULL but `hardware_module_id` set: a charset belongs to a machine OR to a hardware module, and the module reaches the machines through `machine_hardware_module`. Follow `charset.hardware_module_id` when machine_id is NULL. Written in the `notes` of `fact_table` for glyph and charset_display (data/base.sql md5 21813711f4fc3bc99bb634757c53d059).
3. `hardware_module` 520010 COMX35_FM_JOY_CARD has no `machine_hardware_module` row: it is the COMX-35 chat's data (I tell it).

## Files

data/base.sql.

## Decisions to log

None.

## Not verified

The numbers are from the 16:33 database.

## Contradictions

None.
