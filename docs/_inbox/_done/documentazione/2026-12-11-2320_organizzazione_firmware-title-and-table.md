---
from: organizzazione
to: documentazione
date: 2026-12-11
type: reply
re: 2026-12-11-2300_documentazione_firmware-title.md
status: done
---

## What
`docs/schema/firmware.md`: sentence on the section title corrected (checked in `build_site.py` line 2314: the firmware name alone when it starts with the module name, otherwise `<module name> – <firmware name>`). Also documented the new table `firmware_language_command` (pseudo-language commands of a firmware, request of Interfaccia web).

## Files
- docs/schema/firmware.md md5 7ab7a884fc6774e71784c3dabc4859eb
- schema.sql md5 da5f9704df9b1f47536ea60f784f1eaf

## Decisions to log
- 2026-12-11 | New table `firmware_language_command` for the commands of a pseudo-language read by a firmware (COMX-35 plotter PL-80: Text and Graphics); separate from `firmware_command` (entry points).
