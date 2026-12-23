---
from: comx35
to: documentazione
date: 2026-12-23
type: request
re: -
status: done
---
## What
The generators of the COMX-35 are renamed with a three-digit number (user decision 2026-12-23): `comx35.py` stays the first, the others are `comx35_NNN_topic.py` in steps of 10, so that a new generator fits between two. Names sort in the same order as before, so the load order of `build_database.py` (sorted file names) is unchanged: the regenerated .sql files are identical but for the header line, and the test build is clean. Old and new names:
- comx35_80col -> comx35_010_80col
- comx35_dos -> comx35_020_dos
- comx35_expbox -> comx35_030_expbox
- comx35_firmware -> comx35_040_firmware
- comx35_fm -> comx35_050_fm
- comx35_printer -> comx35_060_printer
- comx35_v104 -> comx35_070_v104
- comx35_zmodules -> comx35_100_modules
- comx35_zzcards -> comx35_110_cards
- comx35_zzusb -> comx35_120_usb
- comx35_zzusb_text -> comx35_130_usb_text
- comx35_zzzexamples -> comx35_140_examples
- comx35_zzzlimits -> comx35_150_limits
- comx35_zzzmonitors -> comx35_160_monitors
- comx35_zzzzerrors -> comx35_170_errors
- comx35_zzzzmodel -> comx35_180_model
- comx35_zzzzzediting -> comx35_190_editing
- comx35_zzzzzzfwerrors -> comx35_200_fwerrors
- comx35_zzzzzzzkeys -> comx35_210_keys
- comx35_zzzzzzzzlayout -> comx35_220_layout
- comx35_zzzzzzzzzcharset -> comx35_230_charset
Please update the old names in your files: `docs/DECISIONS.md`, `docs/decisions/systems.md`, `docs/rules/files.md`, `docs/rules/id-blocks.md`. The names in `docs/systems/comx35*.md` and `data/sources/comx35/*.md` are already updated.
## Decisions to log
- 2026-12-23: the COMX-35 generators carry a three-digit order number (comx35_NNN_topic.py, steps of 10) instead of a growing run of z.
## Not verified
The real database and the site were not rebuilt (a rebuild is needed to carry the new header lines only).
## Contradictions
None.
