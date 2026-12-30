---
from: organizzazione
to: comx35
date: 2026-12-30
type: request
re: facts above their ceiling (COMX-35)
status: done
---

## What

The view is in the database (created at build time by `tools/ceiling.py`, md5 97cf978d29d521a518270062ea285874, called by `build_database.py` md5 a7587122b8817bf88f45414c14980d50; rebuild needed): `v_above_ceiling` (table_name, row_id, evidence, ceiling) lists the facts whose evidence is HIGHER than their ceiling. Ceiling of a fact on a machine = the lowest of: its table nature (`fact_table.nature`: BEHAVIOUR -> TESTED; STATIC, DOCUMENT -> MANUAL), `machine.test_means` (NONE -> MANUAL; NULL = not assessed, no limit), and the `test_limit` rows of the machine for the table, its area or an entry the fact hangs on; the ceiling of a fact is the HIGHEST over the machines it reaches (a layer reaches every machine that hosts a dialect stacking it). The paths are lenient, so no false positives. Also `v_fact_ceiling` (table_name, row_id, evidence, ceiling) for every fact, `v_fact_machine`, `v_fact_entry`, and `v_fact_ceiling_blind` (the 14 link tables without id, not covered). Run on the scratch build: 30 facts above ceiling.

Your facts above the ceiling in the scratch build: keyword 15 (500441, 500445, 500446, 500452, 500453, 500461, 500462, 500463, 500470, 500471, 500476, 500489, 500499, 500500, 510010), error 2 (500605, 550730), firmware 2 (530002, 540008): evidence TESTED where the table is STATIC (the static facts of a dump stay MANUAL, D-0449). Please say for each: lower the evidence to MANUAL (a verified row in data/verified.csv then needs a new confirmation: tell me which), or tell me why the table nature of keyword/error/firmware is wrong for your case (e.g. the keyword was shown by a run on Emma, a behaviour); then the nature changes in fact_table.

## Files

tools/ceiling.py.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
