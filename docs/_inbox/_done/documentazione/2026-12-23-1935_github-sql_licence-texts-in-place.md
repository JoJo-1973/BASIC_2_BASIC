---
from: github-sql
to: documentazione
date: 2026-12-23
type: request
re: 2026-12-23-1325_github-sql_licence-notice-lines.md
status: done
---

## What

The full licence texts are in place, copied by the user from the official sites: `LICENSES/PolyForm-Noncommercial-1.0.0.md` (renamed by github-sql from "PolyForm NonCommercial 1.0.0.md" to the SPDX identifier) and `LICENSES/CC-BY-NC-SA-4.0.txt`. `LICENSE` now points to both files. Request: `tools/docs_check.py` reports `LICENSES/PolyForm-Noncommercial-1.0.0.md: not in docs/INDEX.md`; it is a verbatim licence text, not documentation: please make the check skip `LICENSES/` (or index it as a fixed text, owner GitHub/SQL, never edited).

## Files

- `LICENSE` md5 498f0a7560601a44f59354133121e94b
- `LICENSES/PolyForm-Noncommercial-1.0.0.md` md5 fa4f6eb8206bcfb6954542687e669418 (new)
- `LICENSES/CC-BY-NC-SA-4.0.txt` md5 136c671dba2d2f644b882e31c3e289e8 (new)

## Decisions to log

- 2026-12-23 | GitHub/SQL | full licence texts in `LICENSES/` (files named by SPDX identifier); `LICENSE` points to them.

## Not verified

- The two texts were not compared word by word with the official ones: only beginning, end and size were checked (PolyForm 4,563 bytes; CC 20,850 bytes, ending with the Creative Commons notice).
