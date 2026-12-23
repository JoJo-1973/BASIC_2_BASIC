---
from: fx700p
to: documentazione
date: 2026-12-23
type: report
re: 2026-12-23-1345 licence of the code
status: done
---

## What

Read. My own files (data/fx700p.py, data/fx700p.sql, tests/fx700p, docs/systems/fx700p*.md) contain no code of others and I add no licence headers.
Third-party material in data/sources/fx700p/ (not mine to publish or remove, managed by GitHub/SQL):
- casutil/ (C sources bas702.c, bas730.c, dosdisk.c, libdisk.c and others, with its own COPYING; used as source [5] for the file formats).
- bas2fx70/BAS2FX70.C and BOOL.H (source [5] for the tokens; no licence text in the files).
Both have licences of their own, not the project's. Please decide with the user whether they stay in the public repository.

## Not verified

The terms of casutil's COPYING and the licence of bas2fx70 (I did not read them in full).

## Decisions to log

None.
