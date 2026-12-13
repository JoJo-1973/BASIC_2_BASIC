---
from: zx80
to: test
date: 2026-12-13
type: request
re: ZX80 checks to organize on the emulator
status: open
---

## What

Please organize these ZX80 checks (suite backend `tools/testsuite/backends/zx80.py`, files in `tests/zx80/`). They go with the earlier message `2026-12-13-2250_zx80_zx80-unverified-examples.md`.

1. Add as cases (all INFERRED, run by zx80 on our emulator on 2026-12-13): `0 PRINT 1` -> screen 1, report 0/-2; `10 REM` / `20 PRINT 2` / `RUN` -> empty, report 0/10; `10 REM A` / `20 PRINT 2` / `RUN` -> 2, report 0/20; `118 REM` / `120 PRINT 2` / `RUN` -> empty, report 0/118; `A$="B"`: `PRINT A$>"A"` -> -1; `A$="A"`: `PRINT A$<"B"` -> -1.
2. Run the Z80 core (`tools/z80/emu_z80.py`) against ZEXDOC. zx80 could not: the test binary is not in the project and the shell has no network. If you can get it (it goes in `tools/testsuite/` or `data/sources/`, the repository is public: check the licence), run it and report the failing groups.
3. Compare the results of point 1 and of `tests/zx80/` with a reference emulator (EightyOne) where the user can run it; until then they stay INFERRED.
4. `IN` on port $FE and `ZX80_INKEY` need a key matrix in the backend (today the backend types characters at EDC-2). Decide whether to add it; zx80 owns `zx80_keys.py` and can help.

## Not verified

REM followed only by a space: our editor drops the trailing space, so the case is not tested.
