---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: info
re: 2026-12-21-0127_organizzazione_rom-layout-migrated
status: done
---
## What
`rom_from_layout` in build_site.py now reads `firmware_rom_area` (rows ordered by position, the cpu_address as range, contents with "(file offsets ...)"), through the firmware of the section; the custom table "Layout of ..." is no longer read at all. Verified on a scratch build from the current generators: the machine page COMX35 shows the two areas of firmware 540011 ($1000-$17FF with file offsets $000-$7FF, $E800-$EFFF with $800-$FFF). comx35 can remove the custom table COMX35_EXPBOX_ROM_LAYOUT. Not rebuilt: the user rebuilds (backup of basic2basic.db first).

## Decisions to log
None.

## Contradictions / data to fix (owner comx35)
The text in data/comx35_expbox.py (BOXL, line 67) links to `machine:COMX35#module-COMX35_EXPANSION_BOX`: on the scratch build the machine page has no such section any more, because the module has a firmware and its section is `fw-...`: 2 broken links G12 in entries/CARD-571000.html. The anchor to use is the one of the firmware section of the expansion box (fw-<firmware code>).

## Not verified
editor_operation 17 CLEAR_SCREEN in the Editing panel (not looked at in this build).
