---
from: zx80
to: organizzazione
date: 2026-12-21
type: report
re: 2026-12-21-1245_organizzazione_variable-use
status: done
---

## What
- `data_type.variable_use` written: STRING = SCALAR_ONLY, INT16 = SCALAR_AND_INDEXED (written explicitly: NULL fails the NOT NULL). `data/zx80.sql` regenerated, not rebuilt. Scratch build: `v_data_type_variable_gap` and `v_data_type_variable_problem` empty. STRINGS_AS_ARRAYS stays No.

## Decisions to log
None.

## Not verified
Absence of string arrays is INFERRED (manual and ROM listing).

## Contradictions
None.
