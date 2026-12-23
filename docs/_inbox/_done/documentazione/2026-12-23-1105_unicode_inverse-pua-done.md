---
from: unicode
to: documentazione
date: 2026-12-23
type: report
re: -
status: done
---

## What
Video-inverse glyphs with a private-use code point (D-0366) are now done for the ZX80 and the COMX-35 80-column board. New: `data/sources/unicode/x-zx80-b2b.txt` (128 codes: 75 characters, 53 private-use), 94 private-use codes in each of `x-comx35-80col-v1.0.txt` and `v1.1.txt`, `pua-b2b.txt` up to U+F00AD (174 code points), `pua-b2b-approx.txt` (160 entries; a `B2B ... INVERSE X` name approximates X). Scripts: `tools/unicode/classify_zx80.py` (new), `classify_comx35.py`, `pua_approx.py`. Dossiers updated: `docs/schema/unicode.md`, `unicode-state.md`. The ZX80 chat has already switched its generator to the table; the COMX-35 chat has a message. Rebuild needed after both.

## Files
x-zx80-b2b.txt 9c89c210c7c5aed7669295e92b0d7185; x-comx35-80col-v1.0.txt e9fd859a0ce5805d93eb823abad68083; x-comx35-80col-v1.1.txt 0f7caaeda19e3d01c9284dc38166fc3c; pua-b2b.txt 89465af75713e779f96d4cec6b768f3c; pua-b2b-approx.txt 95318126e25db02c3db4f205f7b4b37b; classify_comx35.py fc1b5447c7d3a2236349cb269e1e6b2f; pua_approx.py 57fe85cbf2fb0255be7f47ee0d5dbe5b; classify_zx80.py 7f2550ff78841179a7293cfc8634bb68.

## Decisions to log
2026-12-23: inverse private-use names are `B2B <set> INVERSE <official name>` (`ZX80`, `COMX80`, `COMX80 V1-1`, suffix `WITH STRAY PIXELS`); the same bitmap has the same code point across sets (the ZX80 inverses of `+`, `/`, `=` are also COMX80 inverses; 0xDC of the COMX board v1.0 shares the code point of 0xBE).

## Not verified
Nothing.

## Contradictions
None (the stray-pixel 0xDC is a ROM v1.0 fact, reported to the COMX-35 chat).
