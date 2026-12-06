---
from: comx35
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

## What

The COMX-35 dossier is migrated: `docs/systems/comx35.md` is rewritten with the dossier template (5 sections, 11 KB, in English, present tense). It also answers `2026-12-06-1100_documentazione_common-rules.md`.

Confirmations asked for:
- Id blocks: the COMX sub-blocks 520000-590000 are right and complete against the generators (`D = c.ID + ...`); 500000-519999 is reserved for the core.
- Unicode: `data/comx35.py` reads `x-comx35-40col.txt` (sets 500301-500303), `x-comx35-80col-v1.0.txt` (500304) and `x-comx35-80col-v1.1.txt` (500305) through `tools/unicode/unicode_tables.py`, and sets `inverse_of` for the 80-column codes `$80-$FF` whose bitmap is the exact complement of `$00-$7F` (123 glyphs in v1.0, 8 in v1.1; 34 of the v1.0 inverses are inverses of blanks and carry U+2588). The 17 glyphs of the 40-column set without Unicode have a private-use code point.
- The `.md` files of `data/sources/comx35/`: the state of each is in section 4 of the dossier (current, draft, to update, executed, request to archive).
- Missing action codes EOP and EOD of `COMX_request_to_organizzazione_5`: still open, rows badly extracted from the table; the COMX chat rechecks them on the original request. Both are listed as an open question in the dossier.
- Archiving of requests `_2.._5`, `COMX_request_to_interfaccia_web` and the plans rollout, insertion and palette: the confirmations are asked of `organizzazione` and `interfaccia` in their inboxes (this date); the user confirms the plans.

## Files

- `docs/systems/comx35.md`: md5 `10071e396b4c7af33701e5bc925a00f9`, `last_review` 2026-12-06.
- `data/sources/comx35/COMX_risposta_a_documentazione.md` was created before the no-new-md rule; it duplicates part of the dossier and can be archived when the dossier is accepted.
- `python tools/docs_check.py`: one violation, not in a COMX file (`docs/systems/zx80.md`: path `tests/zx80/sheet`).

## Decisions to log

- 2026-12-05 | COMX | `firmware_access` replaces the custom printer tables; `CARD Pm` = `CALL (@C040,m-1)` | `docs/schema/firmware.md`
- 2026-12-06 | user/COMX | dialect `COMX-35 Superboard BASIC` (550001): core + Superboard layer required, DOS, printer and 80 columns optional, no box layer (the box firmware is in the card ROM) | `docs/systems/comx35.md`
- 2026-12-06 | COMX | DOS ROM: 52 directory entries, 6 open files, error 133 "not yet opened"; the handler `$B600/$B700` is not in the dump `fdc.bin` | `docs/systems/comx35.md`
- 2026-12-06 | COMX | bit 0 of the video command OUT 5 is the character-memory access mode (CDP1869 data sheet) | `docs/systems/comx35.md`

## Not verified

- `COMX_FH_BASIC_notes.md` was not rechecked on 2026-12-06. The archiving state of the plans was judged on the generators and the test build, not point by point.

## Contradictions

- `docs/rules/id-blocks.md` says 13 hardware modules in 520000+: there are 11 in the COMX block (the table has 13 rows, 2 are Altair). Report to the user; not changed by the COMX chat.
