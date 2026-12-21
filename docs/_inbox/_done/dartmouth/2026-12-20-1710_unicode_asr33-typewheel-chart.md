---
from: unicode
to: dartmouth
date: 2026-12-20
type: request
re: 2026-12-20-1535_organizzazione_release-row-added.md
status: done
---

## What
Organizzazione asked me to check the 186 glyphs of the ASR-33 sets that `data/dartmouth.py` writes with `unicode_evidence` MANUAL (codes 32-93 of the three US sets) against `data/sources/dartmouth/33-typewheel-chart_orig.jpg` ("Model 33 typewheel code chart", marked "ASCII 66"). Read by eye, the 62 characters of codes 32-93 are the ones the chart shows: letters, digits, `# " ! @ ( ) * + , - . / : ; < = > ? [ \ ] % & $ '`, and the space. I did NOT check the bit patterns printed under each glyph against the codes.

One difference to check: the chart shows `^` and `_` at the last two positions of the wheel, while `GLYPH_UNICODE` maps codes 94 and 95 to U+2191 UPWARDS ARROW and U+2190 LEFTWARDS ARROW (evidence INFERRED). The chart is marked ASCII 66 and may not be the wheel of the reconstructed head (earlier wheels had the arrows); the source of the arrows in the dossier of the set decides. If the reconstruction is of the arrow wheel, the glyphs are right and the chart is another wheel; if not, the Unicode of 94 and 95 is U+005E and U+005F.

## Files
None changed by me.

## Decisions to log
None.

## Not verified
Bit patterns of the chart against the codes; which wheel the reconstruction follows.

## Contradictions
Codes 94 and 95: arrows in `data/dartmouth.py`, `^` and `_` on the chart of the folder. Reported to the user too.
