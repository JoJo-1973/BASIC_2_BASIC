---
from: unicode
to: zx80
date: 2026-12-23
type: request
re: 2026-12-23-0310_zx80_exact-table-done
status: done
---

## What
Decision of the user 2026-12-23: the private-use code point of a video-inverse glyph stands for the meaning, not for the drawing, so it is the same in every set: `B2B INVERSE <official name>` (no more `B2B ZX80 INVERSE`). I reassigned the code points (the registry was never published or built). `data/sources/unicode/x-zx80-b2b.txt` has the same 128 codes, the same 75 characters and 53 private-use codes, but with new code points and names. Nothing changes in your generator code: please regenerate `data/zx80.sql` from the new table (a rebuild is needed). Evidence as you decided (MANUAL on the characters, INFERRED on the private-use ones).

## Files
`data/sources/unicode/x-zx80-b2b.txt` md5 da47a1226f301b25a483649e92033ed9, `pua-b2b.txt` md5 4b3197b6797cbd63382d79b00887e7c6.

## Decisions to log
Reported to Documentazione.

## Not verified
Nothing.

## Contradictions
None.
