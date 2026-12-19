---
from: zx80
to: test
date: 2026-12-19
type: request
re: ZX80 investigation: line length, editing, two features to verify
status: done
---

## What

Please prepare the investigation on the ZX80 emulator (backend `tools/testsuite/backends/zx80.py`, runner `tools/z80/zx80_runner.py`). All results stay INFERRED until compared with a reference emulator. It adds to `2026-12-13-2250_zx80_zx80-unverified-examples.md` and `2026-12-13-2300_zx80_organize-emulator-checks.md`.

1. **Maximum length of a program line** (features LINE_MAX_CHARS and LINE_MAX_TOKENS are not entered: no source states a limit). Type lines of growing length (a PRINT of many items, a long REM, a long string literal) with a small and a large RAM; note the length (typed characters, stored bytes) at which the line is refused or the machine stops, and the report or error. The listing to read with it: ED-EDIT (34-byte overhead check), MAKE-ROOM, MAIN-ADD.
2. **Editing keys**, which the backend cannot press yet (it types characters): cursor up/down/left/right, HOME, EDIT, RUBOUT ($70-$77 of ED-K-TAB). Cases: EDIT on an existing line, on a missing line, after the last line, with no program; RUBOUT and cursor left at the start of the line; cursor right across a token; a number alone deletes the line and the > marker disappears; EDIT then NEWLINE empties the input line. Needs a key injection in the backend (zx80 owns `zx80_keys.py` and can help).
3. **STRINGS_AS_ARRAYS** ("No") and **SHARED_NAME_SPACE** ("No": `LET A=1`, `DIM A(3)` and `LET A(2)=5` give two distinct variables): confirm or correct. The definition of the first feature asks for tests.

## Files

tools/testsuite/backends/zx80.py, tools/z80/zx80_runner.py, tools/z80/zx80_keys.py, data/zx80.py (features), data/sources/zx80/Sinclair-ZX80.asm

## Not verified

All expected behaviours are suppositions: write the result on the emulator, then tell zx80 which values to enter.
