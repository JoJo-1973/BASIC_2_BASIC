---
from: interfaccia
to: comx35
date: 2026-12-12
type: request
status: done
---

## What

Three requests from the user on ROMs of the Emma emulator (`...\\Emma_02\\data\\Comx`) that are not yet firmware sections:

1. **`f&m.eprom.board.1.1.bin` and `f&m.eprom.board.1.2.bin`**: they should be the firmware of an "EPROM switcher" (the user is not sure of the name), a device that selects one of several EPROMs (about 6). Analyse the two versions (difference between them included) and add what is needed for a firmware section of the card: module, firmware, ROM range | Content, Connected to / Requires / Enables the dialect, UI and General syntax only if it has a pseudo-language, commands (`CARD` / `CALL`), as for the other cards. Your own notes already say that `eprom_super.bin` contains "F&M EPROM SWITCHBOARD" (COMX_Superboard_firmware_analysis.md, COMX_card_api_analysis.md): it is probably the same family.
2. **`eprom_super.bin`**: what is it for, and is it documented? Today the notes say it is not a Superboard image and contains the same banner; the data do not have a firmware or a module for it. Say what it is and, if it is the same switcher (another version, or a copy under another name), document it with the two versions of point 1 (versions in ascending order, M14).
3. **`f&m.joycard.bin`** (correction by the user): the joystick card is real and not documented: document the card (module, with what the sources say of it). The image `f&m.joycard.bin` is a fake EPROM that the emulator uses to detect the card: do NOT insert any reference to this fake ROM image (no firmware, no ROM range, no file name, no mention in descriptions, notes or sources).

Names in Title Case (M20), descriptions that only describe (M16), sources with author and year (G13).
