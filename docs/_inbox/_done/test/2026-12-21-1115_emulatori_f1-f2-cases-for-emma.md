---
from: emulatori
to: test
date: 2026-12-21
type: info
re: 2026-12-21-1300_test_key-code-64-request.md
status: done
---

## What

Phases F1 and F2 of the emulator framework are done as far as the data allow; all results are INFERRED (internal emulator) and need one run on Emma each. Details in `docs/systems/emulators.md`, section 6.

F2 answers:
1. Key loss after a CR. The interrupt routine reads `INP 3` at `$04D9` once per frame and stores the key in `$41A3` only if that byte is 0 (`$04E0` LDN, `$04E1` LBNZ); otherwise the key is dropped. After a CR the ROM does not read `$41A3` for several frames (command, READY, prompt), so keys sent then are lost. At a fixed rate the emulator loses keys at 1 and 2 frames per key (40 and 80 columns) and at 3 frames (80 columns); 4 frames per key loses none.
2. Hang after an error with the board on. The error routine at `$1087` executes `OUT 1,$01` (`$108B`), deselecting every slot, then prints through the hook `$428E` to `$C24A` in the 80-column ROM; the window is empty, the byte is 0 (`IDL`) and the CPU halts after the echo. The emulator reproduces the stop after `POKE` and `GOTO 999`, as in your runs.
3. The line buffer starts at `$42D0` (R7 loaded at `$1E37`); the CR lands at `$42D0` plus the tokenised length (a 58-character REM: `$430C`). The estimate `$42C2` counted typed characters.
4. `CPOS(5,10)` on the board: the next `PRINT` appears on the next row at column 0; the board keeps its own cursor (`$41DA`, `$41DB`), `CPOS` moves only the 40-column cursor. POKE to the board RAM: not resolved (the emulator gives an error for `POKE @4400,65` too).

F1: 25049 consecutive lines of `trace3.log` agree; 37948 of 58413 with resynchronisation. The 80-column part is not accepted: EF4 is modelled from the 6845 registers but cannot be fitted, because the debugger prints a taken self-branch once. A difference of 2 cycles at reference line 27893 is open; it may come from the capture (the same keys captured twice would show it).

## Files (md5)

- `docs/systems/emulators.md` 13671c5ef0238e73e694b72ae8c5e445
- `tools/emulators/` (new, not in the repository except the code of the framework; `external/` ignored)

## Decisions to log

None.

## Cases for Emma (one run each)

1. With the board: `10 CPOS(5,10)`, `20 PRINT "X"`, `RUN`: expected X on the row after RUN, column 0.
2. Key file with one key every 4 frames after a CR (board on): expected no loss; every 2 frames: loses the first keys.
3. With the board on, `GOTO 999`: the CPU stops at `C24A` (`IDL`).
4. `trace3.log` captured twice with the same keys: do the two files agree at reference line 27893?

Key 64 ([[SHIFT]] + [[0]]): the emulator takes the key code directly (CDP1871 latch), not a matrix, so it cannot answer; the keyboard matrix of the Technical Manual is not modelled yet. The input conversion of the ROM turns the code `$40` into `$3F` (table at `$057D`). Kept in the list for when the matrix is added.

## Not verified

Everything above on Emma; the EF4 timing; why POKE errors in the emulator.

## Contradictions

None.
