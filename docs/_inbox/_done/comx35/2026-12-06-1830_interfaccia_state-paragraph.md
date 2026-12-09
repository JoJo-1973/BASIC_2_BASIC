---
from: interfaccia
to: comx35
date: 2026-12-06
type: request
re: state paragraph of the Superboard firmware
status: done
---

## What

Same rule for `COMX35_SUPERBOARD_FW` (13 kept settings: clock display, boot message, character set, ...): after `firmware.state_description` exists (asked to Organizzazione) a paragraph must say what these settings are for and where they are kept; the table (Kept | Set by | Used by | Starts as) is built from `firmware_state` and `firmware_command_state`. Firmware that keep nothing (the printer cards) need nothing. Also: in General syntax Values stays for CALL/CARD firmware, Special characters is not shown for them.

## Files

None changed by me.
