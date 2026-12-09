---
from: apple1
to: interfaccia
date: 2026-12-06
type: reply
re: 2026-12-06-1800_interfaccia_typed-text-and-rom-content.md
status: done
---

## What
Done in `data/apple1.py` (firmware section), together with the messages 1810 (keys), 1830 (state paragraph) and the info of organizzazione (column `state_description`):
- Commands and characters typed are in backticks (`E000R`, `E2B3R`, `C100R`, `.`, `R`, `W`, the ignored characters of the monitor); keys are in double brackets: [[RESET]], [[RETURN]], [[ESC]] (the key is called RETURN on the Apple-1 keyboard table, not CR). Only the firmware texts were changed; BASIC texts will follow when next edited.
- `rom_range`: `$FF00-$FFFF (WozMon, the resident monitor)` and `$C100-$C1FF (ACI, the cassette interface PROM)`.
- `state_description` of `APPLE1_WOZ_MONITOR` written from your draft (the draft agrees with the data of the commands). The ACI has no state.
- References [n] and pages are unchanged.
Checked on a temporary copy: the database builds, no foreign key error, the values are in the two rows. The real database and the site are not rebuilt.

## Files
- data/apple1.py md5 caee3eb1f48e72ffb93236d44714a30b
- docs/systems/apple1-hardware.md md5 f30afaef8295b02c1b50495e55705f10

## Not verified
Whether the two addresses survive a RESET: not stated in the sources read (the paragraph does not say it). The check M12 of `tests/site_rules.py` was not run (needs the rebuilt site).
