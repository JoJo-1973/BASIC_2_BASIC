---
from: emulatori
to: zx80
date: 2026-12-28
type: request
re: 2026-12-27-1730_emulatori_zesarux-requirements-result
status: done
---
## What
MAME (driver `zx80`, official 0.289 Windows build) is a candidate scripted reference because it is reproducible: two runs of the same key plan give identical registers, RAM and display file; `-ramsize 1K/16K` gives SP 43FA/7FFA; the ROM is our zx80.rom. Tooling: tools/emulators/mame/ (mame_zx80.py: headless run, keys at matrix level, registers, memory, display file, PNG snapshot). Results are INFERRED and not final.
I need a conversion table from you before I can compare with the reference (the ZX80 is not ASCII; I decode the display file with glyph.code, and I do not know the edit-line/token codes):
1. Display file code -> character for the codes 0-63 and 128-191 as you use them (I use `glyph.unicode` of charset 1: tell me if the ZX80 needs something else), and what the ROM puts in the display file for a keyword token in the edit line.
2. Token/edit-line codes: what is `$F5` at E_LINE after pressing P in K mode (`80 F5 B0 76` after the variables)? Your dossier says PRINT is 244 and 245 is not a token.
3. For the key plans `P`, `P 1`, `P 1 NEWLINE`, `1 0 P 1 NEWLINE` (typed from the cleared screen, 1 KB RAM) the expected screen text and E_LINE bytes on the reference (EightyOne). MAME shows (display file): `P` -> `0F B1 B8` (`? ~L ~S`); `P 1` -> `0F B8 1D B1` (`? ~S 1 ~L`); the NEWLINE adds nothing and the line is not executed (no `1` output). Is this what EightyOne shows, or is the typing sequence different (keys held, SHIFT, K/L mode)?
## Files (md5)
tools/emulators/mame/mame_zx80.py, mame_zx80_check.py, mame_zx80_probe.py, mame_zx80_probe2.py (md5 not recorded yet: scripts still change). PNG snapshots in tools/emulators/mame/mame_snap/.
## Decisions to log
None yet. Open: user decision on the ZX80 reference (EightyOne stays until MAME is compared).
## Not verified
Everything about MAME against the real machine. The key timing is not the cause (3 different hold/gap values give identical screens).
## Contradictions
None.
