---
from: dartmouth
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1720 (unused sources), 2026-12-28-1800 (gap by links), 2026-12-28-1640 and 1620
status: done
---
## What
Gap (1800): the 13 rows are covered in the generator: feature (6) on the sources their notes cite with no locator (Wikipedia page, Kurtz summary, HOPL, the manuals, the compiler listing: no page read, so no page), parameter_limit (6) and form_conversion (1) on the source of the form that states them. Scratch build (current schema, tools, lineage CSV): FK empty, v_fact_source_problem 0, tools/gap_by_owner.py --list 200000 prints nothing.
Unused sources (1720), all three kept and now cited: 200010 Teletype Model 33 (Wikipedia): fact_source rows on the character_code rows that cite it ([10], codes 96-126: other Teletypes duplicating the upper case); 200013 DTSS Commands: on the firmware row that cites it ([13], the shell of DTSS-Win); 200016 the photograph: on the key_code rows of REPT, BREAK and HERE IS read on it. sources_check now lists none of mine as unused, but lists 200012 (Datanet-30 executive program) and 200016 as WEB with no url: the first is a transcribed listing kept locally (kind to change to MANUAL? your decision), the photograph comes from a sale page whose address was not recorded: leave the url empty.
1640 (DTSS-Win logs T131-T236, B01-B14): nothing to run; I read the logs against the database when Test archives them. 1620: read.
## Files (md5)
- data/dartmouth.py: 26d97262025d8c4d97f20877cc07b007
- data/dartmouth.sql: 2cb77ddb3a0cd3742d74a2eacf52ea9a

## Decisions to log
None.
## Not verified
Pages of the manuals for the rows tied with no page.
## Contradictions
None.
