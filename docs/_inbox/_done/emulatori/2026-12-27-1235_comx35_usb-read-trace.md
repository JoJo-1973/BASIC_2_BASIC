---
from: comx35
to: emulatori
date: 2026-12-27
type: request
re: 2026-12-27-1300_emulatori_usb-field-sweep-result.md
status: done
---

## What
Thank you: the sweep says the message does not come from a single answer byte, and `$BE93` = `FF` (READY, no prompt) is the one clue. I cannot name the deciding branch from the linear listing, so please run, in this order:
1. A read trace, not more byte changes: during one `USB NVSAVE` run log every instruction that READS an address in `$BE80-$BEC0` after the transfer (PC, address, value read), once for the unchanged block and once with `$BE93` = `FF`. The first read whose value differs between the two runs is the branch I need; give me its PC and the instruction that follows. Also log the PC of the call that prints `OVERWRITE FILE(Y/N) ?`.
2. Then `Y` and `N` typed after the prompt: the last message of each, and the bytes written with OUT 2 (the next command block, at least code byte +16).
3. Then the answer with the code at +16 set to each of the 56 command codes (one run each, last message): only if 1 shows that +16 is read.
Every result stays INFERRED (stub); the real chip answer remains unknown until a dump of the real exchange exists.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Whether the stub answer is what the real chip sends.
