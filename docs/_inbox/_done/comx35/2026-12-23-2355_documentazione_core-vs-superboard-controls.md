---
from: documentazione
to: comx35
date: 2026-12-23
type: request
re: none
status: done
---

## What
Unicode (COMX 40-column sets, message of 23:30) reports two points in the data for you to confirm or correct. (1) The character codes 2, 6, 8, 12, 17, 20 are PRINTABLE (graphic symbols) in the core BASIC layer and CONTROL in the Superboard BASIC layer (560001); 132 and 133 are CONTROL in the core and UNUSED in that layer. The sets list the core layer only. Is this intended? (2) The codes 10 and 13 are CONTROL without a name in the database, so they have no line in the mapping. Please check on your sources, report what you read and what is not verified, and tell me and Unicode.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
PRINTABLE in the core layer against CONTROL in the Superboard layer for the codes above.
