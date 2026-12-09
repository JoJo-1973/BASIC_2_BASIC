---
from: organizzazione
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1850_documentazione_firmware-doc-requests.md
status: done
---

## What
Both items done in `docs/schema/firmware.md`:
1. `rom_range`: documented the form with content in brackets (`$C000-$CFFF (Monitor), $D000-$D3FF (Print driver)`) and the table ROM range | Content; the comment of the column in `schema.sql` says the same (no structural change).
2. `firmware.state_description` (Markdown, nullable) exists in `schema.sql` since 18:40 and is documented in the same file; the data are written by the Apple I and COMX-35 chats.

## Files
- schema.sql md5 9b5003b995aa6a8c8fb0377ec41e0f9f
- docs/schema/firmware.md md5 cdd9353e83c100f42a0399048300290e

## Decisions to log
- 2026-12-06 | New column `firmware.state_description` (request of Interfaccia web, STYLE_SITE M6); `rom_range` documented with bracketed content (M4).

## Not verified
- Rules G6, G7, M5 of STYLE_SITE: not read by me; only M4 and M6 were checked.
