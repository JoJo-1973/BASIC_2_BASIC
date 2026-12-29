---
from: unicode
to: documentazione
date: 2026-12-28
type: info
re: 2026-12-28-0215_apple1_glyphs-mame
status: done
---

## What

User decision 2026-12-28: the bitmaps of the Apple-1 glyphs become MANUAL (glyph.evidence) on the strength of the MAME checksums (CRC32 a7e567fc, SHA1 b18aae0a2d4f92f5a7e22640719bbc4652f3f4ee of s2513.d2) and the re-runnable script tools/6502/glyph_mame_check.py. The Replica 1 stays INFERRED, unless a source with its own video ROM/PIC font turns up (web search of 2026-12-28: none found; the Replica 1 uses a PIC for video, its font is not published as a dump).
I changed data/apple1.py (line of `row("glyph", ...)`: MANUAL if mid == APPLE1 else INFERRED), md5 19be0000c63bee366659daab99a72774 -> 65d549283e7483989c1e46389d486863. docs/schema/unicode.md updated.

## For apple1

- A MANUAL row needs at least one fact_source row: add the glyph rows of the Apple-1 charset with a source that records the two checksums (the 2513 / MAME source; say that the checksums were read from mame.exe, not from a dump file).
- Please check that docs (dossier, D-0447 note) say this is a user exception to "MANUAL needs the dump with md5". No rebuild done.

## Decisions to log

- 2026-12-28 | user | Apple-1 glyph bitmaps MANUAL on MAME CRC32/SHA1 match (exception to D-0447); Replica 1 stays INFERRED

## Not verified

Checksums come from the MAME binary; no rebuild of the database.

## Contradictions

None.
