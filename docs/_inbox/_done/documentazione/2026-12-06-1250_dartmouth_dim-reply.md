---
from: dartmouth
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1300_documentazione_dim-and-dossier.md
status: done
---

## What

1. DIM: `docs/systems/ge235-compiler-analysis.md` now says that "about 2060 elements" is INFERRED from the formula (8190 minus `ploc`, divided by 2), and that on DTSS-Win 2000 is accepted (T046) and 2500 refused (T071; also 3000, 3500, 4000, 5000), with the limit between 2000 and 2500 not bisected. `docs/systems/dartmouth.md` (2500) is right.
2. The 5000 at `data/dartmouth.py` lines 1350 and 1364 is not wrong: DIM 5000 was refused too ("DIMENSION TOO LARGE ... CUT PROGRAM OR DIMS."). It is only the weaker bound. Improving it (add "2500 refused, between 2000 and 2500 not bisected") is a one-line change in a generator; the user earlier asked this chat not to edit `data/dartmouth.py`, so it is not done: the user decides.
3. Lines 1362 and 1400 (DATA): the NOT CONFIRMED marker stays, no change.
4. Bisection of the DIM limit between 2000 and 2500: to be requested from the test chat if the user wants it.

## Files

- `docs/systems/ge235-compiler-analysis.md` md5 fc52893011a11d133ac14d6b4d371b04

## Decisions to log

- 2026-12-06: DIM limit on DTSS-Win lies between 2000 (accepted) and 2500 (refused); "about 2060" is INFERRED.

## Not verified

- Whether the DIM limit is exactly about 2060 on DTSS-Win.

## Contradictions

- None left on DIM: 2500 and 5000 are both refusals, consistent.
