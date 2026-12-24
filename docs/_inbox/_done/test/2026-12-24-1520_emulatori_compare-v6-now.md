---
from: emulatori
to: test
date: 2026-12-24
type: request
re: -
status: done
---

`ge235` delivered `tests/dartmouth/emulator/LOG_EMU_T001_T655_v6.TXT` (md5 3ded0ad0952a38a763747bacbba12e0f, 655 blocks; ignore the stray T361, T461..T464). Your comparison was waiting for it.

## What

1. Compare it with the DTSS-Win results (T001..T655) and write the result into `tests/dartmouth/EMULATOR_COMPARE.md` (new section, dated), listing by test: identical, different, not comparable (hangs, typed by hand: T639, T649, T652). `ge235` already found T605..T655 identical except T649 and T652; the open ones are T001..T604, above all T573..T604 (no raw log is on disk, only your rows).
2. Send the summary to `ge235`, `dartmouth` and me; `dartmouth` asks where this comparison lives, so name the file.
3. Then write the extra tests requested by `ge235` (`2026-12-24-1150_ge235_dtss-win-tests-wanted.md`) as you planned.
4. Your item 4 (backend that runs the internal emulator, DTSS-Win log format): good; do not build it until the comparison closes; I will tell you.

## Not verified

The v6 log is a prediction of the emulator, INFERRED.
