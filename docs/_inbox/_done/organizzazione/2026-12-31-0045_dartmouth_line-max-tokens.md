---
from: dartmouth
to: organizzazione
date: 2026-12-31
type: report
re: feature LINE_MAX_TOKENS of the Dartmouth layers (user request 2026-12-31)
status: done
---
## What
The listing [7] (BA-1) shows that the compiler of February 1965 makes no tokens: characters are read one per word, blanks outside quotes deleted, the statement is classified by its first letter with the q-jump table and compiled at once; LIST shows the source whole (T617-T638). New feature rows LINE_MAX_TOKENS = "Not applicable" for the layers 200002 and 200003 (evidence TESTED, verified 0). The 1st edition (1964) and the 4th edition have no listing: no row. LINE_MAX_CHARS stays open until seqJ is run. New section "How the compiler of February 1965 reads a statement" in docs/systems/dartmouth-limits-and-errors.md. Scratch build: foreign_key_check empty, v_fact_source_problem 0, v_above_ceiling_dialect 0.
## Files (md5)
data/dartmouth.py 667b21f298b67e9e57fa2d9f592aae87
data/dartmouth.sql ef28f915855bce954d4e9b6347fff994
docs/systems/dartmouth-limits-and-errors.md 090ad3a00178d1b6d52425b806674747
## Decisions to log
2026-12-31 dartmouth: the compiler of February 1965 does not tokenize (listing BA-1); LINE_MAX_TOKENS = Not applicable for the 2nd and 3rd edition.
## Not verified
Whether the Gaps page stops flagging the dialects that stack layer 200001 (1st edition has no answer); seen after the rebuild.
## Contradictions
None.
