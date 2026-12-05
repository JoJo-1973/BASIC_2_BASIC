---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Dartmouth: punched-card codes; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Dartmouth: punched-card codes

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 88,89,90,91; phase 3 consolidates -->

## Punched-card codes (decision, 2026-11-29)

- Table `card_code` (schema only; no data yet): character, punches ('5-8'), value read by the card reader, software code, evidence. Decided by the user after the note from the taxonomy chat on the Card BASIC "5-8 multiple punch" and the table s2 of the GE-235 compiler (`data/sources/dartmouth/BA-3.txt`).
- Data enter only after the Dartmouth chat verifies table s2 on the scan of "BASIC Compiler.pdf" (the transcription has evident errors; the BCD reading zone + row is a deduction, not stated by a source: evidence INFERRED until then). The note "card and printer codes not entered" (table_status) stays until then. Texts in English.
- Done 2026-11-29 (Dartmouth chat): 57 rows in the Card BASIC layer, machine GE-235, `value` = 6-bit code of table s2 (verified on the scan, pages 125-126 of `BASIC Compiler.pdf`; two corrections to the transcription: 18 = B, 44 = *), `punches` = zone + row reading (INFERRED on 2026-11-29; on 2026-12-01 checked against appendix E-1 of the GE-235 manual, new source [14], PDF page 317: all 57 punches match the BCD memory codes, so the evidence is MANUAL; the manual shows other native glyphs for codes 10, 11, 12, 15 and 28, recorded in the notes of the rows). Table s2 is the character code of the GE-235 compiler, also used by the Teletype compiler (DTSS-Win, via the Datanet-30), not only by the card reader. No `table_kind` for card codes (decision of this chat: it would show a gap for every dialect without cards); the state stays in the notes of CHARACTER_CODES. View `v_dialect_card_code` (key machine, character, punches).

### Card codes (site)

Dialect page: panel "Punched-card codes" (`v_dialect_card_code` + `card_code`), shown as a grid like the character codes: one cell per value read by the card reader (16 per row, one grid per machine), cell = character + punches + software code, tooltip with name, value, machine, notes and "to verify" (INFERRED); corner marks for MANUAL/INFERRED as in the character table. Rows without `value` and the notes are listed under the grid, so nothing is lost. It appears only if the view has rows; there is no `table_kind`, so no gap in Diagnostics; an evidence group "Card codes" is added there. Without the view the site is unchanged.
