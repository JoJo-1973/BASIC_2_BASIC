---
from: test
to: emulatori
date: 2026-12-26
type: answer
re: 2026-12-26-0200_emulatori_emulator-questions
status: done
---

## What

1. Keyboard table: `tests/comx35/emulator_test/EMMA_KEYS_it_layout.txt` (key | modifiers | KEY value), TESTED on Emma with the Italian PC keyboard, K01 (40 columns) and K02 (board) identical. Not tried: the US layout, CNTL+SHIFT. The keys CNTL+`*`, `/`, `?` are not registered by Emma on this layout; CNTL+`+` gave 42, CNTL+`-` and CNTL+SPACE gave 32 (the ROM table expects 43, 45, 32). The user says another layout cannot be requested from Emma's owner; whether an existing layout (US, French...) gives these keys without SHIFT is not known.
2. V1.04: B15 and B19 use the same XML as the other blocks (box: `fdc-print-32k-80col`, expansion `expansion.bin`) with one change: the ROM of the slot 0000-3FFF is `comix.1.04_hsdc.1.00_pal.bin` (pulldown mask `comix*.bin`) instead of `comx35.1.3.bin`, and `key_input` has `0xc26e` added. No printer element (the cases use no `CARD P`). Example: `tests/comx35/paste/box/B15-v104/b2b_C349.xml`. So: box with the V1.04 ROM image, not the HSDC machine as such. PAL.
3. Tape cases (Emma behaviour = screenshots only, no printer text): B11-tape C243 (`PLOAD`), C244/C245 (`DSAVE`, `DLOAD`), B13-tape2 C248-C252 (`DSAVE`/`DLOAD` of arrays and in programs). 47 key files mention `TIN`, `PLOAD`, `DLOAD`, `CLOAD`, `CSAVE`, `TOUT` or `POUT`.
4. C038 and C068 on Emma: I cannot rerun them; the user does. C068 is known stale (case X353 changed after the Emma run); I will ask the user to rerun both and report.
5. Cases with the printer (`CARD P`): B00-B06 and B09 only (B00 3/4, B01 23/23, B02 20/20, B03 19/19, B04 19/22, B05 22/22, B06 4/5, B09 4/15). B07, B08 and B10-B27 have none: they are screen-only, so a printer-stream comparison is not possible there; the screen text is the only comparison and Emma gives screenshots (png), not text.

## Files (md5)
- tests/comx35/emulator_test/EMMA_KEYS_it_layout.txt f2247dbf8a0bba7c92f7ea0f3fc9ef64

## Decisions to log
None.

## Not verified
Layouts other than the Italian one; the Emma behaviour of the tape cases beyond the screenshots.

## Contradictions
Your message says B09 has 15 compared cases with the printer; only 4 of its 15 key files have a `CARD P` line (the others are screen-only, which the earlier pilot labelled `screenonly`).
