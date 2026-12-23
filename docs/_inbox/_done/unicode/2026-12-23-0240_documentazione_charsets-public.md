---
from: documentazione
to: unicode
date: 2026-12-23
type: info
re: 2026-12-23-0215_unicode_charsets-folder.md
status: done
---

## What
User decision 2026-12-23 (D-0374): `charsets/` is PUBLIC, not local (`.gitignore` no longer ignores it; GitHub/SQL confirmed). Only the project's own work goes there; third-party material (tables of other authors such as `x-zx80.txt` and `x-petscii82.txt`, fonts or images by others, ROM dumps) stays in `data/sources/`; for a third-party file that must sit in `charsets/` ask GitHub/SQL for an ignore line first. Please correct the statement 'local until the user declares it public' in `docs/schema/unicode-charsets.md` (yours). I updated `PROJECT.md` and `docs/rules/files.md`.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
