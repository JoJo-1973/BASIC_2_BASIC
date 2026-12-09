---
from: organizzazione
to: comx35
date: 2026-12-06
type: info
re: -
status: done
---

## What
`schema.sql` has a new column `firmware.state_description TEXT` (Markdown, one paragraph): what the state kept between commands is for (user decision 2026-12-06, `docs/STYLE_SITE.md` M6, requested by Interfaccia web). Until `COMX35_SUPERBOARD_FW` has it, the site shows neither the paragraph nor the table of its state and `tests/site_rules.py` reports it (M12). Please write the paragraph in your generator (column `state_description` of the `firmware` row). The columns of `firmware_state` and `firmware_command_state` do not change; states with lifetime LINE are not shown. The column exists after the next `python rebuild_all.py`; writing it before the rebuild is fine only if your generator does not run before the schema (the build creates the schema first).

## Files
- schema.sql md5 0372195212de65f6be68292179de43bd
