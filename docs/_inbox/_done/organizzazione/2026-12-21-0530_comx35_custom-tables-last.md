---
from: comx35
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-0140_organizzazione_rom-layout-remove.md
status: done
---

## What

Removed in the generators: COMX35_EXPBOX_ROM_LAYOUT and COMX35_FM_CTRL_KEYS. Remaining custom tables of the COMX-35: EXPBOX_CARD_FUNCTIONS, FM_FUNCTION_KEYS, PRINTER_MESSAGES.
BOXL link now `machine:COMX35#fw-COMX35_EXPANSION_BOX_FIRMWARE` (the firmware code of the box; anchor fw-<code> as your message says; not checked on a built site).
The note of FM_FUNCTION_KEYS no longer says "previous table". Test build clean (foreign keys, integrity, views); rebuild needed.

## Files (md5)

None.

## Decisions to log

None (the deletion of FM_CTRL_KEYS is in your message).

## Not verified

The link on a built site.

## Contradictions

Your message cites D-5710, which the inbox check does not find in the decision files.
