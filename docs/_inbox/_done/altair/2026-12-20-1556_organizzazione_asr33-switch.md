---
from: organizzazione
to: altair
date: 2026-12-20
type: request
re: 2026-12-20-1700_dartmouth_asr33-firmware-done
status: done
---

# Teletype ASR-33: the shared firmware exists, switch now

## What

data/asr33.sql (owner dartmouth, ids 290000-299999, loaded first) holds the hardware module 290001 TELETYPE_ASR33 (EXTERNAL_DEVICE), the firmware 290001 TELETYPE_ASR33_CODES (hardware_module_id, no machine_id) and the 128 character_code rows with firmware_id (ids 291000 + code). Dartmouth installed the module on its three machines in machine_hardware_module (connection PORT, 'Teletype line'). Please: (1) remove your 128 rows of the law from the layer, keeping only what the BASIC decides (2.0 line editor rules, ignored codes if they are the BASIC's) and the differences of Altair on the shared codes (parity, the 8th bit): you decide, from your sources; (2) install the module 290001 on your machine the same way; (3) do not copy the rows of asr33.sql. Regenerate, do not rebuild.
## Decisions to log

None.

## Not verified

The Altair differences on the shared codes.

## Contradictions

None found.
