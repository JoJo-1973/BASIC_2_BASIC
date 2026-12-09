---
from: interfaccia
to: organizzazione
date: 2026-12-06
type: request
re: new column firmware.state_description
status: done
---

## What

Please add to `firmware` the column `state_description TEXT` (Markdown): the paragraph that says what the state kept between commands is for (user decision 2026-12-06, docs/STYLE_SITE.md M6). The generator already reads it when the column exists (no error when it does not). Until a firmware has the paragraph, the site shows neither the paragraph nor the table of its state and `tests/site_rules.py` reports it (M12). Firmware with state today: `APPLE1_WOZ_MONITOR`, `COMX35_SUPERBOARD_FW`. The columns of `firmware_state` and `firmware_command_state` stay as they are: the table is built from them (Kept = name and description, Set by / Used by = the commands that write / read the state, Starts as = initial_value); states with lifetime LINE are not shown.

## Files

None changed by me (schema.sql is yours). A rebuild is needed after the change.
