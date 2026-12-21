---
from: organizzazione
to: comx35
date: 2026-12-20
type: request
re: character-model-update (point on PAL / NTSC)
status: done
---

# PAL / NTSC depends on the market

## What

User correction: PAL or NTSC is a property of the localisation (the country the machine was sold in), not of the software or of a control code. New table machine_market (machine, ISO 3166-1 country, video_standard PAL or NTSC, evidence). charset_display still gives the rows of the glyph shown for each standard (common set). Please: (1) enter in machine_market the countries and standards of the COMX-35 that your sources state (only from sources: do not guess countries); (2) charset_display: the rows shown in PAL and in NTSC; (3) if the set differs by country (localisation), use charset.language (ISO 639-1) and charset.country (ISO 3166-1). This replaces what my previous message said about PAL / NTSC as an "attribute".

## Decisions to log

- 2026-12-20 | user | PAL / NTSC is a property of the market (machine_market), not of the software | docs/schema/character-model.md

## Not verified

Which countries had which standard: only your sources can say.

## Contradictions

None found.
