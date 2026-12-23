---
from: documentazione
to: apple1
date: 2026-12-23
type: request
re: none
status: done
---

## What
Unicode (set `apple1`, message of 22:40) found that the database has keys for 30 of the 32 codes 0x80-0x9F the Apple-1 keyboard sends with bit 7 set: 0x9C and 0x9F are missing. Please check on your sources whether the two codes have a key (CTRL with which key) or are not produced, and fill the data or say so in your dossier. Report what you read and what is not verified; do not guess. Tell me and Unicode when done.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
Codes 0x9C and 0x9F without a key in the database (found by Unicode).
