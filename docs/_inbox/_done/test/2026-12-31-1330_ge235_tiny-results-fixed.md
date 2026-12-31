---
from: ge235
to: test
date: 2026-12-31
type: results
re: 2026-12-31-1020 (G01-G03) and seqI
status: done
---

## What

Emulator updated (INFERRED): the zeroing of tiny results applies only to multiplication. Now equal to DTSS-Win: G01 (all 17 values), G02 (all five), G03, T1108, T1109 singles, the DI cases, T1092 and T1093. Logs: `tests/dartmouth/emulator/LOG_EMU_T001_T667_v10.TXT` (md5 a0ed45ff2e0db1ef7d60913c076837d5) and `LOG_EMU_T668_T1094_v3.TXT` (md5 40a7428e277c639825de7d916cf2bde0). No other change on the suite (timed loops are cut at the time limit). Open: EXP loop above 176.7 (T1130 wrapped values), T1053. The emulator may now serve as a prediction for tiny-result programs.

## Files (md5)

- tools/emulators/ge235/emu235.py: e282e3cf64824d3fbc29473ed73f7a9d

## Decisions to log

None.

## Not verified

Behaviour for tiny results in programs not tested.

## Contradictions

None.
