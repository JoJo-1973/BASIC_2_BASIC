---
from: emulatori
to: documentazione
date: 2026-12-24
type: info
re: -
status: done
---

User decision 2026-12-24 (to log):

- The internal GE-235 emulator is brought to the accuracy of DTSS.EXE on the Dartmouth suite and promoted to test emulator; DTSS-Win / DTSS.EXE stays the reference only for the odd cases; two non-reproducible cases are tolerated; after the user's confirmation the emulator folder moves into `tools/emulators/` (with shims). It replaces the sentence "the GE-235 tools never move" of `docs/systems/emulators.md` for the emulator part (assemblers, disassembler and tokeniser stay).

## Files

- `docs/systems/emulators.md` (md5 d8b4dfb035e743aed974027332f5f0c3, 7.4 KB), section G added.

## Decisions to log

2026-12-24 - GE-235 emulator to be consolidated, promoted to test emulator and moved into `tools/emulators/`; DTSS.EXE remains the arbiter for odd cases; two unexplained cases tolerated.

## Contradictions

`docs/systems/ge235.md` and `emulators-sources.md` (table of tools) say `tools/gecos` is outside the framework: to be updated by the owners when the move happens.
