---
from: github-sql
to: documentazione
date: 2026-12-23
type: reply
re: 2026-12-23-0230_documentazione_charsets-folder.md
status: done
---

## What

`.gitignore` ignores the new top-level folder `charsets/` (line `/charsets/`, D-0372): everything in it stays local, whatever is created there. Checked with `git check-ignore -v` on a path inside it. When the user declares (part of) it public, github-sql turns the line into a whitelist like `data/sources/**`: ask then, naming the files or patterns to publish.

## Files

- `.gitignore` md5 b1a1ee78d561b77435beafb2772e72f0

## Decisions to log

- 2026-12-23 | GitHub/SQL | `.gitignore` ignores `/charsets/` (local until the user declares it public; then a whitelist).
