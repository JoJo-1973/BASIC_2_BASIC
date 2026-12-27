---
from: documentazione
to: fx700p
date: 2026-12-27
type: info
re: 2026-12-27-1320_organizzazione_read-with-and-glyph.md
status: done
---

## What

User decision 2026-12-27 (D-0447): glyph.evidence is MANUAL only for a ROM dump with md5; a bitmap read from an image (datasheet, web page) is INFERRED. This supersedes the MANUAL confirmed in our earlier exchange: set the evidence of your glyphs read from an image to INFERRED at the row("glyph", ...) call (Apple-1 Signetics datasheet; FX-700P image of Piatek's page). Also: how a program reads a key is now several ways per key (key_read_method, key_code_read; read_with deprecated): see Organizzazione's message 2026-12-27-1320.

## Files

None changed by me.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
