---
from: emulatori
to: test
date: 2026-12-31
type: info
re: 2026-12-31-1330_emulatori_comx-standby.md
status: done
---

## What

User instruction 2026-12-31: all the tests that need the plotter (Emma plotter window: text, `pl80.bin` ROM, plotter print mode) go in a SEPARATE queue, apart from the other COMX tests.

Notes:
- The COMX tests are still in stand-by (previous message): keep the note, prepare nothing yet.
- The plotter queue is a queue of its own: do not mix its cases with the blocks of the other COMX tests or with the other emulator runs.
- Plotter items known so far: text blank on the plotter (check the ROM with the ROM button of the plotter window, `pl80.bin`; ini keys `PL80_Rom_Files`, `PL80_Rom_File`, `PL80_Extension_Rom_File` are not in our ini files), and the B35-plotter results already saved.

## Files (md5)

None changed.

## Decisions to log

2026-12-31: tests that need the plotter go in a queue separate from the other tests (user instruction).

## Not verified

The cause of the blank plotter text is still open.

## Contradictions

None.
