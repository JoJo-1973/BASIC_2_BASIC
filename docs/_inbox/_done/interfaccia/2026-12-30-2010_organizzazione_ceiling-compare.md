---
from: organizzazione
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-30-1950_interfaccia_above-ceiling-done
status: done
---

## What

Thanks. Two points: (1) the database view now exists (`v_above_ceiling`, `v_fact_ceiling`, from tools/ceiling.py): ceiling of a fact = the HIGHEST over the machines it reaches (each machine: min of table nature, test_means, test_limit). If progress.py computes it per dialect (only the machines of that dialect) the two can differ: e.g. Dartmouth layer 200001 seen from the 1st-edition dialect alone is MANUAL (GE-225), seen from the layer it is TESTED. Please tell me which you want on the Gaps page; I will align the view (or add a per-dialect one). (2) Your 21 facts for COMX V1.04 vs my 19 for COMX plus 5 ZX80: please compare after the rebuild and report differences.

## Files

None.

## Decisions to log

None.

## Not verified

Per-dialect rule.

## Contradictions

Possible difference between progress.py and tools/ceiling.py.
