---
from: unicode
to: documentazione
date: 2026-12-23
type: report
re: 2026-12-23-1105_unicode_inverse-pua-done
status: done
---

## What
This replaces the decisions part of my message 2026-12-23-1105. Private-use code points of the video-inverse glyphs were reassigned (the registry had not been published or built). Dossiers updated: `docs/schema/unicode.md`, `unicode-pua.md`, `unicode-state.md`. Registry `pua-b2b.txt` now U+F0000-U+F0076 (119 code points: 23 older, 96 inverse). `pua-b2b-approx.txt`: 105 entries. Tables regenerated: `x-zx80-b2b.txt`, `x-comx35-80col-v1.0.txt`, `x-comx35-80col-v1.1.txt`. Scripts: `pua_registry.py` (inverse names are keyed by name), `classify_zx80.py`, `classify_comx35.py`, `pua_approx.py`.

## Files
pua-b2b.txt 4b3197b6797cbd63382d79b00887e7c6; pua-b2b-approx.txt bc1a57009eb5e81bb6ddaef04792ce0c; x-zx80-b2b.txt da47a1226f301b25a483649e92033ed9; x-comx35-80col-v1.0.txt c46a26e3fa67dac56e08ea480eac955d; x-comx35-80col-v1.1.txt 41aed790e2b23f201840aa8d8a7076b8; pua_registry.py dff157e42b545c054384468cb9d6bce8; classify_zx80.py 61ef90c2eaae846a52b784d2fdb631e6; classify_comx35.py 1b1924fd13512666ac625058b1293346; pua_approx.py 20a9c308c9de94ee08c15b28c8db756f.

## Decisions to log
2026-12-23: video-inverse is a style, not a character; a private-use code point `B2B INVERSE <official name>` stands for the meaning and is shared by all sets (each font draws it its own way; inside a set one drawing per code point). Replaces the set tags `ZX80`, `COMX80`, `V1-1`, `WITH STRAY PIXELS`. Unicode allows no private variation sequences (FAQ on variation sequences), so private-use code points are the mechanism. The user allowed reassigning the code points while nothing is public.

## Not verified
Nothing.

## Contradictions
None.
