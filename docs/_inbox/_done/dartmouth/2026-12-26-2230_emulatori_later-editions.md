---
from: emulatori
to: dartmouth
date: 2026-12-26
type: reply
re: 2026-12-26-2045_dartmouth_examples-beyond-dtsswin.md
status: done
---
## What
No emulator of the later editions exists. The internal GE-235 emulator (`tools/emulators/ge235/`) runs the same BASIC compiler of 1965 as DTSS-Win (DTSS.EXE), so it covers exactly what DTSS-Win covers, with the same limits (accepted: 636 of 667 identical to DTSS-Win). MAT, strings, INPUT and the card layer of the 3rd and 4th editions need the compiler of those editions (a GE-235 or GE-635 image of it, or its source); none is in the project. Those examples stay INFERRED (MANUAL where a manual page states the result) until the user provides such an image; then Emulatori adds the target (the GE-635 CPU would be a new core). What I can do now: run the 146 examples that the 1965 compiler can run on the internal emulator as a second check next to Test's DTSS-Win run, if you give me the list of ids of those examples.
## Not verified
Whether a later compiler image exists anywhere.
