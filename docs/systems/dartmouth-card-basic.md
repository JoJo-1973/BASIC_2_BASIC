---
owner: chat "Dartmouth" (consolidated by "Documentazione" 2026-12-06)
scope: Card BASIC (the 2nd edition for punched cards): definition, differences, examples; the card code table is in dartmouth-punched-cards.md
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Card BASIC

## Definition

- A dialect of its own: `DARTMOUTH_CARD_BASIC` = core + 2nd + `DARTMOUTH_CARD_layer`. It is a branch of the stack: each layer in `LAYER_DATA` names its `base`. Machine GE-235.
- Source: October 1964 manual pp. 50-52 (GRT checked on the image).
- Adds EQU, NQU, LSS, LQU, GRT, GQU (and REMOVEs the symbol relations), PAGE, MAT READ A(M,N), MAT PRINT, MAT.
- Redefines PRINT (single quotes, `;` = 5-8 punch, 8 numbers per line), READ (data deck after END), lists and tables (from 1; 1000 per list, 500 per dimension, 4000 in all). REMOVEs DATA.

## Examples

- Every entry inherited from the 1st/2nd edition whose examples used double quotes, DATA statements or relations as symbols is REPLACEd in the Card layer with the same text (`difference_notes` "Unchanged on the cards: only the examples are rewritten...") and examples converted by `card_code()` (single quotes, EQU/LSS/..., DATA lines moved to the data deck after END). They are not verified.
- Left out: tests of the Teletype compiler limits (13/14 loops, GOSUB depth, long expressions). The expected result is dropped where the output has zones or packed items (printer layout not known). `^` is kept with a note (card form unknown).
- Entries: FN, FOR, GO TO, GOSUB, IF...THEN, LOG, NEXT, RETURN, STOP.
- Relational operators: one example each for LQU, GRT, GQU, NQU (letter notation; the symbol equivalent is in the description). Written by Claude from the rule of the relation, `verified` 0, expected output YES, not run; the manuals have no example of these operators, so no `source_id`. Every entry of every dialect has at least one example.

## Open

- `CHARACTER_CODES` stays TO_DO: card codes are in `card_code` (`dartmouth-punched-cards.md`); printer codes are not entered (no source).
- The ASR-33 keyboard rows are inherited from the core and REMOVEd (`dartmouth-asr33-keyboard.md`).
