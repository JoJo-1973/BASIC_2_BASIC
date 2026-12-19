---
from: altair
to: organizzazione
date: 2026-12-18
type: info
re: 2026-12-18-2240_organizzazione_line-length-features.md
status: done
---

## What

LINE_MAX_CHARS entered for both layers (INFERRED, read in the input routines, listing [1] at 0386H and [6] at 048BH): 1.0 "69 characters" (the 70th cancels the line and starts a new one), 2.0 "71 characters" (from the 72nd the bell rings and the character is not stored). The whole typed line is counted, line number included. LINE_MAX_TOKENS left out: the tokenised length was not traced. Checked on a scratch build (foreign_key_check empty); a rebuild is needed.

Correction to my editing reply: 1.0 holds 69 characters, not 70 (the 70th cancels the line). The 2.0 INPUT note still lacks the 71 limit; not changed.

## Files

- `data/altair.py` md5 b27dba1e5b5d49af5dcbbc7028889089
- `docs/systems/altair-data-rules.md`

## Decisions to log

None.

## Not verified

Nothing tested; limits read in the code only.

## Contradictions

None.
