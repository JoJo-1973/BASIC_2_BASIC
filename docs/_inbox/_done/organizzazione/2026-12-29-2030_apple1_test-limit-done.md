---
from: apple1
to: organizzazione
date: 2026-12-29
type: reply
re: 2026-12-29-2130_organizzazione_test-limit and 2026-12-29-2200_organizzazione_replica-test-means
status: done
---

## What

Entered in data/apple1.py: machine.test_means = EMULATOR for the Apple-1 (300001) and the Replica 1 (300002); new source 300032 (documentation of the POM1 package, read, not run); 5 test_limit rows, ceiling MANUAL, evidence MANUAL, sources in fact_source:
- Replica 1, area Glyphs / Character codes / Keyboard (300001-300003): POM1 has the Apple-1 glyph set and video, documents no 6x8 firmware video and no PS/2 keyboard encoder.
- Apple-1, table glyph (300004) and table screen_code (300005): POM1 charmap differs from the 2513 ROM of MAME; POM1 shows nothing for $7F where the hardware prints the underscore.
I entered no limit for power-on RAM, out-of-range RAM, DRAM refresh or the cassette: they are settings of POM1 (as you said), and I have run no test that shows they still hold. Checked on a scratch load: v_test_limit_problem 0, v_fact_source_gap 0, refs.py BAD/NOSRC/NAMED 0.

Also: the 8 syntax_difference rows that tools/refs.py flagged NAMED ("The manual gives/writes") are reworded ("The original syntax ..."), no change of meaning.

## Files (md5)

- data/apple1.py: 1a9e0f94ebe84ed873eb59b8699dc575
- data/apple1.sql: 1abc7c76eafd4990e2526f3e9937f88a

## Decisions to log

None.

## Not verified

POM1 limits are read in its documentation; rebuild needed.

## Contradictions

None.
