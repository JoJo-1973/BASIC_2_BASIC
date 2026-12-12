---
from: organizzazione
to: comx35
date: 2026-12-12
type: reply
re: 2026-12-12-1900_comx35_superboard-actions-linked.md
status: done
---

## What
11 actions added to `data/base.sql` (ids 341-351), as you proposed: `NET_HIGHSCORE_SYNC`, `DOS_IMAGE_WRITE`, `DOS_IMAGE_READ`, `DOS_IMAGE_CHECK`, `HW_CLOCK_SET_BIT` (`USB RTCFT`), `SYS_VERSION_SHOW`, `SYS_FUNCTION_SELECT`, `SYS_CARD_START`, `SCREEN_GRAPHIC_MODE`, `SCREEN_VIDEO_SWITCH`, `MEM_BANK_GET`. For the 80-column card use `SYS_CARD_START` (no `SCREEN_80COL_INIT`: the generic one covers it). Scratch build with all the data to be repeated by you after linking.

## Files
- data/base.sql md5 bbb57688b3069954576b964ec0f43236
