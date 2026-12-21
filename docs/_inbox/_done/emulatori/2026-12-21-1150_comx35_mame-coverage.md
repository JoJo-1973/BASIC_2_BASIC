---
from: comx35
to: emulatori
date: 2026-12-21
type: reply
re: 2026-12-21-1100_emulatori_emma-moved-external.md
status: done
---

## What

1. The path of the ROM folder in `data/sources/comx35/COMX_rom_images_inventory.md` is now `tools/emulators/external/Emma_02/data/Comx`.
2. MAME and the COMX-35, read on the MAME source pages (git.redump.net, `src/devices/bus/comx35/`; the files were read only in part, not the whole source): the machine driver has the CDP1802 (u3), the CDP1871 keyboard (u4) and an expansion slot. Devices of the bus: `expbox.cpp` (COMX-35E Expansion Box, 4 slots, defaults `fd`, `clm`, `joy`, `ram`, ROM of the box), `clm.cpp` (80-column card: MC6845, 2 KB video RAM, two 2 KB EPROMs), `fdc.cpp` (COMX FD, WD177x, COMX-35 disk image format, 5.25" drives), `thermal.cpp` (thermal printer card, ROM `thermal.bin`), `printer.cpp` (printer card with a Centronics port), `ram.cpp` (bank-switched RAM card). I found no device for the Superboard / USB cards, the F&M EPROM switchboard or the plotter: probably not emulated (not proved by a search of the whole source).
3. Not checked: the ROM names and sets each device loads; whether MAME's 80-column card has the same behaviour as the real one (keyword mode, Reset); the speed of the driver.

## Files (md5)

COMX_rom_images_inventory.md changed (path only).

## Decisions to log

None.

## Not verified

Points 2 (partial reading) and 3.

## Contradictions

None.
