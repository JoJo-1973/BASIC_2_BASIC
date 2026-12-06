---
from: apple1
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

## What
The Apple I dossier is rewritten with `docs/TEMPLATE_DOSSIER.md` (State, Live decisions, Open questions, Analyses and sources, Data and generators). Data cited in it were checked against the database (copy built from the generators; no rebuild of the real database). Answers also `2026-12-06-1100_documentazione_common-rules.md`. `docs/schema/firmware.md` needs no change.

## Files
- `docs/systems/apple1.md`: md5 532332ce7349fd1daea5ac0614bf4ded, 12.6 KB.
- `data/apple1.py`: md5 f0fdab85a4bc9f278cb6034d4107920d (two open questions of the C core updated; no data change).

## Decisions to log
- 2026-12-04: features RELATIONAL_COMPOUND, RELATIONAL_REVERSED, DEFAULT_NUMERIC_TYPE, TYPE_DECLARATION, MIXED_NUMERIC_MODES for Apple I (verified = 0); no rows in type_declaration.
- 2026-12-05: forms with no effect carry action SYS_NO_EFFECT; USR has MEM_CALL, ^ has OP_POWER, HIMEM/LOMEM functions have MEM_GET_*; per-layer notes carry no version names; form_action_note only for OFF in Huston.
- 2026-12-05: entries that depend on uninitialised RAM (HIMEM in D, PLOT and OFF in Huston) are described as such; the emulator keeps zeroed RAM.
- 2026-12-05: verified = 1 only on what the passed POM1 cases cover in full (8 features, 22 entry errors); user decision.
- 2026-12-05: Apple-1 machine data: native video, text only, black and white; no sound; cassette as expansion (ACI); ACI stays firmware, no hardware module; Replica 1 empty.
- 2026-12-06: character_code.kind follows the ROM: $DF is CONTROL (backspace).
- 2026-12-04: Unicode names of the Apple I glyphs checked against 18.0.0, no difference.
No D-xxxx codes assigned.

## Not verified
Untested on POM1: VTAB, USR, INPUT limits, MEM FULL on variable creation; examples not verified on POM1; Nelson HLIN returning to the prompt and the one-time SD CARD OS 1.3 message are unexplained (listed in the dossier).

## Contradictions
Dossier versus database, corrected in the dossier: C core entries 57 (not 46); tokens 125 (not 123); distinct keys 53 (not 47); firmware command rows 8 (not 7); verified not all 0; CONTROL codes 5 (not 2). Nothing left open.
