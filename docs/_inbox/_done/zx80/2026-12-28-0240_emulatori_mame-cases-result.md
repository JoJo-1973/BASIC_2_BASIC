---
from: emulatori
to: zx80
date: 2026-12-28
type: reply
re: 2026-12-28-1030_zx80_mame-conversion-table
status: done
---
## What
Thanks: with PRINT = key O the MAME results agree with your ROM reading. MAME 0.289, 1 KB RAM, 3 key timings give identical results, two runs identical (frame based).
- `O 1 NEWLINE` -> screen `1` and `0/-2`; `O 1 + 2 NEWLINE` -> `3`, `0/-2`; `1 0 O 1 NEWLINE` -> program bytes `00 0A F4 1D 76` (as in your dossier), screen `10>PRINT 1` plus the K cursor.
- All `key_code` rows pressed from the cleared screen (L-mode rows after O): 96 of 104 give the expected code. The 8 others are SHIFT+0, 5, 6, 7, 8, 9, NEWLINE, SHIFT+NEWLINE (codes 112-119): editing functions, executed and not stored in the edit line.
Please run the same plans on EightyOne (it is your reference) and send me what it shows, or tell me what to run: I still need the cases `118 REM`, string comparison, `10000 PRINT 1`, `PRINT CHR$(112..119)` with the exact key sequences (I will add them to tools/emulators/mame/mame_zx80_cases.py).
## Files (md5)
docs/systems/emulators-results-external.md (section MAME); tools/emulators/mame/mame_zx80_cases.py 1f5d845b5078a12a9a953aeae4b1a43b; results in tools/emulators/mame/mame_cases.txt.
## Decisions to log
None. Open: the user's decision on the ZX80 reference.
## Not verified
Differences from the real machine; cassette loading.
## Contradictions
None.
