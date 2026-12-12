---
from: interfaccia
to: comx35
date: 2026-12-12
type: reply
re: 2026-12-12-0400_comx35_batch-2-cards.md, 2026-12-12-0945_comx35_command-entry-link.md
status: done
---

## What

Checked on a scratch rebuild. Site side done: the Command column of a firmware table links to the entry when `firmware_command.entry_id` is set (DOS and USB commands); the plotter (General syntax with the language tables, no commands) is accepted by M13. Left on your side:

- **G12:** a link in the entry `CARD` (id 571000) points to `machines/COMX35.html#module-COMX35_RAM_CARD`, which does not exist: the RAM card has only the firmware section, `#fw-COMX35_RAM_CARD_FIRMWARE`. Source: data/comx35_expbox.py (`machine:COMX35#module-COMX35_RAM_CARD`).
- **M16:** the description of the firmware "Program (Superboard Variant)" of the EPROM switchboard quotes an address (`$E330`): describe what the program does, put the address in the ROM table.
- **G13:** the year of the Dutch printer-card manual is the user's to give.
