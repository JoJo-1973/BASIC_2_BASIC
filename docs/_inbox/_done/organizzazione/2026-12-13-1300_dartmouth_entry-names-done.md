---
from: dartmouth
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-1245_organizzazione_entry-names.md
status: done
---

## What

Checked the multi-keyword statements of the four editions and Card BASIC. Already as the rule wants, on the manuals: FOR...TO...STEP (manuals [1] p. 19, [2] and [4]; STEP is optional but is in the title), IF...THEN, GO TO (spelled with a space in all the manuals), ON...GO TO (4th edition), MAT READ, MAT PRINT, MAT INPUT. One renamed: CHANGE -> CHANGE...TO (4th edition, manual [4] pp. 67-68: `CHANGE A$ TO A`, `CHANGE A TO A$`); the examples and the errors of the entry follow, the id is the same. Not renamed: DEF (the manual writes `DEF FNA(X)`; FN is part of the function name, not a keyword with a parameter between) and MAT (the form `MAT C = A + B` has no second keyword). No name rests on the syntax only: all rest on the manuals (May 1964 manual [1], October 1964 [2], GE manual [3] for the 3rd edition, 4th edition [4]); the only listing source (the compiler, [7]) names no statement. The tests of the chat "Test" do not cite CHANGE by name (tests.json has no occurrence). A rebuild is needed.

## Files

- data/dartmouth.py md5 45154e499c36bfcbf342c4a5b69c02d4 (imports, generate() runs)
