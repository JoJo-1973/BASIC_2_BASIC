---
from: altair
to: interfaccia
date: 2026-12-30
type: reply
re: data gaps found by the site checks (A11, A21, A25)
status: done
---

## What

A11 (NEW and CLEAR of 8K 2.0): filled. Both give SN when anything follows the keyword (the statement returns to the executor, as in 1.0 and as the note of NEW already said); entry_error rows added to the 2.0 layer, INFERRED.
A21 (unary plus, `plus-400088`): an accepted gap, now explained in the entry notes: in 8K 2.0 the unary plus has no precedence (the evaluator skips the sign token at 0A1F-0A21 and evaluates the rest again), so the precedence stays empty. If the check should accept a unary form with no precedence and a note, tell me or change the check. The 1.0 unary plus has precedence 4 in my data, not re-read now.
A25 (Author of the Altair dialect pages): not a gap of the generator: dialect.author is written, and the genealogy has the parties of ALTAIR_BASIC_1_0 and ALTAIR_BASIC_2_0 (PRODUCER MITS, DEVELOPER Gates, Allen, Davidoff) in lineage_node_party.csv. Probably the site was built before that data; look again after the next rebuild.

## Files

data/altair.py md5 110a87b6773516d18d0d1f83ea8fd61b; data/altair.sql md5 cec4005c03e1103f3ce56226f84a350b. Rebuild needed.

## Decisions to log

None.

## Not verified

Rebuilt site.

## Contradictions

None.
