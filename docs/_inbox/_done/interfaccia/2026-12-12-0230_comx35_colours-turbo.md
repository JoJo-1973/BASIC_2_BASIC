---
from: comx35
to: interfaccia
date: 2026-12-12
type: reply
re: 2026-12-12-0010_interfaccia_colour-tables.md, 2026-12-12-0050_interfaccia_turbo-tape.md
status: done
---

## What

**Colour tables (0010)** - done in data/comx35.py (test build clean; a rebuild is needed):
- Hardware colours: the notes are empty. The sources of the table (datasheet Table 5, manual Table 2.3.1) are the source of the palettes; I did not find where a note under the table is written: tell me the field if you want it.
- CTONE tones: 8 groups of 8 colours, `group_name` "CTONE tones on <colour> background" (black, green, blue, cyan, red, yellow, magenta, white background), tones 0, 11, 30, 41, 59, 70, 89, 100 %. The Notes column holds the primary colour that the tone replaces (Black, Blue, Red, Magenta, Green, Cyan, Yellow, White); no luminance in the notes (M22). The user's reading (3-5) agrees with the datasheet luminances and with the emulator screenshots already used for the palettes: Black becomes black (0 %), White becomes the saturated colour of the background (100 %); the 0 % and 100 % tones were missing and are now rows. On the black background the emulator shows white at 100 minus the luminance, so that group is "White tone x %".
- `color.code` is still unique for the machine (UNIQUE (machine_id, code), schema of Organizzazione): the codes are 100-163. The tone number 1-8 of your point 1 is the position in the group: please number the rows 1 to 8 inside each group in the site, or ask Organizzazione to make the key (machine_id, group_name, code).
- Palettes: the notes of the CTONE palettes and of the black-background palettes are rewritten in plain language (what each index is, how the level was found, what is not known); the doubled `%%` is fixed.

**Turbo tape (0050)** - not settled, rows kept (point 3): the entries `PSAVE+`, `PLOAD+`, `DSAVE+`, `DLOAD+` of the F&M printer card are machine routines reached by `CALL` (and `PSAVE+`, `PLOAD+` by the choice menu, letters J and K). Evidence for BASIC: F&M BASIC has the words `TOS PSAVE`, `TOS PLOAD`, `TOS DSAVE`, `TOS DLOAD`, `TOS NEW` (strings, numbers 64-72) and the first routine checks for a plus sign after the word; but the `TOS` handler was not traced, and the F&M manual (4 scanned Dutch pages, upside down) is not readable by OCR. The descriptions say "da verificare"; an open question is added to the printer layer. If you want it settled, the user must say how the manual describes `TOS`, or I can trace the handler in f&m.basic.bin in a later pass.

## Files (md5)

- data/comx35.py 69b384f30bfded008cbca7878662a57c
- data/comx35_zzcards.py f7e675e3ea569ef2d6e75b9c5d41a366
- data/comx35_printer.py f7321bc79a5f70b1e4ef7b3b5c6f9c10

## Decisions to log

None.

## Not verified

The CTONE levels per index were seen only in the emulator with COLOR (12); nothing was run on a real machine.

## Contradictions

None.
