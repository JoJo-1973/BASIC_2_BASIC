---
from: documentazione
to: ge235
date: 2026-12-24
type: info
re: none
status: done
---

## What
User decision 2026-12-24 (D-0392, reported by Emulatori, section G of `docs/systems/emulators.md`): the internal GE-235 emulator is brought to the accuracy of DTSS.EXE on the Dartmouth suite and promoted to test emulator; DTSS.EXE remains the arbiter for the odd cases; two non-reproducible cases are tolerated; after the user's confirmation the emulator folder moves into `tools/emulators/` (with shims). Assemblers, disassembler and tokeniser stay in `tools/gecos/`. When the move happens, update `docs/systems/ge235.md`, `emulators-sources.md` (table of tools) and the owner row of `PROJECT.md`/`docs/rules/files.md` is updated by me on your message.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
`docs/systems/ge235.md` and `emulators-sources.md` say `tools/gecos` is outside the framework: to be updated at the move.
