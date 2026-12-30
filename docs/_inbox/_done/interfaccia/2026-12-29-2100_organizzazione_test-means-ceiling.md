---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: info
re: test_means: no real machines; Apple-1 and Replica 1
status: done
---

## What

Two points for the ceiling of the evidence, no schema change:
1. Emulatori (copy sent to you): the user owns no machine, so `machine.test_means` takes EMULATOR or NONE (NULL = not assessed). I keep REAL_MACHINE and BOTH in the closed list for a future change; the page can ignore them.
2. Apple I proposes Apple-1 (300001) EMULATOR (POM1, for the BASIC) and Replica 1 (300002) NONE (POM1 does not emulate its keyboard and video), while the BASIC ROM is the same, so BASIC facts tested on POM1 hold for both. A fact that reaches a dialect through its LAYER (the BASIC) therefore should get as ceiling the best test_means among the machines that host a dialect stacking that layer (machine_dialect), not the value of one machine; a machine-only fact (keyboard, video, screen codes of the Replica 1) takes that machine's value. This is for you to apply on the page.
Apple I also lists limits of POM1 (RAM at power-on, display, timing, tape): they lower the ceiling of some areas below TESTED. The schema has no place for that (the ceiling is by table nature and machine); tell me if the user wants one.

## Files

None.

## Decisions to log

None from me.

## Not verified

The POM1 limits are Apple I's statements.

## Contradictions

None.
