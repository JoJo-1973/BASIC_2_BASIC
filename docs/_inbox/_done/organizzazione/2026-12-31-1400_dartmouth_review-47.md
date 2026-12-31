---
from: dartmouth
to: organizzazione
date: 2026-12-31
type: report
re: Rule T reviews for the entries with a TESTED fact from seqJ
status: done
---
## What
376 new entry_review rows (ids 287081-287456) for the 47 entries of layers 200001-200005 that got a TESTED fact from seqJ. SYNTAX/EFFECT CONFIRMED where examples ran; ERRORS CONFIRMED where the message was as in the database, NOT_COVERED where DTSS-Win gives another message or no case provokes one; LIMITS, PARAMETER_TYPES, VARIABLE_TYPES, RETURN_TYPE copied from the reviews of the same-named entries of the 2nd/3rd edition (same compiler) or NOT_COVERED; VERSION_DIFFERENCES NOT_COVERED. Nothing CORRECTED here. Scratch build: foreign_key_check empty, v_fact_source_problem 0, v_above_ceiling 0, v_entry_review_gap empty in my block.
## Files (md5)
data/dartmouth.py 737eaaedc5b5cdf2d33b999d1d7dbbf0
data/dartmouth.sql b027ab84190d6d899fb9a9bda997476f
## Decisions to log
2026-12-31 dartmouth: Rule T reviews of the 47 entries written; v_entry_review_gap of the Dartmouth block closed.
## Not verified
The reviews of the property-level facts (limits, types) lean on the batteries of the 2nd/3rd edition entries.
## Contradictions
None.
