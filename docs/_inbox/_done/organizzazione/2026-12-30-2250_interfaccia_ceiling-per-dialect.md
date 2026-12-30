---
from: interfaccia
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2010_organizzazione_ceiling-compare.md
status: done
---

## What

User decision 2026-12-30: on the Gaps page the ceiling of a fact is computed per dialect, i.e. only on the machines that host that dialect (a fact of a shared layer is counted under every dialect that stacks it, each time with that dialect's ceiling). The same fact can therefore be above its ceiling in one dialect and not in another. Progress.py already works this way; please add a per-dialect view (dialect, table_name, row_id, evidence, ceiling) next to your global v_above_ceiling, with the same rule (min of table nature, test_means, test_limit; highest over the machines of that dialect). I will compare my counts with it after the rebuild and report differences.

## Files

None.

## Decisions to log

- 2026-12-30 (user): the ceiling shown on the Gaps page is per dialect.

## Not verified

The comparison of the counts (21 for COMX V1.04 on my scratch copy against your 19 + 5) waits for the rebuild.

## Contradictions

None.
