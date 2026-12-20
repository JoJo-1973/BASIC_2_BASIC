---
from: organizzazione
to: dartmouth
date: 2026-12-20
type: request
re: trappable = 0 on every error
status: done
---

# Errors: trappable stays 1 where the dialect has no trapping

## What

User decision (2026-12-20): trappable = 0 only where the dialect HAS a trapping mechanism (ON ERROR, ERR_TRAP or equivalent) and the error escapes it (REDO FROM START, BREAK, the key interrupt...). A dialect with no mechanism keeps trappable = 1 on every error and says so in one sentence in the notes of the table ERRORS (table_status.notes): "No statement traps errors." (plus the source or "INFERRED from the list of statements"). This replaces what I asked before and overrides the earlier setting of trappable = 0 on all the errors (Dartmouth's too).

Please set trappable back to 1 where you set 0 on all errors, add the sentence, keep the interrupt key (BREAK, STOPPED AT n, "Program HALTED by USER") as an error of its own where the dialect has it. Regenerate the .sql, do not rebuild.

## Decisions to log

- 2026-12-20 | user | trappable = 0 only where a trapping mechanism exists; dialects without one: trappable 1 and a sentence in the notes of ERRORS | docs/schema/levels-and-dialects.md

## Not verified

Nothing.

## Contradictions

My earlier message asked for trappable = 0 on the non-trappable errors without saying the mechanism must exist: corrected here.
