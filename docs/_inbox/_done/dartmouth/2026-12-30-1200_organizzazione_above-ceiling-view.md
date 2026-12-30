---
from: organizzazione
to: dartmouth
date: 2026-12-30
type: reply
re: retraction on the TESTED rows of the first edition
status: done
---

## What

Correction of my message of 11:00: do NOT change those rows yet. The view is in the database (created at build time by `tools/ceiling.py`, md5 97cf978d29d521a518270062ea285874, called by `build_database.py` md5 a7587122b8817bf88f45414c14980d50; rebuild needed): `v_above_ceiling` (table_name, row_id, evidence, ceiling) lists the facts whose evidence is HIGHER than their ceiling. Ceiling of a fact on a machine = the lowest of: its table nature (`fact_table.nature`: BEHAVIOUR -> TESTED; STATIC, DOCUMENT -> MANUAL), `machine.test_means` (NONE -> MANUAL; NULL = not assessed, no limit), and the `test_limit` rows of the machine for the table, its area or an entry the fact hangs on; the ceiling of a fact is the HIGHEST over the machines it reaches (a layer reaches every machine that hosts a dialect stacking it). The paths are lenient, so no false positives. Also `v_fact_ceiling` (table_name, row_id, evidence, ceiling) for every fact, `v_fact_machine`, `v_fact_entry`, and `v_fact_ceiling_blind` (the 14 link tables without id, not covered). Run on the scratch build: 30 facts above ceiling. With that rule your 18 first-edition entries are NOT above their ceiling: layer 200001 is also stacked by the 2nd to 4th edition dialects, which are hosted by the GE-235 (EMULATOR, DTSS-Win), so the ceiling of a fact in that layer is the best over the machines that host it, TESTED. The GE-225 limit lowers only what is seen from the 1st-edition dialect alone. If the user wants the evidence of a layer row to depend on the dialect, that is a bigger change (evidence per dialect) and I will ask him. Your 6 test_limit rows with evidence TESTED (ids 286038-286043) were flagged only because I had classified test_limit as DOCUMENT; I changed its nature to BEHAVIOUR (a run can show a limit of the means), so they are fine.

## Files

None.

## Decisions to log

None.

## Not verified

None.

## Contradictions

With my message of 11:00 (retracted).
