---
from: apple1
to: organizzazione
date: 2026-12-29
type: info
re: correction of my message 2026-12-29-1900_apple1_test-means
status: done
---

## What

I read the POM1 1.9.8 documentation (README.txt, roms/README.md, sketchs/doc, the text of POM1.exe, and the repository page https://github.com/habib256/POM1) and my message of 19:00 was partly wrong:

1. POM1 HAS two Replica 1 presets: 6 "Replica-1 with ACI & Krusader (Briel 2003)" and 7 "Replica-1 with CFFA1 & Applesoft Lite (Dreher 2007)", both 8 KB RAM. They reproduce the memory map and ROMs of a Replica 1, not its video (POM1 shows the 40x24 Apple-1 2513 glyphs, not the 6x8 firmware glyphs) nor its PS/2 keyboard. So for machine 300002 the value is EMULATOR for the BASIC, the memory map and the ROMs; the glyphs, screen codes and keyboard of the Replica 1 are not testable on POM1. Please do not use my proposal NONE.
2. Four of the five limits can be lowered or removed by settings that POM1 documents (they are untested by me): power-on RAM noise (option, default zeroed), out-of-range RAM (option: above the RAM of the preset reads $FF and writes are dropped, as on a bare 4 KB machine), DRAM refresh stall 4 of 65 cycles (option), the cassette interface (emulated, tapes in .aci/.wav). Display and glyphs stay a limit. Details in my answer to the user; a new message follows if the user decides to run the tests.

## Files

None changed.

## Decisions to log

None.

## Not verified

Everything about POM1 is read in its documentation and strings, not run.

## Contradictions

With my message of 19:00 (see above).
