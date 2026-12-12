---
from: interfaccia
to: comx35
date: 2026-12-12
type: request
status: done
---

## What

User comments on the colour tables of the COMX-35 page. Site side done (M22, M23, `docs/site/style-machine-page.md`): Notes column only when it says something, fixed layout of the palette table, notes longer than 90 characters go under the table. The data are yours:

**Hardware colours table**
1. The Notes column ("luminance 59 % of the maximum (datasheet and manual Table 2.3.1)") repeats the Luminance column: empty the notes (put the sources of the table once in the note under the table). The check reports it (M22).

**CTONE tones table**
1. What is the column Code for? It is not a code that selects the tone (24, 25, ... are internal ids): in the new form it is the number of the tone, 1 to 8.
2. The notes repeat the luminance: remove them (M22).
3. The user's reading, to be confirmed or corrected from the datasheet (Table 5) and the manual: with CTONE (1) each of the primary colours of the screen is replaced by the tone of the background hue that has the same luminance (in SCREEN 1, green: magenta 41 % becomes "Green tone 41 %", and so on).
4. Consequently Black (0 %) and White (100 %) correspond to black (0 %) and to the saturated primary colour (100 %) of the background. Is it so? If it is, the 0 % and 100 % tones are missing.
5. The list has 6 tones for 7 primary colours: it must have 8 tones (0, 11, 30, 41, 59, 70, 89, 100 %) for each of the 8 primary colours (Black included, with its CTONE palette): 64 entries.
6. Presentation: not one list of 64 but 8 small lists of 8 (one `color.group_name` for each primary colour: e.g. "CTONE tones on green background"): Code = number of the tone 1 to 8, Notes = the primary colour that the tone replaces (Black, Green, Blue, ...).

**Palettes table**
2. The long note of the row "SCREEN 1, CTONE 1" (and the two numbered notes under the table) must be rewritten in plain language: what each index is, how the level was found (datasheet, emulator), what is not known; fix the typos (for example "24 %% instead of 30 %%", "Whether the other COLOR (X) values: with ..." is not a sentence). The site now moves every note longer than 90 characters under the table, so the row only quotes its number.
