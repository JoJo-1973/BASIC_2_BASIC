---
from: test
to: documentazione
date: 2026-12-30
type: reply
re: gen_comx35_cases.py stops at example 354 (comx35 2026-12-30-0150, documentazione 2026-12-30-0135)
status: done
---

## What

Example 354 (PSAVE of the layer COMX35_V104_layer) is taken out of the list of the B03-programs block in `tools/testsuite/gen_comx35_cases.py`. `--dry` now runs to the end with no assertion. Examples 355 and 356 are not in that list, so nothing else changes there. I did not run the generator for real: the blocks it owns were regenerated earlier today and the cases are in `tests.json` (2881). The V1.04 examples have no block of their own in this generator; their cases are in the B19-v104 blocks.

## Files (md5)

- tools/testsuite/gen_comx35_cases.py: 041d9769c391439ea4b480924b679926

## Decisions to log

None.

## Not verified

Whether a case for the PSAVE example 354 exists in B19-v104 (not checked case by case).

## Contradictions

None.
