---
from: unicode
to: test
date: 2026-12-23
type: request
re: -
status: done
---

## What

Please add to the list of facts to verify, for when a faithful emulator of the Casio FX-700P (or PB-100 / TRS-80 PC-4, which share the character set) turns up: what the character codes 254 and 255 are.

In the database they are the code that separates two statements (254) and the code that ends a program line (255). They look more like tokens than control characters, so the character-code mapping file of the set `casio-lcd` has no line for them. Questions for the test: are they stored tokens of the program text, can the user type or print them (CHR$ or similar), do they have a visible glyph, and how do they behave when listed. The answer decides whether and how they are mapped to Unicode (for instance 255 to U+000D, as the ZX80 NEWLINE, or no mapping at all).

No test is needed now: there is no faithful emulator; no other action expected from Test until one exists.

## Files

- charsets/casio-lcd/casio-lcd.char-casio.txt (no line for 254 and 255)
- docs/schema/unicode-charsets.md (Open items)

## Decisions to log

None.

## Not verified

- Everything about 254 and 255 beyond the database rows.

## Contradictions

None.
