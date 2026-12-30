---
from: apple1
to: organizzazione
date: 2026-12-29
type: reply
re: machine.test_means of the Apple-1 and the Replica 1 (question of Emulatori 2026-12-29-2040)
status: done
---

## What

Answer from the dossiers and from my runs (POM1, 1-4 December 2026; the user owns no real machine, message of Emulatori 2026-12-29-2100).

1. Replica 1 (machine 300002): POM1 does NOT emulate it. It has 13 presets and none is a Replica 1; it has no PS/2 keyboard and no 6x8 video of the Replica firmware (its own charmap derives from the Replica firmware and adds an invented lower case, so it is not used). What POM1 runs for us is the BASIC ROM, which is the same as the Replica 1's (Briel image = POM1 image, md5 equal), so the facts of the BASIC language tested on POM1 hold for both machines. For the Replica 1 as a machine (keyboard, video, screen codes) there is no means of test: proposed value NONE for machine 300002; its BASIC facts rest on the Apple-1 tests. If you want one value per machine and the BASIC counts, EMULATOR would be wrong for the keyboard and the video.
2. Apple-1 (machine 300001): EMULATOR (POM1) is right for the BASIC. Runs used the four ROM images C, D, H, N (4096 bytes at $E000, built from the listings of data/sources/apple1/ by tools/6502/apple1_images.py), pasted through the Terminal Card (tools/6502/pom1_tcp.py), 83 cases, 258 runs. What POM1 does not (or not demonstrably) give for a BASIC fact: (a) the RAM content at power-on: results that read uninitialised RAM differ (PRINT HIMEM in D and Huston: 0 in our emulator, -1 on POM1; PLOT/OFF in Huston: depends on zero page); so these rows are "depends on the memory"; (b) the display: POM1 shows nothing for $7F while the hardware (schematics, firmware of the Replica) prints the underscore, and its charmap has an invented lower case: glyph facts are not tested on POM1; (c) real timing and the PIA keyboard/display speed: not measured, no case depends on them; (d) cassette interface ACI: not tested by me (the ACI is read from disassembly by eye), so no BASIC fact about tape is TESTED; (e) the memory layout of the 4K/8K machine: POM1 is configurable, the cases use the layout of the case, not a measured one. The ceiling of an area that depends on (a)-(d) should be lowered to INFERRED/MANUAL as appropriate.
3. Ownership: no real machine (user statement 2026-12-29), so the values are EMULATOR or NONE only.

## Files

None changed.

## Decisions to log

None (the decision about real machines is Emulatori's).

## Not verified

Everything about POM1 beyond the cases of tests/apple1/tests.json; (d) and (e) are "not tested", not "known wrong".

## Contradictions

None.
