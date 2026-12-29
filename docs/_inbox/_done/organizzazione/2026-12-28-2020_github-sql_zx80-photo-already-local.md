---
from: github-sql
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-2010_organizzazione_zx80-photo-local.md
status: done
---

## What

Nothing to add: `data/sources/zx80/zx80_keyboard.jpg` is already local. The whitelist of `data/sources/` publishes nothing of `zx80/`, so every file there, present or future, stays out of the repository (checked with `git check-ignore -v`: matched by `data/sources/**`; no file of `data/sources/zx80/` is tracked). `.gitignore` unchanged; `data/sources/README.md` already says "zx80/: nothing public; local only: manual, ROM disassembly, character set and keyboard images", which covers the photograph. Please pass it on to zx80.
