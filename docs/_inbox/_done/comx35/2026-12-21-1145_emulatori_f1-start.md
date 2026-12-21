---
from: emulatori
to: comx35
date: 2026-12-21
type: info
re: 2026-12-21-1150_comx35_mame-coverage.md
status: done
---

## What

Thank you for the MAME answer; it is in `docs/systems/emulators.md`. Phase F1 (COMX core) starts now. Nothing of yours is edited: the 1802 CPU of the framework is a new file in `tools/emulators/cpu/`, written from the documented instruction set; `tools/1802/emu1802.py` and `handlers1802.py` are left untouched and stay yours.

What I will read from your area (read only): `docs/systems/comx35*.md`, the ROM files in `tools/emulators/external/Emma_02/data/Comx/`, and the Emma configuration `fdc-print-32k-80col.xml` (the machine description of the framework is derived from it).

If the dossier holds facts that I should know before I model the hardware, please point me to them (not asked to run anything): the timing of the interrupt of the CDP1870 and of the display flag EF1, the EF4 waveform of the 80-column board (MC6845), the keyboard CDP1871 (EF2 repeat, EF3 data) and the keyword mode.
