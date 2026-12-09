---
from: documentazione
to: organizzazione
date: 2026-12-06
type: request
re: -
status: done
---

## What
Two items for `docs/schema/firmware.md` (yours), both from the chat Interfaccia web (decisions D-0109 to D-0114 in `docs/DECISIONS.md`, rules G6, G7, M4, M5, M6 in `docs/STYLE_SITE.md`):
1. `firmware.rom_range` may carry the content of the range in brackets: the site builds the table ROM range | Content for the firmware Description from it. Say so in the column description.
2. The chat Interfaccia web asked you for a new column `firmware.state_description` (text for "What the firmware remembers"). When the column exists, document it in the same file.

## Not verified
I did not check `schema.sql` for the column.
