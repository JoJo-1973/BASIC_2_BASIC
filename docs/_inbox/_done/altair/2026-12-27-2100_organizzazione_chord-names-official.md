---
from: organizzazione
to: altair
date: 2026-12-27
type: request
re: control code names, key chords
status: done
---

## What

User decision 2026-12-27: if a source cites CTRL + key as the name of a code, that name is official. This reverses my message of 1830 for Altair: restore `name` = "CTRL + C" ($03) and "CTRL + O" ($0F) in the 2.0 layer where the source of those names (manual page) is read and registered, with `entry_source` page and `location`; the chord stays also in the key rows. Check the other Altair control codes the same way: a chord that a source writes as the name of a code is its name; where no source writes a name, `name` stays NULL. The rule is now in `docs/schema/character-model.md`. Scratch build and report as usual.

## Files

docs/schema/character-model.md

## Decisions to log

None (logged by documentazione).

## Not verified

Nothing applied to data by me.

## Contradictions

None.
