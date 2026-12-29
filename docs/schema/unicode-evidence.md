---
owner: chat "Unicode"
scope: evidence of the glyphs: unicode_evidence (how the Unicode match is known) and glyph.evidence (where the bitmap comes from), state per set
status: current
last_review: 2026-12-28
cap: 15 KB
---

# Evidence of the glyphs

Entry file: [unicode.md](unicode.md).

- **Evidence and generated glyphs** (`character-model.md`): `glyph.unicode_evidence` says how the match was found (MANUAL a source states it, TESTED compared on the bitmap, INFERRED deduced; only the user verifies). A glyph with `source` GENERATED (SAA5050 and MC6847 semigraphics, drawn by the chip from a rule) is matched like any other, on the bitmap the project renders: the 2x3 teletext mosaics are the sextants U+1FB00-U+1FB3B (plus U+0020, U+258C, U+2590, U+2588), the 16 2x2 MC6847 blocks are the quadrant family (U+2596-U+259F, the halves U+2580, U+2584, U+258C, U+2590, U+0020, U+2588); the rule of the generator, not the code number, decides.
- **Bitmap evidence** (`glyph.evidence`, rule approved 2026-12-27, written in `character-model.md`, "Bitmap evidence"): where the BITMAP comes from, not the Unicode match (`unicode_evidence` stays the evidence of the match). Derived from `glyph.source` in the generators of the sets: ROM = MANUAL only with the dump and its md5 in the source of the charset, RECONSTRUCTED (the 65 ASR-33 glyphs from a TrueType font) = INFERRED, GENERATED = INFERRED (no such set yet); as filled (2026-12-27, rule of character-model.md): ZX80 MANUAL (the table at $0E00 of `zx80.rom`, md5 e03bd725..., equals the 128 bitmaps, `tools/z80/zx80_charset_check.py`), the five COMX-35 sets MANUAL (the tables of the ROM images, md5 in the source row, `tools/1802/charset_check.py`; the comix.* images not compared), Apple-1 MANUAL by user decision 2026-12-28 (D-0447 exception: the 64 glyphs reproduce CRC32 a7e567fc and SHA1 b18aae0a2d4f92f5a7e22640719bbc4652f3f4ee of the 2513 image `s2513.d2` of MAME, read from mame.exe, `tools/6502/glyph_mame_check.py`; the dump file itself is not in the folder), Replica 1 MANUAL by user decision 2026-12-28 (its own 64 glyphs, 6x8, from the data tables of the video firmware listing `r1_video_rev_c.asm`, `tools/6502/replica1_firmware_check.py`; 8 glyphs differ from the Apple-1: `: @ G J R W Y _`; the POM1 glyphs are not used), FX-700P INFERRED (an image of the glyphs, no dump of the chip in the sources); TESTED only for a whole charset after a pixel comparison of the screenshot cells with the stored bitmaps (script in `tools/<cpu>/`, run by Test and Emulatori; a glyph that differs is a correction, not TESTED).
