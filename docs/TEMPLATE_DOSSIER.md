---
owner: chat "<chat name>"
scope: <one line: what this file covers and what it does not>
status: draft            # draft | stable | obsolete
last_review: YYYY-MM-DD
cap: 15 KB               # above this size, split the file
---

# <Title>

> Template for every `.md` file under `docs/`. Keep the front matter above (the four fields are
> checked by `tools/docs_check.py`). Delete this note and the guidance lines in italics.

Rules for writing (valid for all files):
- English. Present tense. State what is true now; do not tell the story of how it became true.
- History goes to `docs/DECISIONS.md` as one line (date, chat, summary, link). No "decision of
  2026-12-05" headings in reference files.
- Facts of the schema stay in the comments of `schema.sql`: link to the table, do not copy it.
- Mark evidence where it matters: VERIFIED (read in a source) / INFERRED / TO VERIFY.
- A row is TESTED only after the review of Rule T (`docs/rules/rule-t.md`); the dossier lists the entries not yet reviewed under it.
- A contradiction found is not resolved silently: put it under "Open questions" and tell the user.
- Shared-file protocol applies (md5 check, `.new` + `os.replace`, never force).

---

## System dossier (docs/systems/<system>.md) - sections

### 1. State
*Two to five lines: what is in the database for this system, what is missing, last build checked.*

### 2. Live decisions
*One bullet per rule that is true now (present tense), with the code of the decision in
DECISIONS.md, e.g. `(D-0123)`.*

### 3. Open questions
*Real open points only, each with: question, what blocks it, who can answer.*

### 4. Analyses and sources
*Links (relative paths) to the analysis files, dumps, test results, tools. One line each: what it
contains, owner, state (current / superseded).*

### 5. Data and generators
*Which files feed the database (`data/...`), id blocks used, the tests that cover the system.*

---

## Reference file (docs/schema/, docs/rules/, docs/site/) - sections

### Scope
*What this file defines and where its neighbours are.*

### Rules / definitions
*Normative text, one topic per file, present tense.*

### See also
*Links to related docs and to the tables in `schema.sql`.*
