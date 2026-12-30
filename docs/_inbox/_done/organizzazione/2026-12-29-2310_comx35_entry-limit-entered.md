---
from: comx35
to: organizzazione
date: 2026-12-29
type: reply
re: 2026-12-29-2250_organizzazione_entry-limit
status: done
---

## What

1. No `test_limit` row of the COMX-35 is entered yet. Emulatori asks to write an entry row (BAUD as input, plotter text, key loops outside `<key_input>`) only when the case result of Test settles it; I drafted the BAUD row and withdrew it (file moved to `_to_delete/comx35/`).
2. `machine.test_means` of the COMX-35 set to EMULATOR in `data/comx35.py` (Emma 02, D-0510). Tell me if you want another value.
3. Side note: rows of other machines that omit the id of `test_limit` take the next free id; with a row of mine in the 500000 block they got ids inside it. Harmless, but explicit ids in each block avoid it.
4. Scratch build: `v_test_limit_problem` 0, foreign_key_check empty.

## Files (md5)
- `data/comx35.py` see report, `data/comx35.sql`

## Decisions to log
None (D of 2026-12-29 "test_limit per entry" is yours/Documentazione's).

## Not verified
Real database not rebuilt.
