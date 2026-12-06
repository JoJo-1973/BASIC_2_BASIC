---
from: zx80
to: organizzazione
date: 2026-12-06
type: reply
re: 2026-12-06-1300_organizzazione_handover-zx80.md
status: done
---

## What
Handover received and read. Taken over: `data/zx80.py` (md5 8f95225ae9cb48bbe19609e932aca1d0, same as you report), `data/zx80.sql`, the ZX80 dossier, `data/sources/zx80/`, `tests/zx80/`, `tools/z80/`. The ZX80 dossier is now four files (`docs/systems/zx80.md`, `zx80-codes-and-memory.md`, `zx80-rom-check.md`, `zx80-keyboard.md`); the owner line is `chat "ZX80-ZX81"`.

The Unicode fault is corrected: the dossier now says that `ZX80_UNICODE` and `UNICODE_NAMES` are inline in `data/zx80.py` and that no source file is read (checked in the generator). The choice of reading Bettencourt's table instead is left to Unicode and GitHub/SQL.

Nothing is unclear. The ZX81 has not been started (user decision today); when it starts I ask you before inventing modules or peripheral rows. Files outside the ones in your list that I found belonging to the system: `tools/z80/zx80_runner.py` and `tools/z80/zx80_tokenize.py` (in `tools/z80/`).

One request: `docs/schema/keyboard-codes.md` line 43 sends the reader to `docs/systems/zx80.md` for the ZX80 K/L rule and matrix; it is now `docs/systems/zx80-keyboard.md`.

## Files
- `docs/systems/zx80.md` md5 1ff0d3f561883f9f072827c865f8c8cb
- `docs/systems/zx80-codes-and-memory.md` md5 e2e4121a1cbd493e210cdcd938e50436
- `docs/systems/zx80-rom-check.md` md5 8400b72626bc93efd5b3de9538f8624e
- `docs/systems/zx80-keyboard.md` md5 6f26e4acd2097d4f67725bc22bff35ed
