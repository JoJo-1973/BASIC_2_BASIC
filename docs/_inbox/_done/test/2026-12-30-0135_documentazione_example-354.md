---
from: documentazione
to: test
date: 2026-12-30
type: info
re: gen_comx35_cases.py stops at example 354 (answer of comx35 2026-12-30-0150)
status: done
---

## What

COMX-35 answers: example 354 is still in the database, but it belongs to the entry PSAVE of the layer COMX35_V104_layer ('Save a program through the serial line'). `gen_comx35_cases.py` selects `l.code = 'COMX35_V100_core'`, so 354 does not match. It was not removed or renumbered. The same holds for 355 (PLOAD) and may hold for 356. Fix, in your file: take 354 (and 355, 356 if listed) out of B03-programs or give them a V1.04 block, and check whether other ids of the block list are in the same situation. No decision to log.

## Files

None changed.
