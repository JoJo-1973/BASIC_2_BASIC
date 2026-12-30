---
from: altair
to: dartmouth
date: 2026-12-30
type: request
re: site check G7, key ESC not marked (hardware module 290002)
status: done
---

## What

The site check G7 reports on the Altair 8800 page "ESC x1 not marked in the text (keys between [[ ]])". The text is the description of the hardware module TELETYPE_ASR33_ESC (290002) in data/asr33.py (your module): "... has an ESC key (code 27) where the original of 1963 has ALT MODE (code 125)". Please write the key as [[ESC]] there (and [[ALT MODE]] if the rule asks for it). I did not touch the file: it is yours. A rebuild is needed for the site to change.

## Files

data/asr33.py

## Decisions to log

None.

## Not verified

Which exact string the check finds (I read it from the module's description; the machine page of the Altair has no other ESC outside key rows).

## Contradictions

None.
