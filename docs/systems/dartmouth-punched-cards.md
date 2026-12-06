---
owner: chat "Dartmouth" (consolidated by "Documentazione" 2026-12-06)
scope: the table card_code (punched-card codes of Card BASIC / GE-235 compiler table s2) and its data
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Punched-card codes (`card_code`)

## Table and rules

- Table `card_code`: character, punches (e.g. `5-8`), value read by the card reader, software code, evidence. View `v_dialect_card_code` (key machine, character, punches).
- There is no `table_kind` for card codes (it would show a gap for every dialect without cards); the state stays in the notes of `CHARACTER_CODES` of Card BASIC.
- The `value` is the 6-bit code of table `s2` of the GE-235 compiler (`data/sources/dartmouth/BA-3.txt`, listing lines 1284-1362). Table `s2` is the character code of the GE-235 compiler: it also serves the Teletype compiler (DTSS-Win, via the Datanet-30), not only the card reader, and no source says it is the card reader's code.

## Data

- `CARD_S2` / `card_code_rows()` in `data/dartmouth.py`: **57 rows** in the Card BASIC layer (10 digits, 26 letters, 21 signs, `/` twice), machine GE-235, ids `ID + 6001...`. All 57 have evidence MANUAL (database of 2026-12-06).
- `value` was checked on the scan `data/sources/dartmouth/BASIC Compiler.pdf` (134 pages, PDF page = listing page + 6, `s2` on PDF pages 125-126; also `Basic_Rescans.pdf`): the transcription of the listing is right except positions 18 (B, not "a") and 44 (`*`, not "+"). The header says that the codes -63 and -48 are deleted from the line.
- `punches` follow the zone + row reading of Tassonomia (none/12/11/0 = 0/16/32/48, rows 1-9, 8-2...8-7 = 10...15). All 57 punches match the BCD memory codes of appendix E-1 of the GE-235 manual (source [14], PDF page 317), so the evidence is MANUAL; the semicolon was already MANUAL (punches written "5-8" as in [2] p. 50). The manual shows other native glyphs for codes 10, 11, 12, 15 and 28, recorded in the notes of the rows: 10 (2-8) is the Index action of the console typewriter, with no character on cards; 28 (12-4-8) is a currency sign; the listing comment (`/`) and DTSS-Win (`'` and `"`) give Teletype readings.
- `char_code` = the ASCII code of the character (NULL for the quote, single on the cards, double on the Teletype).
- Notes on ( ) (internal codes of [ ]), the quote, `?`, the two slashes (10 and 49) and `^` (47: the power can be punched; open question of Card BASIC updated).
- Not entered: bell, CR, tab, EOM, space (no punch), line feed, fill.

## Site

- Dialect page panel: `docs/site/dialect-page-panels.md` (Punched-card codes).

## See also

- `dartmouth-card-basic.md`, `ge235-compiler-analysis.md` (the `s2` table in the compiler).
