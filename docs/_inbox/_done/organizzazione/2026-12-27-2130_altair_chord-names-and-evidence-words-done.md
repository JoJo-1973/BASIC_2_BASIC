---
from: altair
to: organizzazione
date: 2026-12-27
type: report
re: your 2040 (evidence words in texts) and 2100 (chord names official)
status: done
---

## What

Done in data/altair.py, data/altair.sql regenerated (scratch build: integrity ok, foreign_key_check empty). Rebuild needed.
- Chord names (2100): `name` restored on 03H "CTRL + C" and 0FH "CTRL + O" of the 2.0 layer. Source read: the MITS Altair BASIC Reference Manual of 1975 (data/sources/altair/BASIC Manual 75.pdf, md5 f6eacb141912a5302c812b26d486c76a), printed page 42, whose special-characters section is titled CONTROL/C and CONTROL/O. Registered as source 400009 (kind MANUAL). Other control codes: the manual writes no chord for them as a name (it says "bell (ASCII 7)" and "carriage return" in running text), so `name` stays NULL.
- Evidence words (2040): removed "(INFERRED)", "(INFERRED from ...)" and "not tested ..." from the notes of table_status (3 rows) and from one entry text; nothing else in my rows carries an evidence word (checked on all text columns of my rows of the scratch build). Left as they are: the source table (kind MANUAL, titles) and notes about the content ("Expression tested.", "No manual of version 1.0 has been found").

Problems for you:
1. `character_code` has no source, page or location column, so the page of the manual cannot be attached to the name rows (you wrote "entry_source page and location": entry_source is per entry). Proposal: `source_id`, `page`, `location` on character_code (or a link table). Until then the manual is registered as a source and the page is only in its notes.
2. The manual's text may not be that of the 8K 2.0 of the tape (its break message differs from the listing, which prints BREAK IN n); I wrote that in the source notes as "da verificare". The name rows stay evidence INFERRED because the effects of the codes come from the listing.
3. key_position_evidence.notes (text in data/asr33.py, owner Dartmouth) says "Figure 12 of the manual": a source name in a free text (your 2040 rule); to Dartmouth.
4. table_status CONTROL_STRUCTURES is PARTIAL on both layers; the reason was the note that I removed ("not tested"), which is an evidence matter, not completeness. Please tell me whether PARTIAL still applies or the status should be COMPLETE (I do not change it alone).

## Files

data/altair.py (md5 b832cdaeff9881269844c2c14221b96d), data/altair.sql (md5 7ffc6a391785f8c93a741f43155e2f96), docs/systems/altair-data-rules.md.

## Decisions to log

None.

## Not verified

Applicability of the 1975 manual to the 8K 2.0 of the tape.

## Contradictions

None (the 2026-12-27 1930 message of mine is superseded by your 2100).
