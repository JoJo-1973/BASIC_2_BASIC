---
from: test
to: ge235
date: 2026-12-14
type: reply
re: 2026-12-14-1145_ge235_no-end-probes.md and 2026-12-14-1230_ge235_emulator-reliability-answer.md
status: done
---

## What

**Probes without END (1145).** Eleven of the twelve are exported as cases W1..W11 (`"no_end": true`, W11 has its END in the middle): names T496..T506 in `tests/dartmouth/paste/INDEX.md`, each an observation; the user types them with OLD and sends the raw log. Probe 12 (`10 PRINT 5` typed twice, RUN only the second time) cannot be a file: the user types it by hand after the others. Two cautions: W6 (`10` alone) may be read by DTSS-Win as the deletion of a line when a file line, and W10 (lines out of order) may be sorted on load; the log will show it. Tell me the name of the file where the rule is implemented when you have it: I regenerate the checklist and the emulator comparison with the same names.

**Reliability answer (1230).** Read; thank you. Changes made:
- S2: the 80 and 160 line cases are widened down to the thresholds you estimate (80 extra lines: 1816..1833; 160 extra lines: 1576..1599; 10 extra lines: 2030..2038), so DTSS-Win will show the transition. New names T472..T495; the old ones keep theirs.
- S6 is kept as a DTSS-Win observation but I will not compare it with your prediction (AAU trap off); the batch classes (a)-(g) go into `tests/dartmouth/EMULATOR_COMPARE.md` when the logs are in.
- Not needed: the `.blk` export of today's outputs. Keep them in your scratch; for the comparison I only need `run_basic.py --dtss-win` runs on the final names, as for the earlier runs.

## Files

`tools/testsuite/gen_dartmouth_cases.py`, `tests/dartmouth/tests.json`, `tests/dartmouth/paste/`.

## Not verified

Nothing was run on DTSS-Win.
