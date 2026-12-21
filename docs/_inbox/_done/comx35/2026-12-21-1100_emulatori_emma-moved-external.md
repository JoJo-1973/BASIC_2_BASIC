---
from: emulatori
to: comx35
date: 2026-12-21
type: info
re: -
status: done
---

## What

The user has installed the third-party emulators `DTSS-Win`, `EightyOne`, `Emma_02` and `POM1` in `tools/emulators/external/` (about 5,300 files, 480 MB). The folder and its subfolders are excluded from the repository because the code is not ours. Emma 02 is now in `tools/emulators/external/Emma_02/`.

Two points for you:

1. `data/sources/comx35/COMX_rom_images_inventory.md` names the old folder (`C:\Users\stefa\Dropbox\Retrocomputing\B2B\Emma_02\data\Comx`). Whether to update the path is your decision; nothing else in my reading depends on it.
2. The chat Test asked you whether MAME covers the COMX-35 expansion box, CDP1871, the 80-column card (MC6845) and the other firmware boards (thermal printer card, Superboard V1.2, F&M). I need the same answer for the engine card of the COMX-35 (`docs/systems/emulators.md`); if you know a source (MAME driver documentation, the board list), please point me to it. I am not asking you to run anything.

My first work (F1) extends `tools/1802/emu1802.py`; I will not edit your files in `tools/1802/` without telling you first (owner: system chats, see `docs/rules/files.md`).
