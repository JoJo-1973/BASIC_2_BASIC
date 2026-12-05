---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Project rules: repository, language, schema rules, web interface, goals; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Project rules: repository, language, schema rules, web interface, goals

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 4,5,6,7,8,9,10,11,19,20; phase 3 consolidates -->

## Repository (decision)

- The working folder is a Git repository, published on GitHub (being made **public**, so that GitHub Pages is free): `https://github.com/JoJo-1973/BASIC_2_BASIC` (branch `main`).
- Commits and pushes are made by the editor with **GitHub Desktop** (Commit to main, then Push origin). Disconnect the database in Letos before committing.
- **Everything is versioned**, generated files included (`basic2basic.db`, `site/`, `data/*.sql`). `.gitignore` excludes only `__pycache__/`, `*.pyc` and the SQLite temporary files (`*.db-journal`, `*.db-wal`, `*.db-shm`); `.gitattributes` normalizes the line endings of text files and marks `*.db` and `*.png` as binary.
- **Online site** (decision): the static site is published with **GitHub Pages** from the `main` branch, root folder, at `https://jojo-1973.github.io/BASIC_2_BASIC/site/`, so it can be tested from any machine. An empty `.nojekyll` file in the root stops GitHub from processing the files with Jekyll. Pages serves the committed `site/`: rebuild the site and push it to update the online version.
- `README.md`: short discursive presentation of the project with the link to the online site.
- To check before going public: `data/sources/` contains third-party material (manual PDFs, `teletype.ttf`, character set and keyboard images) that would become publicly downloadable.

## Project language (decision)

- **The project language is English: all texts are produced in English.**
- This covers the database contents (descriptions, notes, names, examples, messages), the schema identifiers (tables, columns, views, fixed values), file and folder names, scripts, the site and the documentation.
- Status: **done**. Everything was translated on 2026-11-21, including the schema identifiers (`voce` → `entry`, `parola_chiave` → `keyword`, `TOTALE`/`PARZIALE` → `FULL`/`PARTIAL`, ...). The Italian files were removed.
- Checked after the translation: the English database has the same tables, rows and non-text values as the Italian one, and the site has the same pages with the same HTML structure.

## Schema rules (decision)

- **All tables are `STRICT`**: every `CREATE TABLE` ends with `) STRICT;`. SQLite then rejects values of the wrong type instead of silently accepting them.
- Allowed column types: `INTEGER`, `REAL`, `TEXT`, `BLOB`, `ANY`. No `VARCHAR`, `BOOLEAN`, `DATE` and the like: yes/no values are `INTEGER` with `CHECK (x IN (0,1))`, dates are `TEXT` (ISO format) or `INTEGER`.
- `STRICT` cannot be added to an existing table: the table must be recreated. Structural changes are therefore made in `schema.sql`, then the database is rebuilt with `build_database.py`, not by hand in Letos.
- **Foreign keys**: enabling them is not stored in the file, it must be requested on every connection with `PRAGMA foreign_keys = ON;` (already in `schema.sql` and `build_database.py`). In Letos it can be checked with `PRAGMA foreign_keys;` (it must return 1).
- Status: **done**. All tables of `schema.sql` are `STRICT`. Checked that text in an `INTEGER` column (e.g. `machine.year`) is rejected.
- **Evidence** (decision): tables whose facts can be wrong have a column `evidence`: `MANUAL` (stated by a source, not tested), `TESTED` (checked on the machine or an emulator), `INFERRED` (deduced, e.g. proposed by Claude: neither stated nor tested), NULL (not assessed yet). Tables: `parameter`, `parameter_limit`, `allowed_value`, `syntax_form` (returned range and description), `character_code`, `variable_layout_field`, `program_layout_field`, `memory_area`. Examples, features and errors keep their `verified` flag. An error that comes from `parameter.error_code` counts as verified only if the parameter is `TESTED`.
  ZX80 (`data/zx80.py`): parameters with facts `MANUAL` by default (`ev=` in the parameter dict overrides it: CHR$ n and RND n `TESTED`), parameters without facts NULL; forms with a returned range `MANUAL` (`F(..., ev=...)`: the relational operators, -1/0, `TESTED`); character codes `MANUAL` except 1, 212 and 118 `TESTED`; memory rows follow `MEMORY_EVIDENCE` (`MANUAL`: from the manual, not yet checked on an emulator).
- **Open questions in the database** (decision): `open_question` (layer or machine, position, Markdown text, `resolved`, notes) holds the things to do that are not tied to one row. ZX80: `OPEN_QUESTIONS` in `data/zx80.py` (the `original_syntax` check against the printed manual). A closed question stays in the table with `resolved` = 1 and the answer in `notes` (so the history is kept); an open one has `resolved` = 0.

## Web interface (decision)

- The site is **for reference only**; the data is updated only from Letos, by a **single editor**.
- Approach: **static site generated by Python** (Jinja2 templates).
- Each entry page already contains the equivalents in the other dialects, including the actions with no equivalent; search uses a JavaScript index.
- `render_syntax.py` is reused as a module by the generator.
- Alternative for a free-form translator: sql.js (SQLite in WebAssembly) in the browser.
- The site is developed in a separate chat.

## Goals

1. Choose a **machine**, see its **dialects** and read their entries like a reference manual.
2. Rich entries: type, syntax, tokens, abbreviations, parameters, examples, sources.
3. A **translator** that finds equivalences between dialects, which are almost never 1:1.
4. **Rebuild the syntax** of each form from the definition of its parameters.
5. Querying from a web interface.
