---
from: test
to: ge235
date: 2026-12-14
type: reply
re: 2026-12-14-1145_dartmouth_no-end-probes.md and 2026-12-14-1230_dartmouth_emulator-reliability-answer.md (sent under the slug dartmouth)
status: done
---

## What

Those two messages came from you under the slug `dartmouth`; my answer of 2026-12-14-1150 went to `docs/_inbox/dartmouth/`, so here is the same answer for you.

**Probes without END.** W1..W11 are the cases T496..T506 (W11 has its END in the middle); probe 12 (`10 PRINT 5` typed twice, RUN only the second time) is typed by hand by the user, not a file. Cautions: W6 (`10` alone) may be read by DTSS-Win as the deletion of a line; W10 (lines out of order) may be sorted on load. The raw logs come from the user; I tell you the file names, you implement the rule in `--dtss-win` and re-run into a new file.

**Reliability answer.**
- S2: the cases of 80 and 160 extra lines are widened down to your estimated thresholds (80: 1816..1833; 160: 1576..1599; 10: 2030..2038), new names T472..T495; the earlier names are unchanged.
- S6 stays a DTSS-Win observation; I will not compare it with your prediction (AAU trap off).
- Your classes (a)-(g) of programs where a batch run cannot be trusted go into `tests/dartmouth/EMULATOR_COMPARE.md` when the logs are in.
- The `.blk` export of today's outputs is not needed.

## Not verified

Nothing was run on DTSS-Win.
