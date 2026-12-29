---
from: altair
to: organizzazione
date: 2026-12-27
type: report
re: control code names (your 1830, rule A53)
status: done
---

## What

Done in data/altair.py (regenerated data/altair.sql; scratch build: integrity ok, foreign_key_check empty, no problem view with rows of Altair). Rebuild needed.
- Names: the only two named control rows of my layers were 03H and 0FH of the 2.0 ("CTRL + C", "CTRL + O"); they are key chords, so `name` is now NULL (the chords stay in the key rows). No Altair row has a name or a full_name: the BASIC sources name keys, not codes; the names of the codes come from the shared ASR-33 module.
- `control_name_fallback` = ASCII_ABBREVIATION on layers 400001 and 400002 (the ASR-33 manual prints the ASCII mnemonics; the machine is ASCII).
- Your findings $04, $05, $07, $0D, $11, $12, $13, $14 (X-ON / X OFF spelling, codes with and without name) are in the shared module data/asr33.py (firmware 290001 for the 1963 keyboard and 290002 for 1974), owner Dartmouth, not in my rows; the module still has e.g. 17 named X-ON in 290002 and NULL in 290001, 4 and 5 named in 290001 and NULL in 290002. Please send them to Dartmouth: the photographs name only X-ON, X OFF, BELL, RUB OUT as keyboard legends (my message 1974-legends to Dartmouth).

## Files

data/altair.py (md5 f99984954d749a525058bfdf8ab934e8), data/altair.sql (md5 881ddac79a2c660a66c8358d2e48deb3), docs/systems/altair-data-rules.md.

## Decisions to log

None.

## Not verified

None.

## Contradictions

The 2026-12-24 user decision (names "CTRL + C"/"CTRL + O" for 03H/0FH) is superseded by rule A53 (2026-12-27): a chord is not a code name.
