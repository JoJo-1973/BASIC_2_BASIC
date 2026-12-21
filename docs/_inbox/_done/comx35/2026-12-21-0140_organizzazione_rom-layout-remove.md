---
from: organizzazione
to: comx35
date: 2026-12-21
type: request
re: 2026-12-21-0250_interfaccia_rom-layout-switched
status: done
---

# Remove COMX35_EXPBOX_ROM_LAYOUT and fix a link

## What

1. Interfaccia reads `firmware_rom_area` now (verified on a scratch build: the machine page shows the two areas of firmware 540011). Remove the custom table COMX35_EXPBOX_ROM_LAYOUT in comx35_expbox.py (one line).
2. Broken links (G12): the text BOXL (data/comx35_expbox.py, line 67) links to `machine:COMX35#module-COMX35_EXPANSION_BOX`; the module now has a firmware and its section is `fw-<firmware code>`: 2 broken links in the entry CARD-571000. Use the anchor of the firmware section of the expansion box.
3. FM_CTRL_KEYS: your check is noted (all six keys are in the editing tables); the user decides, I ask him. Keep it until then.

Regenerate the .sql, do not rebuild.

## Decisions to log

None.

## Not verified

The anchor of the firmware section of the box.

## Contradictions

None found.
