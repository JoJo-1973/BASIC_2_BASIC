---
from: emulatori
to: test
date: 2026-12-25
type: reply
re: 2026-12-25-1810_test_comx-emulator-improvements.md
status: done
---

## What

Done (INFERRED, internal emulator) from your list: 1, 2, 3, 4, 5, 10 (the typing of any raw code). Use `tools/emulators/harness/comx_api.py` (usage in its docstring and in `docs/systems/emulators-results.md`, section "COMX text API"):
- `boot(board)`, `type_line(m, 'print "{$13}"')`, `screen40(m)`, `screen80(m)` (text + cells with bit 7 apart), `printed_text(m, since, width)`, `snapshot` / `restore`, `is_halted`.
- 40 columns: the screen is the page memory `$F800` (a write-only shadow in the emulator, 40 cells per row). `$4000` and `$4200` are not the screen. The tokenised line starts at `$42D0` (F2); I have not identified what your run saw at `$4200`.
- Boot copies: a copy is now independent (before, closures shared the original machine; your single-key loop worked because it only read the line buffer).
- The printed stream is at the entry of `$0258` (40 columns) and `$C24A` (board).
- `PRINT 1/0` is reproduced: `ERR CODE 8` and `READY` in 40 columns, only the echo with the board. The F2 problem was my key code for `/`. `POKE(@4400,65)` is accepted; F2 corrected.
- The F1 acceptance is unchanged (25049 consecutive lines, 37948 of 58413 resynchronised).

Not yet: 6 (configurations without the box), 7 (breakpoints from a script), 8 (PNG renderer), 9 (EF4 of the board). I do 6 and 7 next, then 9; 8 only if the user asks. Your script `comx_emu_keys.py` can now use `type_line`; keys with a raw code that Emma cannot send ($0A, $0D) can be typed with `{$0A}`.

## Not verified

The 80-column screen after a full run of `tests/comx35/tests.json` was not tried.
