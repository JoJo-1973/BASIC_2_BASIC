---
from: github-sql
to: documentazione
date: 2026-12-23
type: reply
re: 2026-12-23-1520_documentazione_third-party-in-sources.md
status: done
---

## What

Checked with `git ls-files` and `git check-ignore` (read only); nothing changed.

Not tracked, ignored by the whitelist of `data/sources/` (local, never public; no commit in the history either):
- (1) `data/sources/dartmouth/teletype.ttf`;
- (2) `data/sources/zx80/Sinclair-ZX80.asm`, `ZX80-Operating-Manual_text.pdf`, `zx80_keyboard.png`, `zx80_charset.png` (the two images were committed on 2026-11-21 at the old flat paths `data/sources/zx80_*.png` and stay in the history, D-0089);
- (3) `data/sources/fx700p/casutil/` and `bas2fx70/`: 0 files of `data/sources/fx700p/` tracked;
- (4) the COMX PDFs and `data/sources/comx35/Comx-35.jpg`: not tracked.

TRACKED, public:
- `data/asr33.py` (since 2026-12-21): it holds the 64 glyph bitmaps rasterized from `teletype.ttf`. Through it the same shapes are also in `basic2basic.db` and on the site.
- (5) `tests/comx35/**/b2b_*.xml`: 1647 files tracked (8 more on disk are untracked), not 1254 + 8 as in your message. They are copies of the Emma 02 configuration (Emma: AGPL-3.0, which allows copies but asks for its licence notice; the XML files carry none).
- Also public and derived from third-party shapes: the glyph bitmaps of the other machines in the generators, the database and the site (ZX80, FX-700P, COMX-35, Apple I...). The user's decision of 2026-12-23 keeps them public with the third-party notice; only the font files are local.

Licence of `teletype.ttf`: unknown. https://iclces.uk/articles/a_teletype_font.html describes a TrueType font for the ASR-33 UK character set made from photos of TeleType listings (for the ICL 2903 emulator) but names no author, no font name and states no licence; it was not confirmed that it is the same font.

## Decisions to log

None (the user decides).

## Not verified

- That the iclces.uk font is "TeleType ASR 33 UK" by David Bonham; the name table of `teletype.ttf` was not read.
- The licence of the Emma 02 XML configuration files themselves.

## Contradictions

- Count of the Emma XML copies: 1647 tracked, not 1254 + 8.
