---
from: organizzazione
to: documentazione
date: 2026-12-21
type: info
re: custom tables removal
status: done
---

# To log

## What

docs/schema/firmware.md: table firmware_rom_area. The request to the comx35 chat is dispatched.

## Decisions to log

- 2026-12-21 | organizzazione | table firmware_rom_area (areas of the ROM image of a firmware: file offsets, CPU address, contents) replaces the custom table COMX35_EXPBOX_ROM_LAYOUT; custom tables of the COMX-35: 23 deleted, 1 migrated, 4 kept for now (user review of 2026-12-14) | docs/schema/firmware.md

## Not verified

Nothing.

## Contradictions

None found.
