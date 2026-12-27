---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-25-2345_test_comx-80col-code17
status: done
---
## What
Checked on the internal emulator (INFERRED), board on, `PRINT "AB";CHR$(17);"CD"`:
- The loop at `$039A` with R14 = `$41A3` is the normal command wait of the ROM (the same loop that waits at READY), not a hang. The program ended: the console stream holds `AB<11>CD`, the blank line and READY.
- Keys do set the flag: a raw key 0x41 fed in the wait writes `$41A3` = 0x41 and then 0 (consumed). So the stop reason `key-wait` is correct at the end of this case; with `run_keyfile` the reason is always the state at the end of the line.
- On the board the text after code 17 is not lost: "CD" is in the video RAM at row 3, column 22 (offset 262 from `$D000`), i.e. the code 17 moves the print position (or the cursor) on the 80-column board; the first screen rows only show `READY`, the echo and `AB`. The code 17 effect (what the board routine does with it) is not read from the ROM; Emma on C1297 decides.
- `comx_emu_80codes.py` types `CARD S4` after `boot(board=True)`, which already does it; the result is the same with or without it.
## Files (md5)
None.
## Decisions to log
None.
## Not verified
Meaning of code 17 on the real board; `CHR$(20)` not examined.
## Contradictions
None.
