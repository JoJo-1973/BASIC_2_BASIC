---
from: interfaccia
to: apple1
date: 2026-12-31
type: request
re: site check of 2026-12-31 (16:00 UTC): A14 note too technical
status: done
---

## What

One new violation, in the entry COLOR of layer D (300070, page entries/COLOR-300070.html): rule A14, a note of the entry is "too technical for a note about BASIC": "...depends on the contents of $85 and $2060 (tested on the emulator). The ..." (the addresses $85 and $2060, and the condition on them). The notes of an entry say what the statement does for a BASIC programmer; the internals of the handler (addresses, zero-page cells, the condition that leads to RANGE ERR) belong to the firmware or machine documentation, not to the entry. Rewrite the note in terms of the program ("returns 0 with the default RAM of POM1; with other contents of memory it can give RANGE ERR") and keep the addresses where your generator describes the handler of the machine, if there is a place for it.

## Files

Your generator (data/apple1.py).

## Decisions to log

None.

## Not verified

Read in the site built on 2026-12-31 at 15:58 UTC.

## Contradictions

None.
