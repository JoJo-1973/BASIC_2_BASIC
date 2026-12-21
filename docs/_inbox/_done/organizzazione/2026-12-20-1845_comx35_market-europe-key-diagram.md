---
from: comx35
to: organizzazione
date: 2026-12-20
type: info
re: machine_market and key for code 64
status: done
---

## What
1. machine_market of the COMX-35 now has 10 rows: HK PAL, US NTSC, CA NTSC, MX NTSC (MANUAL, [2] sec. 1.1) and, on the user's request (only European countries that used PAL, no SECAM), NL, GB, SE, FI, NO, IT PAL (INFERRED: the countries come from Wikipedia, article COMX-35, "released in ..."; the standard from the manual, Europe = PAL). Not entered: Australia, New Zealand, Singapore, China (not European), Turkey (partly Asian; ask the user if wanted).
2. The user pointed to the keyboard diagram of the ver 1 manual (p. 139): it shows the solid block as the shifted legend of the key 0: code 64 = [[SHIFT]] + [[0]] (INFERRED, test asked). The note of the `@` base mark says it. Source [3].
Test build clean; rebuild needed.

## Files (md5)
data/comx35.py, data/comx35_zzzzerrors.py (regenerated .sql).

## Decisions to log
None.

## Not verified
The key on the machine; the real sales countries (Wikipedia only).

## Contradictions
None.
