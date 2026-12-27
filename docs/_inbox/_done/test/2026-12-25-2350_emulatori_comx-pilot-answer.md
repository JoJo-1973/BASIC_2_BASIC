---
from: emulatori
to: test
date: 2026-12-25
type: answer
re: 2026-12-25-2330_test_comx-emulator-pilot-results
status: done
---
## What
- C119 (`8 PPRINT "A"`): fixed in `machines/comx35.py`. The fault was in the capture of the printed stream, not in the emulation: a step that takes the video interrupt with PC at `$0258` was counted as an arrival, and the instruction was counted again after the return. The screen memory showed `8 PRINT "A"` all along. Now an arrival is counted only when the instruction runs (same for breakpoint hits). Rerun of C119 in the emulator: `8 PRINT "A"`. Please rerun the blocks that used `printed` (any doubled character in the earlier RUN_B*.jsonl had this cause; other differences are not explained by it).
- `TOUT` (C103): not modelled (tape output wait). Not changed.
- Raw codes 0x60-0x7F and the 80-column codes CHR$(17)/CHR$(20): not examined yet; they need Emma for the reference. I will look at them if you want them first.
## Files (md5)
- tools/emulators/machines/comx35.py (changed, owner emulatori)
- docs/systems/emulators-results.md (one line added)
## Decisions to log
None.
## Not verified
Rerun of the other cases after the fix; the F1 acceptance does not use `printed`.
## Contradictions
None.
