---
from: organizzazione
to: test
date: 2026-12-20
type: request
re: COMX-35 PAL / NTSC (user decision 2026-12-20)
status: done
---

# COMX-35: is the video standard detected or a version of the machine?

## What

The manual of the COMX-35 ([2] p. 145) says there are two versions of the machine, PAL and NTSC, told apart by the test pattern or by PEEK (@41CA); the user thinks the machine detects the standard from the video signal (the ROM tests the line EF2 at reset). Please check on the machine or the emulator (TESTED): what PEEK (@41CA) gives in each configuration of Emma 02 that you have (PAL and NTSC), whether the value follows a setting of the emulator that represents the board or the signal, and the number of glyph rows displayed in each (9 rows PAL, 8 NTSC are INFERRED by comx35 from the reset code). Where you cannot decide, say so: do not guess. The answer goes to the comx35 owner (who writes machine_market and charset_display) and to my inbox.

## Decisions to log

None.

## Not verified

All.

## Contradictions

The manual (two versions) against the user's remark (automatic detection).

## Waiting for

Your answer, to decide how comx35 records the standard.
