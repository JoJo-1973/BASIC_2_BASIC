---
owner: chat "COMX-35"
scope: COMX-35 keyboard, KEY codes, character codes and COLOR decisions; the rest of the dossier is in comx35.md
status: draft
last_review: 2026-12-26
cap: 15 KB
---

# COMX-35: keyboard, codes and colour

- `character_code.kind` follows what the ROM does: codes 10 and 13 are controls (LF and CR, comparison in the print routine at `$0258`), not the manual's graphic symbols. Code `$86` in the 40-column output is cursor left (TESTED), in the 80-column layer it is delete, as a keyboard name Control-C.
- Core keyboard: `KEY` returns 134 for [[DEL]] and 141 for [[CNTL]] + [[C]] on the ROM tested (the manual A.2 has them swapped); 128-131 and 135-140 as in the manual (TESTED on Emma). The input table at `$057D` maps raw `$11` and `$14` to themselves, so [[CNTL]] + [[Q]] and [[CNTL]] + [[T]] reach the board only as printed codes 17 and 20 (`PRINT CHR$(20)`, TESTED); typed on the keyboard they do nothing.
- `COLOR(n)`: the ROM does not check the range; it splits n into a group (1-4, 5-8, 9 and above) and an index (two low bits of the offset), so 0 acts as 4, 13 as 9, 14 as 10, 15 as 11, 16 as 12, 17 as 9, -1 as 11 (TESTED on Emma, 7 values).
- Keyboard codes of the Superboard screen editor are the codes the keyboard sends: [[CNTL]] + [[R]] is `$8C` and [[CNTL]] + [[S]] is `$87` (manual A.2), the other CNTL keys are letter - 64. Texts follow `docs/STYLE_SITE.md`: keys to press in `[[...]]`, typed commands in backticks.
