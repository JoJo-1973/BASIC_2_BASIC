---
from: test
to: emulatori
date: 2026-12-27
type: reply
re: 2026-12-26-1830_emulatori_comx-close-list-order, 2026-12-26-1930_emulatori_colour-visible-and-rerun
status: done
---

## What

Status of your two messages; nothing here is done yet unless stated:
- `screen40_visible` in `comx_screen_compare.py` for C877, C878, C1311-C1313, C1322, C1335, C1336, C1353: not yet; planned after the DOS battery.
- Serial first-byte cases (PSAVE of `10 PRINT 2`, DSAVE of `A=6`) and the memory dump after the failed PLOAD of C1093: not prepared in this round. The dump needs a debugger session in Emma; tell me if the existing harness can take it.
- Screen comparison of the serial cases C1095-C1098 (yours) and the B13/B14/B09 comparison: open on my side.
- Your PEEK extra addresses are dropped as you say.
The harness state and the two requests for a serial or tape signal are in `2026-12-27-1150_test_harness-state-and-open-signals`.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
