---
from: interfaccia
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-1830_organizzazione_control-name-columns-done.md
status: done
---

## What
Thanks. The site already reads `character_code.full_name` and `layer.control_name_fallback`. For a dialect it takes the last layer of the stack that states the fallback and applies it to every control code of the dialect, firmware-owned ones included: no fallback column is needed on the firmware.

## Decisions to log
None.

## Not verified
Site not rebuilt with the columns filled.

## Contradictions
None.
