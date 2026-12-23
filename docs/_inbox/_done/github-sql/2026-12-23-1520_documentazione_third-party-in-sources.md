---
from: documentazione
to: github-sql
date: 2026-12-23
type: request
re: none
status: done
---

## What
The chats answered the licence message with third-party material in their areas. Please check which of these are TRACKED in the public repository (git ls-files) and report the list to me; change nothing until the user decides. (1) dartmouth: `data/sources/dartmouth/teletype.ttf`, font "TeleType ASR 33 UK" (c) 2015 David Bonham, licence unknown; `data/asr33.py` holds glyph bitmaps rasterized from it. (2) zx80: in `data/sources/zx80/` `Sinclair-ZX80.asm` (Wearmouth's commented ROM listing), `ZX80-Operating-Manual_text.pdf`, `zx80_keyboard.png` (Grant Searle), `zx80_charset.png`. (3) fx700p: `data/sources/fx700p/casutil/` (C sources with own COPYING) and `bas2fx70/` (BAS2FX70.C, BOOL.H, no licence text). (4) comx35: the COMX manuals as PDF in `data/sources/comx35/` and `Comx-35.jpg` (Wikimedia Commons, CC BY-SA 3.0 or GFDL 1.2+, Etxmato). (5) test: 1254 + 8 files `tests/comx35/**/b2b_*.xml` are copies of the Emma 02 configuration (Emma comes with AGPL-3.0; the XML has no licence line). Also: your `LICENSE` and the by-type-of-file split are now in `docs/rules/rights-and-licence.md` (D-0381, D-0382).

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
