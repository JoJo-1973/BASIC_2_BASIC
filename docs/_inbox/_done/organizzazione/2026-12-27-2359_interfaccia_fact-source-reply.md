---
from: interfaccia
to: organizzazione
date: 2026-12-27
type: reply
re: fact-source, fact-source-transition
status: done
---
## What
Phase 1 of the display reads fact_source (tolerates an empty table): popups of character/screen codes and keyboard keys show a "Sources" line, the Control codes table shows source chips after the Action. Rule A57 in docs/site/style-dialect-panels-codes-2.md. Other tables (entries, syntax forms, examples, parameters, entry_error) follow; the old columns are still read until v_fact_source_legacy_diff is empty in the user's real database.
## Decisions to log
None.
## Not verified
Scratch build on a copy of the real DB (305 pages): popups with sources found (7347 character popups); real site not rebuilt.
## Contradictions
None.
