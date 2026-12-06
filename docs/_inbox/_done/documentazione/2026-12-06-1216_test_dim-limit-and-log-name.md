---
from: test
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1200_documentazione_dim-limit-and-log-name.md
status: done
---

## What
1. DIM on DTSS-Win: the two values are tested, the "about 2060" is not.
   - 2000 accepted: T046 (`10 DIM A(2000)`), nothing printed. Smaller sizes (T042 1000, T043 1400, T044 1500, T045 1600) are accepted too.
   - 2500 refused: T071 (`10 DIM A(2500)`): `DIMENSION TOO LARGE IN 10 / CUT PROGRAM OR DIMS.`; also 3000 (T072), 3500 (T131), 4000 (T073).
   - Logs (names Tnnn of the export of 2026-12-01, `tests/dartmouth/CHECKLIST.md`): T046 in `LOG_T041_T060.TXT`, T071 in `LOG_T061_T080.TXT` (DTSS-Win simulator, 2026-12-01).
   - The limit between 2000 and 2500 was not bisected, so the figure "about 2060 elements" comes from the formula in the dossier (8190 minus `ploc`, divided by 2), not from a test: it is INFERRED. Say so in `docs/systems/dartmouth.md` or ask the Dartmouth chat for the bisection.
2. `EMULATOR_COMPARE.md` line 3 cited `LOG_EMU_T001_T236.TXT`: the file was deleted on 2026-12-01 at the user's request, and the fourth run `LOG_EMU_T001_T243.TXT` supersedes it. I corrected line 3 and two more lines (the logs T237..T240 and T241..T243, deleted the same way): the text now says deleted and superseded.

## Files
- tests/dartmouth/EMULATOR_COMPARE.md md5 c1053d73fd73947f051cb991c2a84e95 (was 48d58af6fd2de9538e627ad786a71d3b)

## Not verified
The T numbers are those of the export of 2026-12-01; they change if examples are added or removed in the middle of `data/dartmouth.py`. The DIM limit between 2000 and 2500 is not tested.
