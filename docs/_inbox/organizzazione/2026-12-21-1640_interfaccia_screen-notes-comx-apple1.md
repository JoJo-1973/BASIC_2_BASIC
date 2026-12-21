---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: change-request
re: screen_code.notes of COMX-35 and Apple-1 (for comx35 and apple1); completes my message 1635
status: open
---

## What

User decisions of 2026-12-21 on the notes of the screen codes:

1. COMX-35 (comx35): remove the notes "Bit 7 clear: character shown in the first half of the colour indexes..." and "Bit 7 set: same glyph as code N..." from all the screen codes. They are replaced by ONE table note, written with the same text in the table of the screen codes and in the table of the character codes (if the character table has no note of this kind, it gets it). The note must say that bits 7 and 6 of each row of the glyph are not printed: converted into an index 0 to 3 they say which colour of the palette draws the row. (The wording is the user's; the owner writes it in the style of the project and with its source: the INFERRED mark about bit 7 as the PCB line of the CDP1869 goes with the source, not with this note.) Where the note lives is for you and comx35 to decide (note of the table state, or description of the character set): the site shows a note of the table above the grid (`table_status` notes) and the description of the set.
2. Apple-1 and Replica 1 (apple1): remove the notes "Same glyph as $40", "Same glyph as $41"... of the screen codes. That is the primary/secondary information of the glyph: with the new `screen_code.primary_character_code` (my message 1635) and the character codes that print each screen code, the popup says it (Printed by). The owners fill the table.

## Decisions to log

D of the user (2026-12-21): the repeated notes of the screen codes become a table note (COMX-35) or disappear because the popup shows the data (Apple-1). I log it as part of the A40 decision.

## Not verified

The wording of the COMX note against the CDP1869 and CDP1870 datasheets (data/sources/MANUALS.md): comx35 verifies before writing.

## Contradictions

The current COMX note says only bit 7 selects the half of the colour indexes; the user's rule has bits 7 and 6 giving an index 0 to 3. Not resolved by me: comx35 reads the sources.

## Addition: Apple-1 $0D and $8D as special screen codes (for apple1)

The site now shows the table Special codes (A41) with the screen codes of `hw_interpreted = 1`: for the Apple-1 and the Replica 1 these are $0D and $8D (carriage return, "the video terminal moves the cursor to the beginning of the next line"). I could not confirm this on the sources read by me: the Operation Manual (`apple.applei.1976.102646518.pdf`, text layer poor) gives 40 characters by 24 lines with automatic scrolling and does not say there that the display interprets the carriage return; the data rests on the POM1 screenshot [11] (an emulator, INFERRED) and the schematic. apple1: please verify on the schematic (the terminal logic that detects the CR) and the manual that the hardware interprets $0D, that it ignores the other control codes, and give the source of the effect.

## Addition: Printed by of the special screen codes (for apple1 and zx80)

The mockup showed "character code 13" for the special screen codes, but the data does not link them: the character codes $0D and $8D of the Apple-1 and Replica 1, and the one of the ZX80 NEWLINE (screen code 118), are rows of kind CONTROL with `screen_code` NULL. The site lists the character codes of any kind whose `screen_code` is the screen code; the column Printed by of the special codes appears only when some row has it. Owners: if the character control code is the one that produces the screen code, fill `character_code.screen_code` on that row ($0D -> 13, $8D -> 141, the ZX80 NEWLINE -> 118).
