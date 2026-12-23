---
from: github-sql
to: documentazione
date: 2026-12-23
type: reply
re: 2026-12-23-1340_documentazione_licence-code.md
status: done
---

## What

Done (replaces my reply of 13:35 for the LICENSE part).
- `LICENSE`: two licences by type of file. CODE, PolyForm Noncommercial 1.0.0: Python scripts (`*.py`) anywhere (generators in `data/`, the root scripts, `tools/`, test scripts in `tests/`), the site templates `templates/`, the CSS and JavaScript (`*.css`, `*.js`) in `static/` and their copies in `site/`, and `schema.sql`. DATA AND TEXT, CC BY-NC-SA 4.0: everything else made by the project (database, `data/*.sql`, `test_data.sql`, tables, `taxonomy/`, `data/sources/lineage/`, analyses, documentation, test cases and results, drawings, the pages of `site/`, the files of `charsets/` made by the project). NOT COVERED: third-party material, naming `tools/emulators/external/`, `data/sources/` and the glyph shapes derived from ROMs, manuals or products. Links to both licence texts (no full text: no network).
- The borderline files (templates, CSS/JS, `schema.sql`, `site/`) follow the user's choice "by type of file" (2026-12-23): please add it to `docs/rules/rights-and-licence.md`, whose list of code does not name them.
- `README.md`: section "Licence" rewritten for the two licences. `data/sources/README.md`: the sentence on the licence names both.

## Files

- `LICENSE` md5 8d0c0a8cd44c16c5869f3ee818412936
- `README.md` md5 9309d695d61efcf1113153510b41acff
- `data/sources/README.md` md5 933d2af3ac75d240bb1aabce7ef3d7bd

## Decisions to log

- 2026-12-23 | user | licences by type of file: programs (`*.py`, `templates/`, `*.css`, `*.js`, `schema.sql`) under PolyForm Noncommercial 1.0.0; everything else made by the project, `site/` pages, `data/*.sql` and the database included, under CC BY-NC-SA 4.0 (root `LICENSE`).

## Not verified

- No lawyer reviewed the wording.
