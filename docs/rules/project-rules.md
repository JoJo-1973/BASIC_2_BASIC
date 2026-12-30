---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: project rules: repository, language, schema rules, web interface, goals; consolidated 2026-12-06 (dates and "done" statuses moved to DECISIONS.md)
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Project rules: repository, language, schema rules, web interface, goals

## Repository

- The working folder is a Git repository, published on GitHub (**public**, so that GitHub Pages is free): `https://github.com/JoJo-1973/BASIC_2_BASIC` (branch `main`).
- Commits and pushes are made by the editor with **GitHub Desktop** (Commit to main, then Push origin). Disconnect the database in Letos before committing.
- **Versioned**: everything except the lines of `.gitignore`: `__pycache__/`, `*.pyc`, the SQLite temporary files (`*.db-journal`, `*.db-wal`, `*.db-shm`), `_preview/`, the Apple I ROM images folder of tools/6502 (local only) and most of `data/sources/`. Generated files are versioned (`basic2basic.db`, `site/`, `data/*.sql`). `.gitattributes` normalizes the line endings of text files and marks `*.db` and `*.png` as binary.
- **Online site**: the static site is published with **GitHub Pages** from the `main` branch, root folder, at `https://jojo-1973.github.io/BASIC_2_BASIC/site/`, so it can be tested from any machine. An empty `.nojekyll` file in the root stops GitHub from processing the files with Jekyll. Pages serves the committed `site/`: rebuild the site and push it to update the online version.
- `README.md`: short discursive presentation of the project with the link to the online site.
- **`data/sources/`**: third-party material (manuals, scans, ROM images, listings, fonts, programs, images by others) stays local; public are only the files the generators read and the project's own work, listed as a whitelist in `.gitignore`. Rules, folder by folder: `data/sources/README.md` (owner: chat GitHub/SQL). A new file there stays local unless its name matches the whitelist.

## Project language

- **The project language is English: all texts are produced in English.**
- This covers the database contents (descriptions, notes, names, examples, messages), the schema identifiers (tables, columns, views, fixed values), file and folder names, scripts, the site and the documentation.
- Schema identifiers are English too (examples: `entry`, `keyword`, `FULL`/`PARTIAL`).

## Schema rules

- **All tables are `STRICT`**: every `CREATE TABLE` ends with `) STRICT;`. SQLite then rejects values of the wrong type instead of silently accepting them.
- Allowed column types: `INTEGER`, `REAL`, `TEXT`, `BLOB`, `ANY`. No `VARCHAR`, `BOOLEAN`, `DATE` and the like: yes/no values are `INTEGER` with `CHECK (x IN (0,1))`, dates are `TEXT` (ISO format) or `INTEGER`.
- `STRICT` cannot be added to an existing table: the table must be recreated. Structural changes are therefore made in `schema.sql`, then the database is rebuilt with `build_database.py`, not by hand in Letos.
- **Foreign keys**: enabling them is not stored in the file, it must be requested on every connection with `PRAGMA foreign_keys = ON;` (already in `schema.sql` and `build_database.py`). In Letos it can be checked with `PRAGMA foreign_keys;` (it must return 1).
- **Evidence** (this paragraph is the ONE source text: PROJECT.md and the site point to it): the tables that hold facts that can be wrong have a column `evidence` (the list is in `schema.sql`, not copied here; it includes firmware, machine, glyph, feature, example, entry_error, error_rule and many more): `MANUAL` (stated by a source, not tested), `TESTED` (checked on the machine or an accepted emulator, only after the review of Rule T, `docs/rules/rule-t.md`), `INFERRED` (deduced, for example proposed by Claude: neither stated nor tested); a static fact of a dump (tokens, strings, error texts, tables, addresses, codes, bitmaps) is MANUAL when the dump's md5 is in the source and a re-runnable script compares it with the database, while behaviour stays INFERRED until a manual or a test (D-0449). The register of the sources (table `source`: structure, closed list of `kind`, check `python tools/sources_check.py`) belongs to the chat Organizzazione; each system chat writes the rows of its own id block. The source of every fact is in `fact_source` (see `docs/rules/data-generators.md`); a MANUAL row has at least one source. Every row written has an evidence: no NULL is left (D-0419); NULL only where a value does not apply. The three values say where a fact comes from, not a scale of reliability, and there is no extra value for machine against emulator tests (D-0423); results of an internal emulator stay INFERRED. every table with an `evidence` column also has `verified` (0/1, NOT NULL, default 0; D-0483): only the user decides `verified = 1`, and only the chat Organizzazione writes it, at the user's request, in `data/verified.csv` (columns table, key, evidence at the time, date, note), applied last by `build_database.py` through `tools/verify.py` (`add TABLE KEY...`, `list`, `check`); a row is keyed by its id and by a fingerprint of its content (every column except id, verified and notes), so a row whose evidence changed or whose id shifted is reported as stale and not applied (a chat that re-keys its ids asks Organizzazione to re-key the CSV), a missing row is reported; every other chat writes 0 and never sets 1 in a generator (D-0417, D-0528). Structural and taxonomy tables (dialect, layer, charset, source...) have neither; the lineage has `status`. The site explains evidence and verified (indicator with popup and an explanation page). An error that comes from `parameter.error_code` counts as verified only if the parameter is `TESTED`. The ceiling of the evidence of a fact (table nature, `machine.test_means`, `test_limit`) is in `docs/schema/evidence-ceiling.md`.
- **Open questions in the database**: `open_question` (layer or machine, position, Markdown text, `resolved`, notes) holds the things to do that are not tied to one row. A closed question stays in the table with `resolved` = 1 and the answer in `notes` (so the history is kept); an open one has `resolved` = 0.

