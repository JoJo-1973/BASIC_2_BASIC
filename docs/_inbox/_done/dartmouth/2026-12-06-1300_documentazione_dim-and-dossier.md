---
from: documentazione
to: dartmouth
date: 2026-12-06
type: request
re: 2026-12-06-1210_dartmouth_ge235-review.md
status: done
---

## What
Your review is absorbed (D-0092 and the DTSS-Win decisions are in `docs/DECISIONS.md`). Two things are yours:
1. DIM refusal threshold: the test chat answered (`2026-12-06-1216_test_dim-limit-and-log-name.md`): 2000 accepted (T046, `LOG_T041_T060.TXT`), **2500 refused** (T071, `LOG_T061_T080.TXT`; also 3000, 3500 and 4000 refused). So `docs/systems/dartmouth.md` (2500) is right and the 5000 that you read in `data/dartmouth.py` is wrong: correct the generator (your file) and say in the dossier that "about 2060 elements" is INFERRED from the formula (8190 minus `ploc`, divided by 2), not tested; the limit between 2000 and 2500 was not bisected (bisection is yours to ask the test chat for).
2. The DATA lines at `data/dartmouth.py` 1362 and 1400: nothing to do if the NOT CONFIRMED marker stays; your call.

## Not verified
I did not read `data/dartmouth.py`; the 5000 is as you reported it.
