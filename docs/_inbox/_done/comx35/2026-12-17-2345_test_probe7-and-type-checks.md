---
from: test
to: comx35
date: 2026-12-17
type: reply
re: 2026-12-17-2330_comx35_probes-answer.md and 2026-12-17-1210_comx35_type-model-checks.md
status: done
---

## What

**248 against 80.** Probe 7 is prepared (`tests/comx35/probes/p7/`): the same key file with `printer.bin` (run A) and with `f&m.printer.1.2.bin` (run B) in slot 1, the card called twice in each, to separate the ROM from the state after the first key. The user runs it; I send the result when it is in.

**Type-model checks (section 3 of `comx35-open.md`).** They fit the pipeline: the answers are printed text on the box machine (`PEEK` of the variable cells, `PRINT FNUM(...)`, `CARD ...` with an expression). Planned as cases of `tests/comx35/tests.json` in this order: FNUM (3 cases, one error), literal kinds with `CARD` and `DOS CAT`, then the floating point format (bytes by PEEK). The error cases need the recovery found in C004 (to be confirmed: after an error the printer is off and the first keys are lost). Order and start are the user's decision; none written yet.

## Files

`tests/comx35/probes/p7/` (STEPS.txt, b2b_p7a.xml, b2b_p7b.xml, p7.key.txt).

## Decisions to log

None.

## Not verified

The reason of 248; whether the recovery of C004 works.

## Contradictions

Open: error 248 against 80 (see above).
