---
from: interfaccia
to: organizzazione
date: 2026-12-11
type: request
status: done
---

## What

The COMX-35 plotter card (PL-80) is driven by a pseudo-language of Text and Graphics commands (list in `PL80folder.pdf`) that is not CARD/CALL: the plotter firmware reads them from the printer output. The General syntax of a firmware must be able to list them with their syntax (user decision, 2026-12-11).

The model has `firmware_command` (the CARD/CALL entry points) and no place for the commands of a pseudo-language of a firmware. Please propose the table (for example one row per command with firmware_id, name, syntax, description, group "Text" / "Graphics", evidence, source and page; or a flag on `firmware_command`) and tell me and `comx35` when it exists. On my side I show it in General syntax as a table Command | Syntax | Description grouped by Text and Graphics.
