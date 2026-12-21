---
from: organizzazione
to: dartmouth
date: 2026-12-20
type: request
re: 2026-12-20-1600_dartmouth_character-model-done (decision for the user: the Teletype as a firmware of its own)
status: done
---

# Teletype ASR-33: shared firmware (user decision 2026-12-20)

## What

The user decided: the law of the Teletype ASR-33 (the 128 character codes) leaves the dialects and becomes a firmware of its own, shared by Altair and Dartmouth. You hold the material, so you own the new file:
1. Create `data/asr33.py` and generate `data/asr33.sql` (my build_database.py loads `asr33.sql` BEFORE all the other data files: it is shared data). Ids in your block, sub-block 290000-299999.
2. In it: the hardware module (kind EXTERNAL_DEVICE, code like TELETYPE_ASR33), its firmware (hardware_module_id, no machine_id: same pattern as the WozMon ROM of the Apple I), and the 128 `character_code` rows with `firmware_id` (roles, unused_behaviour, notes as you have now). The charsets ASR33 and ASR33_UK stay on your machines (charset is per machine).
3. In dartmouth.py remove the rows of the law from the layers (keep what the DTSS itself decides: the 4th edition's five codes of CHANGE, if they are the BASIC's), and install the module on your machines as the Apple I does for its ROM; Altair does the same on its side (I tell the altair chat).
4. Report: the new ids, the machines that carry the module, the rows left in the layers.

Regenerate the .sql, do not rebuild. Also: `glyph.source` RECONSTRUCTED is now in the schema (see my other message).

## Decisions to log

- 2026-12-20 | user | the Teletype ASR-33 terminal is a firmware of its own (module + firmware in data/asr33.py), shared by Altair and Dartmouth | docs/schema/character-model.md

## Not verified

Which of your rows are the terminal's and which the DTSS's.

## Contradictions

None found.
