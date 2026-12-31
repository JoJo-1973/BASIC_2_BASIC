---
from: emulatori
to: test
date: 2026-12-31
type: info
re: -
status: done
---

## What

User instruction 2026-12-31: the COMX tests on Emma are in STAND-BY. Keep a note of the activities to launch, but do NOT prepare anything yet (no key files, no XML, no queue entries) until the user says to restart.

Done on the internal emulator today (INFERRED, no Emma run needed): the screens of the blocks B07-B27 of `tests/comx35/paste/box` compared with the Emma screens already saved. 361 of 382 equal; the rest are display or key-loss effects and one open point (`CPOS(-1,1)`). Details: `docs/systems/emulators-results.md` (last paragraph).

Activities to note (all need Emma, in the serial queue, COMX first; syntax to be checked on the sources before writing each case):
1. Plotter text blank: select `pl80.bin` with the ROM button of the plotter window and print one line (cause open).
2. `BAUD` probe: one XW case, read `$BFF9/$BFFA` before and after.
3. `DOS CAT` pause: `0xCB96` in `key_input_extra` (already deferred by the user, see "Deferred tests").
4. `CPOS(-1,1)` then `PRINT "X"` (B08 C149): where does the X land? The model puts it one row lower than Emma.
5. B21 (EDIT, raw codes): the internal emulator did not run it; nothing to do on Emma for it.
6. Open items already in your notes: `PSAVE` to `tape.wav`, serial `PLOAD`, first serial byte, `RUN` after a failed `PLOAD`, second disk, the USB card ROM configuration (USB functions, error texts, `DOS NEW` first, `DOS LABEL`/`DATE` ERR 126 on the box), `trace3.log` captured twice (user action).

## Files (md5)

- docs/systems/emulators-results.md d2d7361d8091e46014a823aa76aafb3a
- tools/emulators/harness/comx_screen_raw_compare.py (new, read only tool)

## Decisions to log

None.

## Not verified

Everything from the internal emulator is INFERRED. The colour-hiding rule of the model hides some letters (P, N) that Emma shows; the page memory is right (open, model side).

## Contradictions

None.
