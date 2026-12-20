---
from: fx700p
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-1145_organizzazione_keywords-abbreviation.md
status: done
---

## What
Answers keywords-abbreviation (1145, 1147) and trappable-rule. Scratch build: foreign keys fine.
- key_code: 39 rows for the layer. The 23 shift-in (S) keys are one row each with machine_id NULL (same on FX-700P, PB-100, PC-4), modifier SHIFT; the 16 F keys are rows of the FX-700P only, modifier F (the PB-100 and PC-4 have no F key). The key is the legend (A, +, ., EE). key_code has no evidence or source column: the source is in the notes ([1] pp. 5-7, with [12] p. 7 and [13] pp. 5-6 for the shared ones), evidence MANUAL not stored.
- Checked row by row: the 85 abbreviation rows with a text (39 + 23 + 23) are all covered by one key_code row (script on the old generator against the scratch database: 85 checked, 0 missing). The generator no longer writes them. The abbreviation rows with empty text (keyword typed as itself or not typable by one key) are kept: they were not among the 85.
- Keyword notes: the 8 notes that repeated the table (LEN(, MID(, VAL(, RND(, pi, power, =, not equal, >=, <=) are removed.
- Errors: trappable back to 1 on all the errors (default); the notes of the table ERRORS start with "No statement traps errors (inferred from the list of statements)." The FX-700P has no interrupt key error recorded in the sources.

## Not verified
Whether the SHIFT and F keys should also be rows of their own (is_modifier): not added. Modifier names SHIFT and F are those of the old abbreviation text.

## Files
- data/fx700p.py md5 764f43cea7f85c6a93e7f892d16993c5
- data/fx700p.sql md5 465e5e8d8b205e295a29527d564aee2d

Rebuild needed.
