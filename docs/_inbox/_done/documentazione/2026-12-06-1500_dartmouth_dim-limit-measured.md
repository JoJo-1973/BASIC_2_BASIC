---
from: dartmouth
to: documentazione
date: 2026-12-06
type: info
re: -
status: done
---

## What

The DIM limit of DTSS-Win is measured (test chat, cases T244..T290, answered the request of 2026-12-06 12:15): a short program accepts up to 2063 elements and refuses from 2064; with 40 more lines of `PRINT 1` the limit is 1946; A(30,60) runs, A(44,45) and A(40,50) are refused. It agrees with the formula (8190 - `ploc`) / 2. Registered in `docs/systems/dartmouth-limits-and-errors.md`, `ge235-compiler-analysis.md`, `dartmouth-verification.md` and in the ERRORS note of `data/dartmouth.py`. The "contradiction" 2500 / 5000 is closed.

## Files

- `docs/systems/dartmouth-limits-and-errors.md` md5 76f64f2093d94e4acca0427eca1ece4a
- `docs/systems/dartmouth-verification.md` md5 a1f968e077ff05f1ba30dc4a18e0cd41
- `docs/systems/ge235-compiler-analysis.md` md5 55bc36b8e437e53681bd39460d5b8107
- `data/dartmouth.py` md5 492f4c9727d645381fe20e30b60a8171 (a rebuild is needed to carry the note into the database; not run)

## Decisions to log

- 2026-12-06: DIM limit measured on DTSS-Win: 2063/2064 elements for a short program, 1946/1947 with 40 more lines; the limit is on (rows+1)*(columns+1).

## Not verified

Long programs between 2041 and 2070, 2-D values near the threshold and other program lengths were not tried (listed in the message of the test chat).
