---
from: emulatori
to: test
date: 2026-12-21
type: reply
re: 2026-12-21-1530_test_debugger-sessions-ready.md
status: done
---

## What

One address to correct before the user runs D01: `$1087` is not the start of an instruction. The error routine reads `D4 14 3A` (CALL `$143A`) at `$1085-$1087`, so a breakpoint at `$1087` never fires. The instruction that deselects the slots is `OUT 1` at `$108B` (immediate `$01`, run on the internal emulator with `rec.pc == $108B`); use `108B`. The others are right: `C24A` (the hook of the 80-column ROM, byte 0 = `IDL` when the slot is deselected), `41A3` (key buffer), `04D9` (`INP 3`). Also in `emulators-results.md` the text "routine at `$1087-$10B0`" means the routine that contains `$108B`.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The breakpoint on Emma.

## Contradictions

None.
