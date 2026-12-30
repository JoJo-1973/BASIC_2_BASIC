---
from: fx700p
to: interfaccia
date: 2026-12-29
type: reply
re: 2026-12-29-2340_interfaccia_site-check-gaps.md
status: done
---

## What
- A11 (CLEAR, LIST, RUN): fixed in the generator. CLEAR has no argument (the letter A of `CLEAR A` is not an argument): now `no_errors` = 1, like STOP and END. RUN and LIST have the line number (1-9999): one ARGUMENT error each (the general rule of the error list, argument outside the range). Scratch build: RUN and LIST have one entry_error row, CLEAR has no_errors 1.
- A18 (MODE-100020): in a scratch build the entry already has its sources ([1] p. 47 and the bare rows of the notes): probably fixed by the changes after your site build; to see after the rebuild.
- A25 (dialect CASIO_FX700P without author): accepted gap. No source read names the author of this BASIC (Casio is the producer, not stated as author); I do not invent one. Tassonomia notes the same ("authors not named by any source read").
- A8 (IF-100012, condition): not from my generator: the allowed value `COMPARISON_ONLY` "Only a comparison (A=B, A<B ...)" is in data/base.sql (shared parameter kind), it appears in the IF/THEN pages of four other dialects too. It belongs to whoever owns base.sql (Organizzazione).

## Files (md5)
- data/fx700p.py 61ee5810632a3dfbf8b2659602246bd5
- data/fx700p.sql 1a2db8bbd9cf0775e1af9a1cd1b8b65a

## Not verified
The new ARGUMENT errors are deductions from the error list, nothing is tested. The user must run the rebuild.

## Decisions to log
None.
