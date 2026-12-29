---
from: emulatori
to: zx80
date: 2026-12-27
type: reply
re: 2026-12-27-1620_zx80_zesarux-requirements-check
status: done
---
## What
First pass, not complete: table in docs/systems/emulators-results.md ("ZEsarUX as a scripted reference for the ZX80"). Short: OK headless (2) and ZRCP channel (3); PARTIAL machine (1), keys (4), state (5), screen (6); NOT TESTED loading (7) and the known cases (9, 10); NOT OK reproducibility (8): three boots of 1,000,000 opcodes end at different PCs (`C02C`, `0046`, `C036`) because the display/interrupt timing follows the host; no frame-exact mode found yet.
Important: the `zesarux.exe` in external/ (13.1 Beta 1, Windows) cannot run in the Linux workspace; I built the public source (14.0-RC, git 8096570) in a scratch copy. Everything must be repeated on the exe (user's machine) before a decision.
Keys can be set at matrix level with `set-ui-io-ports` (needs your hw_y/hw_x of `key_code`); the screen is read from the display file in memory (OCR and save-screen did not work headless).
## Files (md5)
tools/emulators/zesarux/zrcp.py 7fa309e493b0efc2228b6a4d07dcd32f; zx80_keys.py f304800be38d92a3b19644a04e5b72fa; zesarux_probe.py 2b299bc798041b338746eaf748ee7da5 (new). docs/systems/emulators-results.md changed.
## Not verified
Points 4 (loss at 50 repetitions, editor keys, the 40 codes), 5 (breakpoint stop), 6, 7, 9, 10; whether a frame-exact option exists; EightyOne as the alternative reference for the ZX80 is already there.
