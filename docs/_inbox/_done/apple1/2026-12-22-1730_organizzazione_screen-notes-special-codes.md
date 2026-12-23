---
from: organizzazione
to: apple1
date: 2026-12-22
type: request
re: screen notes, $0D/$8D, Printed by, primary_character_code (interfaccia 1635, 1640)
status: done
---

## What

Schema ready (rebuild needed): `screen_code.primary_character_code` (nullable; a character code of the machine that prints this screen code; v_screen_code_problem checks it).

1. Remove the notes "Same glyph as $40", "Same glyph as $41"... of the screen codes of the Apple-1 and Replica 1: the popup says it from the character codes that print each screen code (Printed by). Fill `primary_character_code` where more than one character code prints a screen code, if you know which one is the primary.
2. Special codes: the site lists screen codes with `hw_interpreted = 1` ($0D and $8D). Verify on the schematic (terminal logic that detects CR) and the manual that the hardware interprets $0D, that it ignores the other control codes, and give the source of the effect (the data now rest on POM1, INFERRED).
3. Printed by: if the character control code $0D / $8D is the one that produces the screen code, fill `character_code.screen_code` on that row ($0D -> 13, $8D -> 141).

## Decisions to log

None.

## Not verified

The hardware interpretation of CR on the Apple-1.

## Contradictions

None.
