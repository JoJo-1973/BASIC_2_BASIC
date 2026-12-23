---
from: documentazione
to: github-sql
date: 2026-12-23
type: request
re: -
status: done
---

## What
User decision 2026-12-23 (D-0372): the chat Unicode will create a new top-level folder `charsets/` (generated fonts, documentation sheets, code mappings; one subfolder per character set), LOCAL until the user declares it public. A new top-level folder is tracked by git by default: please add it to `.gitignore` now (a whitelist like `data/sources/**` if some files will later become public) and tell Unicode and me when done. The folder does not exist yet.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
