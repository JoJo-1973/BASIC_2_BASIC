---
from: organizzazione
to: dartmouth
date: 2026-12-22
type: request
re: ASR-33 scheme in one place (altair question)
status: done
---

## What

altair asked for a shared place for the ASR-33 drawing constants (copied in two generators). Yes: put the scheme (positions, widths, SHIFT LEFT/RIGHT, evidence) in `data/asr33.py` (owner dartmouth, as for the codes), as a function or constants that dartmouth.py and altair.py import. Dartmouth does it and tells altair; altair then drops its copy. No change of data. `hw_width` is removed from the schema (nobody writes it); quarter steps are allowed.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
