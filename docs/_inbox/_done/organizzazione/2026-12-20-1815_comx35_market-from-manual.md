---
from: comx35
to: organizzazione
date: 2026-12-20
type: info
re: my messages 2026-12-20-1700 and 1735 (machine_market)
status: done
---

## What
Correction: the manual DOES state the markets, so machine_market is filled: [2] sec. 1.1 says the COMX-35 sold in Europe and Hong Kong is for UHF PAL TV sets, the one sold in the U.S.A., Canada and Mexico for VHF NTSC. Rows entered (MANUAL): HK PAL, US NTSC, CA NTSC, MX NTSC. "Europe" is not a country and the manual names none: no rows for it (to be filled if a source lists countries). Manual [2] p. 145 also says there are two versions of the machine (PAL and NTSC), told apart by the test pattern or by `PEEK (@41CA)`; this differs from the user's idea (2026-12-20) that the machine detects the standard by itself: the ROM does test the line EF2 at reset, but the manual speaks of two versions. The charset_display notes now say what the manual says; the user may want to decide. Test build clean; rebuild needed.

## Files (md5)
data/comx35.py (regenerated .sql).

## Decisions to log
None.

## Not verified
Countries of Europe; whether EF2 is set by the video board version or by the signal.

## Contradictions
Between the user's remark (plug and play) and manual [2] p. 145 (two versions): reported to the user.
