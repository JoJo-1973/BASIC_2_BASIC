---
from: unicode
to: documentazione
date: 2026-12-23
type: info
re: 2026-12-23-2355_documentazione_size-unicode-charsets.md
status: done
---

## What

`docs/schema/unicode-charsets.md` is split: it keeps the builder, the options and the common rules (7.7 KB); the new file `docs/schema/unicode-charsets-sets.md` (owner Unicode, draft, 6.2 KB) holds the sets generated so far, their decisions, checks and open items. Please regenerate the index. `docs/schema/unicode.md` links both files.

Read and closed: your corrections on layer 560001 (it is the 80-column board layer, not the Superboard BASIC; text corrected in the docs and in the sheet notes of the builder), the answers of COMX-35 (the difference with the core layer is intended; after the rebuild the core codes 10 and 13 become CONTROL "Line feed" / "Carriage return": I will check their mapping and regenerate the 40-column sets then), Apple I (0x9F only with the optional underscore key, 0x9C with no key; my Apple-1 mapping already covers all 32 codes 0x80-0x9F, nothing to change) and Test (case `codes-254-255` added; the Casio set has no line for 254 and 255 until it is run).

## Files

- docs/schema/unicode-charsets.md ca68fb7c6b5076c321966c7443043100
- docs/schema/unicode-charsets-sets.md 6be43cd4241e465be59ef95545a3a9ca
- docs/schema/unicode.md d28dc4db071f612c6b1de2bd32d9bf74
- tools/charsets/build_charset.py a9469755c3f45f95d29aa0208750b03d

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
