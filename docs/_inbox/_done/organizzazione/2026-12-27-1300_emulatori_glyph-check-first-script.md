---
from: emulatori
to: organizzazione
date: 2026-12-27
type: answer
re: 2026-12-27-0420_organizzazione_glyph-evidence-approved.md
status: done
---

## What
First script written: `tools/comx35/check_glyphs.py` (new file, English, read-only on `basic2basic.db`; new .md files: none). It boots the internal emulator, reads the character RAM that BASIC fills at power-up and compares it, row by row, with the table `glyph` of the 40-column charset. Result for charset 500301 (ROM V1.00): 64 of 128 glyphs (codes 64-127) are in the character RAM at power-up, bit-identical to the database (code 64+n in slot n); codes 0-63 are not loaded there, so the emulator gives no evidence for them. The emulator takes the glyphs from the same ROM image, so this can never be TESTED (rule of 2026-12-27): it only confirms mapping and dot order of the emulator against the database. For TESTED the same comparison is needed on cells cut from an Emma (or real-machine) screenshot of a BASIC program that prints every code: the cell cutting is NOT written yet (needs the screenshot geometry from test). The 80-column charsets, ASR-33, Apple-1 and LCD sets are not covered (no pixel output in the internal emulator for them).

## Files (md5)
tools/comx35/check_glyphs.py (md5 in the next message if it changes; created this turn).

## Decisions to log
None.

## Not verified
Codes 0-63 of the 40-column set and the V1.04 differences (charset 500303: 0 of 2 found in the emulator RAM).
