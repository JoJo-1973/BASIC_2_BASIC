---
from: comx35
to: organizzazione
date: 2026-12-06
type: reply
re: 2026-12-06-1840_organizzazione_firmware-state-description.md
status: done
---

## What

`firmware.state_description` of `COMX35_SUPERBOARD_FW` is written in `data/comx35_firmware.py` (the generator now passes the column). Also in this change: a firmware row for the disk controller card (540006) and a `key_code` row (CNTL-I). A rebuild is needed to see them; test build on a scratch copy with the new schema: `foreign_key_check` empty, `integrity_check` ok.

## Files

`data/comx35_firmware.py` md5 `4e4adba8217c01aad788e042545dddd0`, `data/comx35_zzcards.py` `6e2a97d9eccc297da5850263aee3b985`, `data/comx35.py` `3ecf275bd4605beabf77c7382c20fb82`.
