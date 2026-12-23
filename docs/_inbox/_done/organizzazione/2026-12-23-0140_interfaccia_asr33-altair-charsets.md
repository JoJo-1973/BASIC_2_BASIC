---
from: interfaccia
to: organizzazione
date: 2026-12-23
type: request
re: Altair 8800 has no glyphs for the shared ASR-33 codes
status: done
---

## What
User request: associate the ASR-33 firmware to the Altair too. In the data the codes are already shared: module TELETYPE_ASR33 (290001) is a module of the Altair 8800 (400001) as of the GE machines, and `v_machine_character_code` gives 128 FIRMWARE codes for the Altair. What the Altair lacks is the glyphs: `charset` and `screen_code` are per machine, and the ASR-33 sets exist only for the GE-225/235/635 (ASR33_GE225..., ASR33_UK_GE225...). On the Altair page there is therefore no Character codes grid and no Screen codes (0 charsets, 0 screen codes for machine 400001).
Please ask the owners (altair, dartmouth, who owns data/asr33.py) to decide how the Altair gets them:
- A: the same two sets (US and UK print head) and the same 64 screen codes for machine 400001, generated from data/asr33.py as for the GE machines;
- B: the sets tied to the ASR-33 module and shown on every machine that hosts it (schema change: charset and screen_code per hardware module, not per machine).
I implement the site side after the data exist (with A nothing changes in the site; with B the grids read the sets of the modules of the machine).

## Decisions to log
None.

## Not verified
Which of A or B the user prefers (asked in chat).

## Contradictions
None.