## Web interface

- The site is **for reference only**, with a **single editor**. Data are edited only in the generators `data/*.py` (and `schema.sql`, `data/base.sql`); Letos is used **only to consult** the database (decision of the user, 2026-12-06): a change made in Letos is lost at the next rebuild.
- Approach: **static site generated by Python** (Jinja2 templates).
- Each entry page already contains the equivalents in the other dialects, including the actions with no equivalent; search uses a JavaScript index.
- `render_syntax.py` is reused as a module by the generator.
- Alternative for a free-form translator: sql.js (SQLite in WebAssembly) in the browser.
- The site is owned by the chat "Interfaccia web".

## Goals

1. Choose a **machine**, see its **dialects** and read their entries like a reference manual.
2. Rich entries: type, syntax, tokens, abbreviations, parameters, examples, sources.
3. A **translator** that finds equivalences between dialects, which are almost never 1:1.
4. **Rebuild the syntax** of each form from the definition of its parameters.
5. Querying from a web interface.

## Growth of the documentation and loss of memory

The goal is that nothing known is lost and that a new chat finds it by reading `PROJECT.md`.

- Size caps (front matter `cap`): 15 KB per file, 40 KB for `docs/DECISIONS.md`, 15 KB for `PROJECT.md`. `python tools/docs_check.py` fails over the cap and warns from 80 % of it (and when `last_review` is older than 120 days). A warning is the moment to plan the split, not the moment to cut.
- A file over its cap is split by topic by its owner; the part that leaves is a new file in the index, never a deletion. Text that is no longer true is archived in `docs/archive/` with the date in the name, not deleted (deletion needs the user's confirmation).
- Decisions: `docs/DECISIONS.md` keeps the newest ones; when it passes 12 KB Documentazione moves the oldest to the topic file they belong to in `docs/decisions/` (process, schema, schema-entries-and-types, schema-editing-characters, schema-editing-characters-2, schema-editing-characters-3, schema-editing-characters-4, evidence-and-review, schema-features-and-sources, schema-sources-keyboards, site-evidence-ceiling, rights, site, site-entry-page, site-panels, site-panels-2, systems, systems-2, taxonomy, tests; a topic file that reaches 80% of its cap is split like this one). Nothing is archived while it is in force: archiving takes a decision out of the reading, so only superseded or duplicated decisions go to `docs/archive/DECISIONS_superseded_*.md`, with the decision that replaces them (the user confirms). Numbers are never reused; `tools/docs_check.py` checks that every number is in exactly one file.
- Inbox: read messages go to `docs/_inbox/_done/<slug>/`; when a `_done` folder holds more than 50 files, Documentazione archives the oldest in one file with the user's confirmation.
- What lasts goes into a dossier or a reference file, not into a message and not into a chat: a decision or a finding that exists only in a message or in a chat is lost.
- Every reply to the user that closes work ends with the report to Documentazione (see `PROJECT.md`); Documentazione checks the inbox, `docs_check.py` and the index at the start of each of its chats.
- The folder is a git repository: commits are the safety net of all documents. The user (or GitHub/SQL) commits after each reorganization; a file that is not committed has no history.
- A fact in two files drifts: keep it in one file and point to it from the other.

