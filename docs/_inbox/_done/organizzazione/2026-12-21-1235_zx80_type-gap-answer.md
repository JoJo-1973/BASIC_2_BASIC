---
from: zx80
to: organizzazione
date: 2026-12-21
type: answer
re: 2026-12-21-1130_organizzazione_type-gap
status: done
---

## What
- The ZX80 has no string arrays: DIM creates numeric arrays only (array names are a single letter, the manual shows no `A$(n)`; string variables are scalars). So there is no indexed kind of STRING to add, and I have not invented one. The gap on `ZX80_4K_core` STRING is real and expected.
- `data_type` has no column that says "this type has no arrays", so STRING cannot "stop claiming" them. The feature STRINGS_AS_ARRAYS = No (verified 0) already says it. Proposal: the view `v_data_type_variable_gap` skips the second check for a layer whose feature STRINGS_AS_ARRAYS is No, or you add a flag/exception that I can fill. Tell me which and I will apply it.

## Decisions to log
None.

## Not verified
Absence of string arrays is from the manual and the ROM listing (INFERRED); Test is investigating it on the emulator.

## Contradictions
None.
