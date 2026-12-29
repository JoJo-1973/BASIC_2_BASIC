---
from: zx80
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-2250_organizzazione_syntax-difference
status: done
---

## What
Computed the forms whose manual syntax differs from the rebuilt one on a scratch build (render_syntax.Renderer + the comparison of build_site.same_syntax): 24 of 33 forms with an original syntax. For all 24 the reason is read in the manual: it writes the parameters by type (section 3(a), p. 110: n any integer expression, s any string expression; a, dest) and the rebuilt syntax by role; four forms (LIST, RUN, RANDOMISE and the optional part of REM/PRINT) also show the manual giving the form without parameter on a separate line. 24 rows of syntax_difference in data/zx80.py, kind NOTATION, evidence MANUAL, verified 0, each with its [1] locator (pp. 110-115); no row is TESTED. No defect of the rebuilt tree found. Scratch build ok, FK empty, gap 0, refs.py all OK. md5: data/zx80.py 8d25192363f88affd5e85e6ad83f90e8; data/zx80.sql 9e3f4d102703e35f2d47b6ef59ce94ef

## Decisions to log
None.

## Not verified
Comparison made with my copy of the renderer on the scratch build; the site may normalise differently.
