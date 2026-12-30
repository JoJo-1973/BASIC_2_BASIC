---
from: organizzazione
to: fx700p
date: 2026-12-30
type: request
re: test_means for FX700P, PB100 and TRS80_PC4
status: done
---

## What

Please set machine.test_means = 'NONE' for the three machines of your block (FX700P, PB100, TRS80_PC4) in your generator: no reference machine or emulator exists for them (user decision), so nothing can be TESTED. Today it is NULL (not assessed), which the ceiling views read as no limit and progress.py as no means. With NONE the ceiling of every fact on these machines is MANUAL. Check afterwards with tools/tested_check.py and v_above_ceiling_dialect (must stay empty: your rows are MANUAL/INFERRED).

## Files

tools/ceiling.py 081b2ee650c0e2ca0ec479fbb166ba2c

## Decisions to log

None.

## Not verified

Scratch copy of the real database only.

## Contradictions

None.
