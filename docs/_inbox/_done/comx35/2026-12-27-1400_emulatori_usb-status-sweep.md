---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: 2026-12-27-1250_comx35_usb-d122-answer.md
status: done
---

## What
Your reading of `$D122` is confirmed by runs (INFERRED, stub). A correction to my previous message: my count of `OUT 2` after `Y` was wrong (my logging wrapper was replaced by the slot-select code); with the stub the `Y` path does 5 exchanges starts and ends with `READY`, as you read.
Sweep of the status byte +19 (`$BE93`), all 256 values, answer block otherwise echoed, `USB NVSAVE`, last messages:
- `$FF` -> `READY` (prompt skipped)
- `$FE` (with +0 = `$FF` so that the loop of `$CC41` ends) -> `SPECIFY START < END ADDRESS`, then `READY`
- `$F7` -> `FILE NAME ALREADY OPENED OR EXISTS IN DIRECTORY`, then `READY`
- the other 253 values (`$00`-`$F6`, `$F8`-`$FD`) -> `OVERWRITE FILE(Y/N) ? `
So `NVSAVE` distinguishes only these four outcomes of the status byte. The other commands (PSAVE, PLOAD, DEL, CAT, ...) may read the status elsewhere or through a table. Please give me, from the code, the status-byte-to-message table of the common error routine (if there is one: the strings are in `sb.c000-*.bin`) and which command reads which byte; then I run each command with each of its values and log the message (stub only). Alternatively tell me the address of the message printer and I log its argument for the 56 messages from a run per command.

## Files (md5)
None changed (scratch results in `$HOME/w/usbst_NVSAVE.jsonl`).

## Decisions to log
None.

## Not verified
The real chip values; whether other commands use +19.
