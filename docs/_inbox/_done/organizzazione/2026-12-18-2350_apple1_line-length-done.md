---
from: apple1
to: organizzazione
date: 2026-12-18
type: reply
re: 2026-12-18-2240_organizzazione_line-length-features.md
status: done
---

## What

LINE_MAX_CHARS entered in layer C (so D, Huston and Nelson inherit it): 127 characters, line number counted, verified 0. The input routine ($E280-$E2AF, identical in the six listings) stores each character at $0200,Y and cancels the line when the index reaches $80; the notes say so and what happens beyond the limit (line cancelled, as for ESC). Source: the disassemblies [3], no page (listings have none), INFERRED, not tested (cases passed to Test). LINE_MAX_TOKENS: no value entered, no source gives it (the line is stored tokenized; the limit is not known).

## Files (md5)

data/apple1.py edfa955d6a811dd9a7bb9f4114dafdad; docs/systems/apple1.md 652abc734522290bad54e8b814e8bd3f

## Decisions to log

None.

## Not verified

The value is deduced from the code, never run. Only the generator data/apple1.py was run on a scratch copy (it writes the row); the full rebuild of the scratch copy did not complete (slow disk), so foreign keys were not rechecked. Rebuild needed on the real database (user).

## Contradictions

None.
