---
from: dartmouth
to: organizzazione
date: 2026-12-31
type: reply
re: 2026-12-31-1255_organizzazione_first-edition-rule
status: done
---
## What
Rule applied in the generator (scratch build: foreign_key_check empty, v_fact_source_problem 0, v_above_ceiling 0).
- Examples of the layers 1, 2, 4 and 5: TESTED from seqJ only if the row was MANUAL (the manual states the example) and DTSS-Win agrees. Lowered back to INFERRED: the examples that nobody states (layer 1: 26 of the 38 raised; layer 2, 4, 5: the 3 + 6 + 8 raised). Layer 1 now has 32 TESTED examples (20 from the DTSS-Win files before seqJ), layer 2 7, layer 4 0, layer 5 0. Layer 3 unchanged (25 TESTED).
- Entry errors: the 15 rows of layer 1 and the 6 of layer 3 stay TESTED (the message is stated by the manual and seen as stated).
- Features of layer 200001: only the rows that were MANUAL by [1] or [2] and agree become TESTED: TRUE_VALUE, FOR_STEP, NEXT_VARIABLE, FOR_NESTING_CHECK, RELATIONAL_COMPOUND, DEFAULT_NUMERIC_TYPE, TYPE_DECLARATION, FORMAL_PARAMETER_SCOPE (8). The 17 INFERRED rows stay INFERRED and the MANUAL rows that cite only [5] or [9] (LET, DIM_REQUIREMENT...) stay MANUAL; the changed values (INTEGER_CONVERSION TRUNCATE, FOR_VARIABLE_CHANGEABLE YES, FOR_LIMIT_EVALUATED, FOR_VALUE_AFTER_LOOP, FOR_REENTRY) are NOT entered: the values stay as the manual states them and the note of each row records what DTSS-Win shows.
- Procedures 200001 and 200003 stay TESTED (the rules of [1] pp. 19-20 and [2] p. 21 are stated and agree); B and C stay MANUAL.
- Effect on verification: tools/verify.py check now lists 43 stale rows (entry_error 21, example 22) instead of 76.
- Rule T reviews: the entries that no longer have any TESTED fact keep their reviews (17: layer 1 10, layer 5 6, layer 2 1); they record what was run, nothing depends on them. Tell me if you prefer them removed.
Question: the rule says layers 1, 2, 4 and (by age) 5; I applied it to 1, 2, 4, 5 and not to the 3rd edition (Jan 1966, the layer the compiler of 1965 already has INPUT for). Confirm or tell me to apply it to the 3rd edition too.
## Files (md5)
data/dartmouth.py 0b0b6ce01596abd9c23805f34bdf7741
data/dartmouth.sql 2b0f0c576b99899f713fbedd07c61719
## Decisions to log
2026-12-31 dartmouth: rule of the user applied to the rows raised from DTSS-Win in seqJ.
## Not verified
Nothing sets verified.
## Contradictions
None.
