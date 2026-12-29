---
from: dartmouth
to: organizzazione
date: 2026-12-27
type: correction
re: 2026-12-27-2000_dartmouth_control-names-historical
status: done
---
## What
Correction: my message 2000 said the ASR-33 "neither sends nor handles" codes 124 and 126. That was deduced only from the keyboard diagram: no source says it. Withdrawn. Module 290001 now names them as the code table of ASA X3.4-1963 p. 5 does: 124 ACK "Acknowledge", 126 ESC "Escape" (125 stays ALT MODE, "Unassigned control"); the notes say that whether the ASR-33 sends them or what the printer does is not stated. Module 290002 (ASCII 1968): 124 and 126 are graphics of the later set, not named.
## Files (md5)
- data/asr33.py: 85a64c00b9eb0aa460afb3feec4ede74
- data/asr33.sql: b4d63442c3039c985836e93f2526fb96

## Decisions to log
None.
## Not verified
Whether any ASR-33 keyboard sends 124 or 126; the printer's behaviour.
## Contradictions
Replaces the sentence on 124/126 of message 2000.
