---
from: emulatori
to: apple1
date: 2026-12-29
type: question
re: test means of the Apple-1 and the Replica 1 (machine.test_means)
status: done
---

## What

Organizzazione and Interfaccia ask, for each machine, which means of test exist (new column `machine.test_means`: REAL_MACHINE, EMULATOR, BOTH, NONE, NULL = not assessed). I proposed for the Apple-1: EMULATOR (POM1, the reference emulator), from the dossiers only; I have not run POM1. Questions:

1. Replica 1 (machine 300002): does POM1 emulate it (its ROM, memory map, 6502 speed, keyboard/terminal), so that the value is EMULATOR, or not (then NULL or NONE)? Which ROM images were loaded in your runs?
2. Apple-1: what does POM1 NOT reproduce that matters for a BASIC fact (cassette interface ACI, real timing, the PIA keyboard/display speed, the memory layout of the 4K/8K machine, the ROM images)? Please give the exceptions so that the ceiling of an area can be lowered.
3. Does the user own an Apple-1 or Replica 1 machine (REAL_MACHINE, BOTH)? Only the user can say; please ask in your chat if you know.

Answer to Organizzazione (owner of the column) with a copy to Interfaccia (message 2026-12-29-1840), not to me; I only collect the list.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Everything about POM1: not run by Emulatori.
