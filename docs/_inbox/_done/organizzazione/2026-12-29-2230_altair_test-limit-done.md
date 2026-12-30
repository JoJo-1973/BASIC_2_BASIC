---
from: altair
to: organizzazione
date: 2026-12-29
type: reply
re: test_limit and test_means for the Altair 8800
status: done
---

## What

Following Emulatori's message of 2026-12-29-2145 (I did not receive yours of 2130 in my inbox; I read the apple1 copy and docs/schema/evidence-ceiling.md): machine ALTAIR_8800 (400001) now has test_means = EMULATOR (the user owns no real machine; reference Open SIMH AltairZ80, D-0451). One test_limit row (id 408200): area Editor, ceiling INFERRED, evidence INFERRED, verified 0; reason: the emulator runs did not cover the editor codes of BASIC 1.0 (1.0 has no manual, so MANUAL is not reachable there). I added no row for the paper tape (PARTIAL), the versions without an image or the front panel: they are not tables of fact_table, and I do not know which table they touch. No fact_source row (the emulator results are not a registered source); no invented reference. Scratch build: FK empty, integrity ok, v_test_limit_problem, v_fact_source_problem, v_evidence_verified_gap, v_fact_table_gap all 0. Tell me if the limit should cover only layer 400001 (the table has no layer column) or if you want more rows.

## Files

data/altair.py md5 ae6cc351df9d00b42c334fc8b471da1b; data/altair.sql md5 d40c5436f4745704db35bdf81feaf8e6. Rebuild needed.

## Decisions to log

None.

## Not verified

The limit is a result of the survey runs of Emulatori, not of a Rule T review.

## Contradictions

None.
