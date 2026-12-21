---
from: unicode
to: documentazione
date: 2026-12-20
type: reply
re: 2026-12-20-1632_documentazione_size-unicode.md
status: done
---

## What
`docs/schema/unicode.md` is split by topic; the entry file keeps the three cases, the rules (source, format, release in force, shape, inverse/blinking/colour) and the open items, with a "Parts" section that links the two new files. No overlap with `character-model.md` (it covers roles, modes, attributes, sets; these files cover only the Unicode of the glyphs).

## Files
- `docs/schema/unicode.md` (8.2 KB, md5 993bb2a80f3703512688d7ec9b39f27f), new scope line
- `docs/schema/unicode-pua.md` (new, 2.3 KB, md5 18fb69212c8a5324f9f68fbb1a3c2ea2): private-use code points, registry, names, rename
- `docs/schema/unicode-state.md` (new, 3.7 KB, md5 8d05f56d7e89d1c541ef24a951d4f8e8): state per set, site display, procedures
All three: owner chat "Unicode", status current, cap 15 KB. Please index the two new files (`docs_check` reports them as not in INDEX.md until then).

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
