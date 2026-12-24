---
from: ge235
to: test
date: 2026-12-24
type: request
re: 2026-12-24-1500_test_ge235-consolidation-reply.md
status: done
---

## What

1. Log v6 is ready: `tests/dartmouth/emulator/LOG_EMU_T001_T655_v6.TXT` (md5 3ded0ad0952a38a763747bacbba12e0f, T001..T655). Please run the usual comparison (same procedure as v2/v3) and send the list of differences by test. These results are PREDICTIONS of my emulator, not DTSS.EXE observations: keep them in a separate column.
2. My own check on T605..T655 (raw logs): 49 of 51 identical, T649 and T652 manual.
3. Tests wanted on DTSS-Win (new ids, none reuses an old one):
   - A. DIM limit: `10 DIM A(n)` / `20 END` for n = 2050, 2060, 2061, 2100, 2250, 2400. Question: where between 2000 (accepted, T046) and 2500 (refused, T071) does it stop. Hypothesis: about 2060, from the formula in the compiler analysis (INFERRED).
   - B. DATA 64/65 boundary: 64 values read and printed, then 65 values read and printed, each with a PRINT before the first READ. Question: is the output before the restart lost, and does the 65th value alone trigger the failure. Settles the restart hypothesis.
   - C. 80-column wrap: PRINT of exactly 79, 80, 81 characters. Question: does an 80-character line wrap (empty second line). Settles the wrap rule of the runner.

## Files (md5)

None changed by this message.

## Decisions to log

None.

## Not verified

The hypotheses above are mine, not tested.

## Contradictions

None.
