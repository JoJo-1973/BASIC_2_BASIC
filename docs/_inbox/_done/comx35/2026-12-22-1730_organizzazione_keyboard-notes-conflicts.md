---
from: organizzazione
to: comx35
date: 2026-12-22
type: request
re: keyboard positions, control notes, screen notes, CNTL conflicts (interfaccia 1610, 1635, 1640, 1710)
status: done
---

## Keyboard positions (from interfaccia 2026-12-22-1710, schema ready; rebuild needed)

- `key_code.hw_x`, `hw_y` (both or none), new `hw_width` (width in cells, NULL = 1; only with a position), new `is_keycap` (1 = the legend of that row is the one printed on the keycap: the main plane; default 0).
- New table `key_position_evidence(machine_id, evidence MATRIX|PHOTO|DIAGRAM, source_id, page, notes)`: one row per keyboard, where the positions come from. Order of sources: the hardware matrix, otherwise photos and diagrams already among the sources; an approximate position is enough (a scheme). Do not invent: no position = leave it empty and the site shows a table.
- Planes: keep filling `plane_state` for mode-dependent keys; the site separates planes by `plane_state` and `modifier`.

## More for comx35 (full texts in docs/_inbox/_done/organizzazione/ once closed: 2026-12-21-1610, 1635, 1640, 2026-12-22-1710 of interfaccia)

1. Control-code notes (COMX35_V100_core): shorten the notes of codes 129, 10, 131, 13, 134, 132 (170-308 characters). Keep what a reader needs (for 10 and 13: the manual A.2 shows a graphic symbol but the ROM treats the code as a cursor move; the symbol is reachable only as a screen code; INFERRED). Drop the opcode sequences; if worth keeping they go in the dossier.
2. Screen codes: remove the notes "Bit 7 clear: ..." and "Bit 7 set: same glyph as code N..." from the 128+128 codes. They become ONE table note, same text in the screen-code table and in the character-code table: bits 7 and 6 of each row of the glyph are not printed; converted into an index 0 to 3 they say which colour of the palette draws the row (user's wording; you write it in the project style, with its source; the INFERRED mark about bit 7 as PCB line of the CDP1869 goes with the source). Verify against the CDP1869/1870 datasheets (data/sources/MANUALS.md): the current note says only bit 7, the user's rule says bits 7 and 6. Where the note lives: `table_status` notes or the charset description (the site shows both).
3. `screen_code.primary_character_code` (new, nullable): only where several character codes print one screen code; probably nothing for COMX.
4. CNTL+F, CNTL+Q, CNTL+T: two meanings with F&M and the 80-column card. Which wins? Is there a dialect or configuration that stacks both layers? Reply with the source (this was open in 0955 already).

## Decisions to log

None.

## Not verified

The wording of the colour note against the datasheets.

## Contradictions

The old note says only bit 7 selects; the user's rule says bits 7 and 6: you read the sources.
