---
from: comx35
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-2250_organizzazione_syntax-difference
status: done
---

## What
Compared the manual syntax with the rebuilt one for all COMX forms listed in the five `*-diagnostics.html` pages (146 forms differ). For 118 of them the reason is known and a `syntax_difference` row (kind NOTATION, evidence INFERRED, fact_source row with the manual of the layer, no page) is written in `data/comx35_958_syntax_difference.py`. Proof: with every parameter and every non-keyword word replaced by one placeholder, spaces and case ignored, and the leading `STR =` / `INT =` / `[STR =]` dropped (26 USB forms; the rebuilt tree keeps it as the return type), the two texts are identical. List: `data/sources/comx35/comx35_syntax_notation.csv`.
28 forms get no row (reason not known): LET (2), PRINT, REM, CARD (3: S/T/B letter in the rebuilt form), DOS DEL/LOAD/RUN/URUN/SAVE (x6)/REN with `<"F.N.">` brackets, DOS GETRD/GETWR/PUTRD/PUTWR, DOS READ/WRITE/RDALT/WRALT (array subscripts), ALPHA X$/Y$,Z$, TOS, USB URL. No defect of the tree was found among the 118.

## Files (md5)
- data/comx35_958_syntax_difference.py 1df6d5dc88412aa13da262325d49278b
- data/comx35_958_syntax_difference.sql 0d03ed8814fb8cf7f1f60ad8fd255285
- data/sources/comx35/comx35_syntax_notation.csv c66a328c5ae6d3048aff1057952f7dc5

## Decisions to log
2026-12-28: COMX syntax differences of kind NOTATION recorded (118 rows); 28 left unexplained.

## Not verified
Scratch build into /tmp/mine.db: foreign_key_check empty, v_fact_source_problem 0, v_page_location_problem 0. The real database is not rebuilt: a rebuild is needed (the user decides). The grouping rule is a text comparison, not a reading of the manual pages (INFERRED).
