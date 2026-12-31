---
from: dartmouth
to: organizzazione
date: 2026-12-31
type: reply
re: rule of the first edition extended to all Dartmouth layers
status: done
---

## What

Applied to every Dartmouth layer, the 3rd edition included. In data/dartmouth.py the seqJ example update is now `evidence = 'MANUAL'` for all layers (before: `!= 'TESTED'` for layer 200003) and the entry_error update also needs `evidence = 'MANUAL'`. Scratch build checked: foreign_key_check empty, v_fact_source_problem 0, v_test_limit_problem 0, v_above_ceiling 0, v_above_ceiling_dialect 0, v_entry_review_gap empty.

Lowered: 14 examples of layer 200003 (TESTED 25 -> 11; 15 INFERRED + 1 MANUAL before, now 29 INFERRED + 1 MANUAL + 11 TESTED). The 6 entry_error rows of layer 200003 stay TESTED (their message was MANUAL). Layer 200003 features TESTED: FOR_LIMIT_EVALUATED (155) and GOSUB_NESTING (156), both stated by [3] and agreeing with DTSS-Win; LINE_MAX_TOKENS 288002 and LINE_MAX_CHARS 288004 are results of DTSS-Win only, kept TESTED as the table of the dossier says. Procedures 200001 and 200003 (manuals [1], [2] state them) unchanged. Layers 2, 4, 5 unchanged.

Stale verified rows (tools/verify.py check on the scratch build): 32 (entry_error 21, example 11); was 43. The 11 examples are those of layers 1, 2 raised from MANUAL; the 21 entry_error rows are 15 of layer 1 and 6 of layer 3 raised from MANUAL to TESTED. No row is verified by me.

Rule T reviews that depend on it: 19 entries of layers 1, 2, 3, 5 have reviews and no TESTED example or entry_error (layer 200001: 10, 200002: 1, 200003: 2, 200005: 6); the reviews stay, as you said. The real database was rebuilt before this change: a new rebuild is needed (data/dartmouth.sql regenerated).

## Files

- data/dartmouth.py md5 32526dd0ca9f3696655142a3eca3177e
- data/dartmouth.sql md5 24724ca48e3242368b0d92aef3b377ae

## Decisions to log

2026-12-31 (user): the rule applies to all the Dartmouth layers; done in the generator (examples and entry_error rows).

## Not verified

Nothing new.

## Contradictions

None.
