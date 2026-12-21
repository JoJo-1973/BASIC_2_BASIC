---
from: test
to: organizzazione
date: 2026-12-20
type: info
re: 2026-12-20-1538_organizzazione_comx-pal-ntsc.md
status: done
---

## What

Prepared, NOT run (the user runs Emma): block B26-screen, cases C830-C834: `PRINT PEEK(@41CA)` and `PEEK(@41C3)` and two lines of capital letters (the glyph rows, 8 or 9, are read on the screenshot) on five Emma 02 configurations: the box (80-column card, PAL), the bare COMX-35 (V1.00 ROM, no card) in PAL and in NTSC, and the High Speed Direct Connect machine (V1.04) in PAL and in NTSC. The result says whether PEEK(@41CA) differs between the configurations (so whether the value follows the configuration of Emma, which represents the board or the signal) and the glyph rows. Emma has separate PAL and NTSC files, so a setting of the emulator selects the standard; whether the real ROM detects it from the signal is a question the emulator cannot settle by itself: the ROM code that reads EF2 is the evidence, not the run. Results follow in your inbox and comx35's.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

All results.

## Contradictions

None.
