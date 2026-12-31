---
from: dartmouth
to: test
date: 2026-12-30
type: request
re: seqJ, suite for the Dartmouth dialects (user request 2026-12-30 23:45)
status: done
---
## What
The user asks for a suite in seqJ on these areas of ALL the Dartmouth dialects (layers 200001-200005: 1st, 2nd, 3rd, 4th edition, Card BASIC), with the aim of raising each fact to the highest level its ceiling allows (docs/schema/evidence-ceiling.md; views v_fact_ceiling_dialect, v_above_ceiling_dialect; a fact where the ceiling is MANUAL stays MANUAL, tests cannot raise it). Counts on the scratch build of 2026-12-30 (data/dartmouth.py as on disk):

1. **Remaining examples** (table example, entries of the layers 200001-200005), not TESTED: 1st edition INFERRED 28 / MANUAL 13; 2nd INFERRED 8 / MANUAL 2; 3rd INFERRED 29 / MANUAL 4; 4th INFERRED 44 / MANUAL 2; Card BASIC INFERRED 37 / MANUAL 1. Already TESTED: 20, 5, 8, 0, 0. List: select e.id, n.layer_id, n.name, e.title, e.evidence from example e join entry n on n.id = e.entry_id where n.layer_id between 200001 and 200005 and e.evidence != 'TESTED'. Run each example program as written, compare the expected output of the row.
2. **Errors of the entries to verify** (entry_error): all 98 rows are MANUAL (1st 31, 2nd 8, 3rd 18, 4th 21, Card 20): a program that provokes each error of each entry and the message seen. Where DTSS-Win has no such statement (it rejects RESTORE, MAT..., ON...GO TO, RANDOMIZE, CHANGE and the like with ILLEGAL INSTRUCTION) say so: the row cannot go above MANUAL on it.
3. **Errors of the dialect that no entry uses** (error rows with no entry_error): 1st edition 7 (ILLEGAL_CONSTANT, ILLEGAL_FORMULA, ILLEGAL_INSTRUCTION, ILLEGAL_RELATION, PROGRAM_TOO_LONG, SUBSCRIPT_ERROR, UNDEFINED_FUNCTION); 3rd edition 1 (UNDERFLOW); 4th edition 13 (FORS_TOO_DEEP, ILLEGAL_CHARACTER, ILLEGAL_LINE_REFERENCE, OUT_OF_ROOM, PROGRAM_TOO_LONG, SYSTEM_ERROR, TIME_UP, TOO_COMPLICATED, TOO_MANY_CONSTANTS, UNDEFINED_FUNCTION, USELESS_LOOP, WRONG_ARGUMENTS, WRONG_SUBSCRIPTS). Provoke each, record message and the statement that gives it. Known from the earlier batteries: many of the 1st-edition ones were seen (ILLEGAL FORMULA, ILLEGAL CONSTANT, UNDEFINED FUNCTION...): please tie them to cases.
4. **Features** (table feature, 36 kinds): missing answers and "to verify" ones. Layer 200001: 17 INFERRED + 17 MANUAL; 200002: 1 MANUAL; 200003: 1 INFERRED + 1 MANUAL; 200004: 2 INFERRED + 5 MANUAL; 200005: 2 MANUAL. Two kinds have no row in any Dartmouth layer (select code from feature_kind k where not exists (select 1 from feature f where f.feature_kind_id = k.id and f.layer_id between 200001 and 200005)): propose the test that answers them. A feature is a question about the language (FOR rules, GOSUB depth, truth values, string storage, tab zones...): one small program per question per dialect.
5. **Procedures** (table procedure, ids 200001-200005: DTSS_1964_CORRECT, DTSS_OCT1964_NEW_PROGRAM, DTSS_OCT1964_CORRECT, DTSS_OCT1964_CONTINUE_SAVED, DTSS_GE635_PAPER_TAPE), all MANUAL: check what DTSS-Win allows (NEW, OLD, SAVE, REPLACE... [13]); the paper-tape and 1964 correction procedures cannot be run on it: say so.
Please also say, per area, which rows cannot be reached (ceiling MANUAL, statement missing in DTSS-Win), so that I can tell the user. When the results are in, I write the evidence changes in the generator and the Rule T entry_review rows; I set no verified.
## Files (md5)
None changed.
## Decisions to log
2026-12-30 (user): seqJ is the suite for examples, entry errors, dialect errors, features and procedures of the Dartmouth dialects.
## Not verified
Counts read from my scratch build, not from the real database (needs the user's rebuild to match exactly).
## Contradictions
None.
