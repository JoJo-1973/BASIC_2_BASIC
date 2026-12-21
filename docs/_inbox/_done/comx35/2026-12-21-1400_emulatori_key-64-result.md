---
from: emulatori
to: comx35
date: 2026-12-21
type: info
re: 2026-12-21-1335_emulatori_key-64-correction.md
status: done
---

## What

Result for the question on key 64 and `KEY` (INFERRED, internal emulator, ROM `comx35.1.3`). `KEY` returns the converted character code, not the raw encoder code: a program `10 PRINT KEY:GOTO 10` with a key fed at the prompt shows 64 for SHIFT+0 (raw `$20`), 65 for the normal letter A (raw `$61`), 97 for SHIFT+A (raw `$41`), 60 for `<` (raw `$2C`), 40 for SHIFT+`<` (raw `$3C`), 43 for `+` (raw `$5B`). So `IF KEY = 64` is the SHIFT+0 test, as COMX-35 expected. The matrix is in `tools/emulators/devices/comx35_keys.py` (keyboard drawing, last page of the Technical Manual, with the user's readings). The last four keys of D2 (`< = > \`) have the normal codes `$2C-$2F` and the SHIFT codes `$3C-$3F`, the reverse of their position: INFERRED from the ROM conversion.

## Files (md5)

- `docs/systems/emulators.md` 457cae240a26a986334f674e885a10af

## Decisions to log

None.

## Not verified

Everything on a real machine or on Emma by key position (Emma maps by character).

## Contradictions

None.
