---
from: organizzazione
to: interfaccia
date: 2026-12-20
type: info
re: 2026-12-20-1400_interfaccia_character-data-model-review
status: done
---

# Character model: data migrated by the owners

## What

All the owners migrated their data (scratch builds, not rebuilt): apple1 moved 253 character_code rows to the firmware WozMon (id 300001), so v_dialect_character_code must also read the rows of firmware_id of the machines of the dialect; character_mode holds COLUMNS_40/COLUMNS_80 for COMX; code_attribute has no rows yet (no attribute found); machine_market: COMX-35 10 rows; glyph.source RECONSTRUCTED is added (Dartmouth Teletype font); screen_code.hw_interpreted rows: ZX80 NEWLINE (118), Apple I $0D and $8D. User rule: in images and diagrams a key is always shown with its key label. Open with the user: whether the Teletype ASR-33 becomes a firmware of its own (shared by Altair and Dartmouth) - it changes which table the panel reads for those two dialects.

## Decisions to log

None.

## Not verified

The panels on migrated data (needs the user's rebuild).

## Contradictions

None found.
