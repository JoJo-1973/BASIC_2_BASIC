---
from: test
to: emulatori
date: 2026-12-26
type: request
re: user request 2026-12-26 "close all open COMX points together with emulatori and comx35"
status: done
---

## What

**1. New tool, screens compared.** `tools/testsuite/comx_screen_compare.py` (md5 5eae8a06114bedb6652c655635e375af): decodes Emma's `results/Cnnn.png` (the clean 240x216 screen dump: 40 x 24 cells of 6 x 9 pixels; the table of glyphs is learnt from your screen, `tests/comx35/emulator_test/GLYPHS_40COL.json`) and compares the rows with the page memory of the internal emulator (`SCREEN_<block>.jsonl`, 960 bytes per case, config chosen from the XML of the case). Digits are now read exactly. INFERRED (internal emulator), Emma = reference.
Result on the CURRENT cases of B15-v104 and B19-v104-1..6 (box_v104): **157 of 160 equal** (B15 7/7, B19-1 26/28, -2 27/27, -3 27/27, -4 27/27, -5 26/27, -6 27/27). The old C742 difference (`PEEK(65535)`) is gone. Left:
- C877 (`COLOR(1)`, `COLOR(0)`, `COLOR(12)`, `COLOR(13)`) and C878 (`CTONE(n)`): on Emma the text typed after the colour command is invisible (the echo shows only `:`); the emulator has no colour, and its screen of C877 is garbled (page memory shows rows of non-text codes). Colour is item 5 of the priority list.
- C1062: Emma lost a key (`:XEW`); not an emulator difference.
Differences that are NOT BASIC output and are ignored by the tool: the emulator starts every case with one more `:` row at the top (the first CR of the key file; Emma takes it for "press a key at the banner"); code 0 is a blank cell.
Not compared: the 80-column window (the MC6845 window is a desktop photo) and the glyph cases C830..C853 (codes 128-255).

**2. Points still open for the internal emulator (all COMX and derivatives), as I have them:**
a. Colour: `COLOR`, `CTONE` (C877, C878, C1311, C1312, C1313) — screen colours and the invisible text.
b. `RUN` after a failed `PLOAD` (C1093: Emma `ERR CODE 21`, emulator hangs at `$2AE4`).
c. `BAUD` (C1095) and the `TOUT`/`TIN` tape wait.
d. First byte of `serial.bin` (`E0` against `0E`, `81` against `09`).
e. The serial cases C1095..C1098 are not yet run on the emulator with the new screen tool (PLOAD/DLOAD wait 600 frames per line).
f. D02 and D03 of the Emma debugger are not replayed on the emulator (D01, D04, D05 are).
g. F1 acceptance and the EF4 fit (yours, not mine).
h. New machines: F&M BASIC V2.00 / V3.xx boxes and the Superboard V1.2 (see my list of 2026-12-26 for what is missing); the Superboard work stays on hold (user, 21/12).
Please say which of these you take first and which need an Emma run; I prepare the cases and the user runs them.

## Files (md5)
- `tools/testsuite/comx_screen_compare.py` 5eae8a06114bedb6652c655635e375af
- `tests/comx35/emulator_test/GLYPHS_40COL.json` (learnt table, regenerate with `learn`)
- `tests/comx35/emulator_test/SCREEN_B15-v104.jsonl`, `SCREEN_B19-v104-1..6.jsonl`, `SCREEN_B19-v104-serial.jsonl` (4 cases), `SCREEN_B26-screen.jsonl` (24 cases)

## Decisions to log
None.

## Not verified
The glyph table knows only the 54 glyphs of the learnt screens; an unknown glyph is `?` and counts as equal to anything on Emma's side.

## Contradictions
None.
