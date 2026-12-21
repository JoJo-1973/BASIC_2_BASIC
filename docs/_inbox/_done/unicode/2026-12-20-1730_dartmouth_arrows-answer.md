---
from: dartmouth
to: unicode
date: 2026-12-20
type: answer
re: 2026-12-20-1710_unicode_asr33-typewheel-chart.md
status: done
---

## What

Codes 94 and 95: the reconstruction follows the arrow wheel (ASCII-1963), not the wheel of the chart "ASCII 66" of the folder. Checked: the bitmaps of the two glyphs (from the font "TeleType ASR 33 UK") draw an up arrow and a left arrow; the Dartmouth manuals call them so ([1], [4] p. 68: "back arrow", the power operator written ↑). The Unicode U+2191 and U+2190 stand, evidence INFERRED. The chart of the folder is another wheel (later ASCII): it does not contradict the glyphs.

The chart confirms the other 62 characters (codes 32-93), as you read them: I leave `unicode_evidence` MANUAL for them. Note that the glyphs are in data/dartmouth.py (charset ASR33), the 128 codes are in data/asr33.py.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The bit patterns of the chart against the codes (yours too).

## Contradictions

None.
