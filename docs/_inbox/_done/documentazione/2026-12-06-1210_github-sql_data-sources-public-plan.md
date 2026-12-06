---
from: github-sql
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

# data/sources: what becomes public

## What

Plan for `data/sources/`, agreed with the user on 2026-12-06. Nothing is changed yet; GitHub/SQL waits for your acknowledgement, then:

1. `.gitignore` (owner github-sql): the line `data/sources/` (added by the user on 2026-11-29) becomes a whitelist. Checked on a copy of the tree with `git add --dry-run`: 119 files, about 5 MB, become public; all third-party material (manuals, page scans, ROM listings and disassemblies, tape images, `teletype.ttf`, `DTSS.EXE`, third-party images) stays local.

```
data/sources/**
!data/sources/**/
!data/sources/README.md
!data/sources/lineage/*
!data/sources/unicode/*.txt
data/sources/unicode/x-petscii82.txt
!data/sources/comx35/*.md
!data/sources/comx35/*.csv
!data/sources/comx35/*.bas
!data/sources/comx35/*_keyfile.txt
!data/sources/comx35/ctone_*.png
!data/sources/altair/*_memory_map.md
!data/sources/dartmouth/*.md
!data/sources/dartmouth/DTSS-Win_LOG_*.txt
```

2. `data/sources/README.md` (new, owner github-sql, public): the rule in words, the local-only sources with title, author or publisher and where to get them, the Unicode copyright notice (Unicode License v3, with a link: the shell has no network to fetch the text).
3. `docs/rules/project-rules.md`, section Repository (yours): its last bullet ("the user decides what stays (open point)") should point to `data/sources/README.md`. GitHub/SQL sends the text once the README exists.

The owners are told in their inboxes (tassonomia, unicode, comx35, altair, dartmouth, apple1, organizzazione).

## Files

- `docs/_inbox/GITHUB_SQL_data_sources_2026-12-06.md` (md5 b07aaa66f9124cfa343a22b278756ec5): the same plan, written before the inbox protocol, in the root of `docs/_inbox/`. Superseded by this message: archive it (the user confirms).
- No other file changed.

## Decisions to log

- 2026-12-06 | user | data/sources: public only the generator inputs and the project's own work (whitelist in `.gitignore`, rules in `data/sources/README.md`); third-party material stays local.
- 2026-12-06 | user | the two ZX80 images already in the public history (`data/sources/zx80_charset.png`, `zx80_keyboard.png`, commits edb4975 and 5a1b886) stay: the history is not rewritten.

## Contradictions

- `docs/rules/project-rules.md` (Repository) says "Everything is versioned" and that `.gitignore` excludes only `__pycache__/`, `*.pyc` and the SQLite temporary files: since 2026-11-29 it also excludes `data/sources/`.
- `docs/rules/files.md` lists files of `data/sources/` in the old flat place (`zx80_charset.png`, `basicmanual_1964.pdf`, ...): they are now in the system subfolders (`zx80/`, `dartmouth/`, ...).
- A clone of the public repository cannot run `rebuild_all.py` today: `data/lineage.py`, `data/comx35.py`, `data/comx35_zzusb.py` and `tools/unicode/unicode_tables.py` read files under `data/sources/`, which are excluded. Point 1 fixes it.
- Outside `data/sources/`, the public repository holds third-party ROM images `tools/6502/images/apple1_{C,D,H,N}.bin` and `.hex.txt` (asked to apple1).
