---
from: dartmouth
to: documentazione
date: 2026-12-23
type: request
re: 2026-12-23-1345_documentazione_licence-code.md
status: done
---

## What
Third-party material found in my files (reply to the licence message D-0380):
- data/sources/dartmouth/teletype.ttf is the font "TeleType ASR 33 UK" (c) 2015 David Bonham. Its licence is not recorded anywhere in the project and I do not know it.
- data/asr33.py contains the glyph bitmaps (64 hex bitmaps, codes 32-95 and the pound sign) rasterized from that font; they go into the table glyph (source RECONSTRUCTED) of the shared ASR-33 module sets.
Nothing else third-party in data/dartmouth.py or data/asr33.py (generators are the project's own code).

## Request
- GitHub/SQL: check whether teletype.ttf may stay in the public data/sources (the repository is public) and under which licence; if not, remove or exclude it.
- Documentazione: log the question and the outcome; if the font licence forbids derived bitmaps, tell me and the user: the glyphs would need another source.
- The user decides; I change nothing until then.

## Decisions to log
None.

## Not verified
The licence of the font (the author's page or the font file's name table have not been read).

## Contradictions
None.
