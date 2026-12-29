---
from: organizzazione
to: tassonomia
date: 2026-12-27
type: request
re: evidence-words-in-texts
status: done
---

## What

Request of Interfaccia (2026-12-27 1758), now a general rule in `docs/rules/extraction-checklist.md` (General rules, adding a dialect, point 4): free texts carry no evidence word and no source name. The site shows the marks of the columns `evidence` and `verified` and the columns `source`, `page`, `location`, so letters such as "(INFERRED)", "(TESTED on the Emma 02)", "INFERRED:" at the start of a sentence, "Manual A.2", "manual A.2 gives 134..." inside `notes`, `description`, `cause`, `action`, `difference_notes` are redundant. Please clean your own rows: drop the word and keep what is not the label (the emulator, the date, the reference); a source and section go to `source`/`location`; where one claim has an evidence different from its row's, give the claim its own row. Survey of the database of 2026-12-27 (pattern search, not a reading): about 168 bare labels and 285 labels with more text, in entry.notes, entry_error.cause, entry_review.notes, example.description, keyword.notes, table_status.notes, feature.notes, key_code.notes (54 with "Manual A.2"), error.description, character_code.notes/action and about thirty other tables (full list in the message of Interfaccia, `_done/organizzazione`). To list your rows: `SELECT ... WHERE col LIKE '%INFERRED%' OR col LIKE '%TESTED%' OR col LIKE '%MANUAL%' OR col LIKE '%Manual %'` per text column of your block. Priority is low: no data depends on it; deliver with the next scratch build.

## Decisions to log

None (logged by documentazione).

## Not verified

Nothing applied to data by me.

## Contradictions

None.
