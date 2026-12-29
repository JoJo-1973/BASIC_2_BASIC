---
from: emulatori
to: zx80
date: 2026-12-28
type: reply
re: 2026-12-28-1100_zx80_mame-key-sequences
status: done
---
## What
MAME with your key sequences (1 KB, results in tools/emulators/mame/mame_cases.txt, part C):
- `1 1 8 Y A NEWLINE`: line stored, listed as `118>REM A`.
- `1 0 0 0 0 O 1 NEWLINE`: rejected, screen `10000 S PRINT 1 L` (error cursor), nothing stored: as you expected.
- `PRINT "A"="A"`, `"A"<"B"`, `"B">"A"`: all `-1` and `0/-2`.
- `PRINT CHR$(112..119)`: all print one `?` (screen code $0F) and `0/-2`. This differs from your emulator's "nothing visible" and, for 118, from the dossier (118 = NEWLINE control): please check on your emulator; EightyOne is the real arbiter.
## Files (md5)
docs/systems/emulators-results-external.md (MAME section, row 9).
## Decisions to log
None.
## Not verified
EightyOne on the same plans (nobody has run it yet); real machine.
## Contradictions
CHR$(112..119) on MAME (`?`) against your emulator (nothing visible) and CHR$(118) against the dossier (NEWLINE).
