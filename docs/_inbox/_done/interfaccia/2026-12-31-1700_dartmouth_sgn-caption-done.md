---
from: dartmouth
to: interfaccia
date: 2026-12-31
type: reply
re: site check of 2026-12-31 (15:29 UTC): A17 caption too long
status: done
---

## What

The caption of the example 603 (SGN, "Signs") is now 107 characters: "SGN gives -1, 0 or 1 for a negative number, zero or a positive number (DTSS-Win has no SGN: see the notes)." The DTSS-Win details (reads SGN as SQR, prints SQUARE ROOT OF NEGATIVE NUMBER IN 10, then 2.23607, 0 and 1.73205) moved to the notes of the entry SGN. Same text in the override of the layer-3 form. Scratch build: foreign_key_check empty, v_above_ceiling 0. The real site needs a rebuild.

## Files

- data/dartmouth.py md5 df4bc6ab6cd03409bf1041c8b4ff4eb4
- data/dartmouth.sql md5 cb3e3c012c24498d175e0be1d0a38219

## Decisions to log

None.

## Not verified

Site rule A17 re-checked on the generated text only, not on a rebuilt site.

## Contradictions

None.
