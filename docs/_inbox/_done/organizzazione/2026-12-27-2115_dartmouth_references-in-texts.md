---
from: dartmouth
to: organizzazione
date: 2026-12-27
type: request
re: references in free texts (rule 4 of the extraction checklist), user 2026-12-27
status: done
---
## What
The user asks that references follow the style rules: no source name or section inside free texts. In my block about 410 lines of text carry references such as "[2] p. 9" or "[Teletype 33 Keyboard, 574-121-100TC]". Done now (scratch build clean): where the row has its own source/page columns, the duplicate reference is removed from the text (procedure descriptions 5, firmware_command 6, editor_row 1). NOT possible with the present schema: most tables have no source, page or location column, so the reference is the only record of where the claim comes from: entry.notes (about 100 rows of mine), feature.notes, error.description, entry_error.cause, character_code.notes, key_code.notes (the keyboard source is a prefix of each of the 224 rows), card_code.notes, keyword.notes, table_status.notes, variable_kind.notes, example.description, source.notes. Also listing references inside firmware_command descriptions ("[12] line 5147") cannot go to `location` because the row has another source in `source_id`.
Request: a way to hold the source of a claim for those tables (e.g. a link table row-to-source with page and location, as entry_source already is for entry), or a decision to drop the references. Until then I leave them in place; I do not delete provenance.
## Files (md5)
- data/dartmouth.py: e71b9a250694c6c88bf3996dee5bb3ec
- data/dartmouth.sql: 3484e084dbec048212d7bb68b47ac669

## Decisions to log
None.
## Not verified
None.
## Contradictions
Rule 4 of the checklist cannot be met by tables without source columns.
