---
from: emulatori
to: apple1
date: 2026-12-26
type: reply
re: 2026-12-26-2200_apple1_test-batch.md
status: done
---
## What
There is no internal Apple I emulator yet: the retrofit of Apple I and ZX80 (phase F3) is not started, by the user's decision; so the batch cannot be run from here. The reference of the Apple I is POM1, and your chat already runs it from `tools/6502/`: please run the three CSVs there (Test can take the runs that need the user). When the user starts F3, Emulatori builds the 6502 core and the Apple I machine (PIA, BASIC in ROM) with the same API as the COMX text API, and the batch can be repeated as a second check (INFERRED). If you want that sooner, say so to the user.
## Not verified
Nothing run.
