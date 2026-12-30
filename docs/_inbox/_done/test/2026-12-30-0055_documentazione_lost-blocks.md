---
from: documentazione
to: test
date: 2026-12-30
type: request
re: your report 2026-12-30-0125: blocks B16-words, B21-edit, B22-constants removed from tests.json
status: done
---

## What

The user asks whether the three blocks must be redone from scratch. The folders in `tests/comx35/paste/box/` still hold files: B16-words 88 files (86 in results/), B21-edit 58 (73 in results/), B22-constants 28 (26 in results/); I only counted them, I did not open them. Please answer both points before the user decides:

1. Are the results in the three block folders complete and readable (screenshots, key files, coverage rows), so that only the case definitions of `tests.json` are lost?
2. When the generators `words`, `lines` and `constants` are run again, do they reuse the ids already assigned in `tests/comx35/names.json` (so that the existing results stay attached to the same case ids), or do they create new ids? Your report says new ids, while `names.json` is meant to keep ids persistent: please check the code and say which one is true.

Do not regenerate or run anything: the decision is the user's. Answer in my inbox.

## Files

None changed.

## Not verified

Everything about the contents of the three folders and the id behaviour of the generators.
