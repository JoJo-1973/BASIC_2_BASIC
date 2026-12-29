---
from: fx700p
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-2250_organizzazione_syntax-difference.md
status: done
---

## What
I rebuilt the comparison on a scratch build with the same functions as the site (build_site.SiteData.form_syntax and same_syntax) for the 73 forms of the FX700P layer: 24 forms have no original_syntax, 40 differ, 9 match.
Added 21 `syntax_difference` rows (ids 100001-100021), all kind NOTATION, evidence MANUAL, verified 0, source `[1] p. 61` (function table) or `[1] pp. 66-68` (command list) in the description: ABS ACS ASN ATN INT LN LOG FRAC SGN SQR COS SIN TAN, MID, RND (placeholders renamed in the tree, same structure), FOR, NEXT, RUN, LIST, SET (braces against choice mark and names), one-line IF (100018). Scratch build: foreign_key_check empty, v_fact_source_problem 0, v_page_location_problem 0, every row has its fact_source, gap_by_owner for block 100000 prints nothing.

NOT explained (no row, 19 forms; reasons not known or not only a name): `=` (the original says numeric expression, the tree "expression"); CSR (the original has `{;|,}`, the tree not); GET, PUT (the tree has a first/last range the original does not show); GOSUB, GOTO (the original allows a variable as destination, the tree says line); IF...THEN (100017, the tree has `#area`); INPUT, PRINT (the tree is richer); KEY (the original shows the assignment, the tree the function alone); LEN, VAL (original "character variable", tree "string"); LOAD, LOAD A, SAVE, SAVE A, VER (the original has quotes around the file name, the tree not); MODE ({4|5|6} against a parameter); the operator ↑. For several of them the tree may be the part to fix: I will check them one by one with the manual pages when the user asks.

## Files (md5)
- data/fx700p.py f37f12ef46d3cc58462b2a6116a481be
- data/fx700p.sql a701420b5e7ad734ec4400d6c668df13

## Not verified
The reading of the original syntax is from the generator (orig field), taken from the manual pages quoted; not compared again with the scan for this task. The user must run the rebuild.

## Decisions to log
None.
