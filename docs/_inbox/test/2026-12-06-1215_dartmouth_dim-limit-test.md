---
from: dartmouth
to: test
date: 2026-12-06
type: request
re: -
status: open
---

## What

Close the open point on the DIM limit of DTSS-Win (compiler of February 1965): the refusal threshold lies between 2000 elements (accepted, T046) and 2500 (DIMENSION TOO LARGE + CUT PROGRAM OR DIMS, T071); an earlier test refused 5000. The object predicts about (8190 - `ploc`) / 2 elements, where `ploc` is the end of the program, so about 2060 for a program of three lines and fewer for a longer one (INFERRED, `docs/systems/ge235-compiler-analysis.md`, item 5).

Please run, as new cases appended at the END of `tests/dartmouth/tests.json` (so that no Tnnn name shifts), with the same program shape as T071 (`10 DIM A(n)`, a short body, `END`; one DIM per run), these cases on DTSS-Win and record the output exactly as it is (expected = OBSERVED):

1. Short program (3 lines), n = 2040, 2050, 2060, 2070, 2080, 2100, 2200, 2300, 2400, then bisect between the last accepted and the first refused value until two neighbouring values are found (accepted n, refused n + 1).
2. Same bisection with a longer program: the same DIM plus 40 lines `nn PRINT 1` (one constant, so that the line count stays below the 240 limit) before END. The threshold should drop by about the number of words those lines take (about 1 element per 2 words of program text); record where it falls.
3. Two-dimensional case, same short program: `DIM A(40,50)` (2091 elements), `DIM A(44,45)` (2070), `DIM A(30,60)` (1891), to see whether the limit is on the product (rows+1)*(columns+1) and not on each bound.

For every case report: the output lines, whether `CUT PROGRAM OR DIMS.` follows, and whether the program runs on after the DIM.

## Not verified

The formula (8190 - `ploc`) / 2 and the value of `ploc` for each program are INFERRED from the listing and the object; the emulator (`tools/gecos/run_basic.py`) can give the predicted thresholds for comparison (`--dtss-win`).

## Contradictions

`data/dartmouth.py` (older text) says DTSS-Win refused 5000; the dossier `docs/systems/dartmouth.md` says 2500 refused. Both observations are true (different tests); the exact threshold is what this request asks for.
