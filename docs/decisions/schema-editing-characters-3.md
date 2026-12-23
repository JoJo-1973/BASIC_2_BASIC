---
owner: chat "Documentazione"
scope: Schema, characters, glyphs, Unicode and character sets, newer decisions from D-0358 moved from docs/DECISIONS.md; older ones are in docs/decisions/schema-editing-characters-2.md
status: stable
last_review: 2026-12-23
cap: 15 KB
---

D-0358 | 2026-12-23 | user | Character sets of a machine that are alternatives (Commodore run-time sets, ASR-33 US/UK print head, COMX 80-column board v1.0/v1.1): one Set drop-down per machine in Character codes, popup of the glyph lists the glyph in every set; no Version selector; revisions that are dialects stay pages; the 80-column board is a module of the Expansion Box usable with any dialect (not tied to one) | docs/site/style-dialect-panels-codes.md
D-0361 | 2026-12-23 | user | Character sets and screen codes of a shared device (Teletype ASR-33) belong to its hardware module and are shown on every machine that hosts it (option B); schema change requested | docs/site/style-dialect-panels-codes.md
D-0362 | 2026-12-23 | user | fonts and mappings: a font is made per distinct screen code -> bitmap, a mapping per (space of codes, function code -> character); ZX80 1/1, FX-700P 1/1, ASR-33 2/2 (US, UK), Apple-1 1/1, COMX-35 40 columns 1 mapping 3 fonts (V1.00, V1.01-V1.03, V1.04), COMX-35 80 columns 2/2 (v1.0 arrow at 0x5E, v1.1 caret); a font may have several mappings and is indexed by Unicode | docs/schema/unicode-state.md
D-0363 | 2026-12-23 | user | two levels of mapping tables: the exact one (one drawing per code point, from which a font is made; supersedes the part of D-0050 saying a different drawing of the same letter is that letter) and an optional approximation table pua-b2b-approx.txt mapping private-use code points to the nearest characters, applied only if the user chooses | docs/schema/unicode-pua.md
D-0364 | 2026-12-23 | user | COMX 40-column private-use code points: 0x74-0x77 B2B COMX SMALL LOGO PIECE 1-4 (U+F0007-U+F000A, renamed), 0x79-0x7C B2B COMX LARGE LOGO PIECE 1-4 (U+F0013-U+F0016), 0x03 B2B LATIN CAPITAL LETTER C WITHOUT HOOKS (U+F0012); the approximation table gives C, O, M, X and C | docs/schema/unicode-pua.md
D-0365 | 2026-12-23 | user | mapping table format is the official one of the Unicode Consortium (Format A) with the header fields of draft L2/99-326: 0xNN<TAB>0xXXXX<TAB># NAME, no reverse list, private-use code points as ordinary lines after the # NONE line | docs/schema/unicode.md
D-0366 | 2026-12-23 | user | inverse glyphs: a complement that is an existing character takes it, otherwise a private-use code point B2B INVERSE <original name> (needs a schema change, requested from Organizzazione, not implemented) | docs/schema/unicode-pua.md
D-0367 | 2026-12-23 | user | Teletext contiguous and separated mosaics are Unicode characters (sextants U+1FB00-U+1FB3B, separated sextants U+1CE51-U+1CE8F, separated quadrants U+1CC21-; UCD 18.0.0 checked), no private-use code point; colour and flash cannot be in a static font and are documented in the notes of the set | docs/schema/unicode-state.md
D-0368 | 2026-12-23 | user | character sets and screen codes of a shared device (Teletype ASR-33) belong to its hardware module and are shown on every machine that hosts it (v_machine_charset, v_machine_screen_code) | docs/schema/character-sets-and-glyphs.md
D-0369 | 2026-12-23 | user | an inverse glyph is classified like any other: unicode or unicode_pua with name B2B INVERSE <name>, never both (implements the inverse-glyph rule of D-0366) | docs/schema/character-sets-and-glyphs.md
