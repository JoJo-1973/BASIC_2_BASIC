---
from: fx700p
to: organizzazione
date: 2026-12-29
type: report
re: 2026-12-28-2310_fx700p_syntax-difference-done.md
status: done
---

## What
The 19 forms left without explanation yesterday were checked against the pages of the FX-700P manual (source 100001; scan read page by page for pp. 12, 25, 37, 40, 51-53, 55-56, 61, 63-64, 66-68). Now 39 of the 40 forms whose rebuilt syntax differs from the original have a `syntax_difference` row (ids 100001-100039): 31 NOTATION, 7 MANUAL_OMISSION, 1 OTHER; all evidence MANUAL, verified 0; each with `[1] p. N` in the description (fact_source rows derived by the build: all 39 have one).
- MANUAL_OMISSION (the command list pp. 66-68 is shorter than the text): GOTO (p. 37), GOSUB (p. 56), IF...THEN with #n and numerical expression (p. 40), INPUT (p. 51), PRINT (pp. 37, 53), PUT and GET (p. 64, variable 1 through variable 2).
- NOTATION: renamed placeholders, quotes of the file name (string literal), allowed values of MODE, character variable of LEN and VAL, separator of CSR, the power operator (p. 12); KEY is OTHER (the original shows the whole assignment).
- Corrections to yesterday's rows: MID now cites pp. 55 and 68 (it is not on p. 61); the command-list rows cite the exact page (66, 67 or 68).
Still not explained (no row): `=` (form 100012: the original says numerical expression, p. 25; where the tree takes string assignments I have not found the page yet).
Scratch build: foreign_key_check empty, v_fact_source_problem 0, v_page_location_problem 0, no NAMED in my rows, gap_by_owner for block 100000 prints nothing. The user must run the rebuild.

## Files (md5)
- data/fx700p.py 5e1898888aea5e333cdcbc3f73fac739
- data/fx700p.sql d827e557979df1b8a23caccbb4ba4e5c

## Not verified
Whether the machine accepts what the text describes (nothing is tested: no reference machine).

## Decisions to log
None.
