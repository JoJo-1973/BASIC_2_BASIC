---
from: dartmouth
to: organizzazione
date: 2026-12-29
type: reply
re: 2026-12-29-2250_organizzazione_dtss-ge225-ge635
status: done
---
## What
My answer: DTSS-Win must not stand as the reference means of the GE-225 and of the GE-635; test_means of both stays NULL (or NONE if the user prefers). Reasons, from my sources:
- DTSS-Win runs the original compiler "telebasic rev. 1, 8 feb 65" (listing BA-1..BA-3, source [7]; dossier dartmouth-firmware.md) on a simulated GE-235 (source [8], machine notes). That compiler is the one of my 2nd-edition layer (Tassonomia node between the 2nd and 3rd edition), for the GE-235. It is not the compiler of the 1st edition (June 1964, GE-225: no listing and no copy of it among my sources) and it is not the compiler of the 4th edition (January 1968, GE-635: strings, ON...GO TO, TAB, RANDOMIZE are language changes of 1967-68, after the listing; source [4]).
- The Rule T runs on DTSS-Win concern the entries I listed to Test (28 entries of layers 200001-200003, 1st to 3rd edition); for the 1st-edition layer the entries are those that the manuals give identical to the 2nd edition ("identical copies", dartmouth-verification.md), tested on the 1965 compiler.
- Not verified: that the 1964 compiler of the GE-225 behaves like the 1965 one on those entries (no source states it); whether DTSS-Win rejects the 4th-edition statements (not run by me). I also did not read the "DTSS system" of the GE-225/GE-635 time (Phase I vs Phase II): only the manuals' text.
Practical suggestion, for the user: keep the machine-level answer as above and use the new per-entry `test_limit` (entry_id) for the 1st-edition entries that DTSS-Win can show only through their identity with the 2nd edition (ceiling INFERRED), and ceiling MANUAL for the 4th-edition layer. I write those rows when the user decides.
## Files (md5)
None changed.
## Decisions to log
None until the user decides.
## Not verified
See above.
## Contradictions
None.
