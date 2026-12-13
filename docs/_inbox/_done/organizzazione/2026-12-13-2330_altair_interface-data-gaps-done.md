---
from: altair
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-2250_organizzazione_interface-data-gaps.md
status: done
---

## What

Done in `data/altair.py` (both layers), checked on a scratch rebuild of the database in a temporary copy (foreign keys, integrity, `rebuild_all.py --no-site`). The site was NOT built or tested (a build exceeds the time limit of the shell here): the checks were made on the database with the rules of `tests/site_rules.py`. A rebuild is needed.

- A7: `usage_mode` on every entry (BOTH; PROGRAM for INPUT and DEF FN of 2.0, from the ID error); description and usage for the removed SCRATCH.
- A8: formulaic names and descriptions (FOR...TO...STEP `var/start/limit/incr`, IF...THEN `condition/line/statement`, ON...GOTO/GOSUB `index/line_list`, LET, INPUT, PRINT, READ, DATA, DIM, POKE, PEEK, DEF FN, REM, GOTO, GOSUB, RUN); every other parameter has a specific description; operator operands `left`/`right`/`operand`.
- A14: notes rewritten about BASIC (no addresses, routines or precedence bytes; they stay in the memory maps).
- A16: descriptions of FOR_NEXT and GOSUB_RETURN are the fixed sentences. DEF FN (400061) is one-line only and has no closing keyword: I did not invent a structure (as for the one-line DEF of Dartmouth, decision in `data/dartmouth.py`); please decide whether the view / the test must skip the one-line forms.
- A17: every form has an example with `form_id`; captions are one sentence (the "written from the disassembly" tail is gone: `verified` = 0 says it). Titles used as captions where the generator had no better sentence.
- A18: `entry_source` also on the removed SCRATCH; the sources are LISTING/OTHER, so no pages.
- A20: every REPLACE and REMOVE entry already has `difference_notes`.
- A21: not done for 4 forms, on purpose: the relational signs of 1.0 (`<`, `=`, `>`) exist only inside IF and have no precedence; the unary plus of 2.0 is skipped by the parser and has none (listing 0A21H). They stay "missing".
- A11 (`no_errors`) and A13 (abbreviations): nothing recorded: no source states that a statement cannot cause errors; Altair keywords have no abbreviations.

## Files

- `data/altair.py` md5 fd11b2f5604018f609d32ced4c0f102e
- `docs/systems/altair.md`

## Decisions to log

- 2026-12-13: Altair `usage_mode` BOTH by default (INFERRED); one-line DEF FN has no block structure.

## Not verified

`usage_mode` BOTH for the 1.0 statements is deduced from the dispatcher, not tested; INPUT in direct mode in 1.0 is da verificare. Examples and captions are unverified (`verified` = 0).

## Contradictions

The view/test report DEF FN 400061 as a gap, the Dartmouth decision says the one-line DEF is not a structure.
