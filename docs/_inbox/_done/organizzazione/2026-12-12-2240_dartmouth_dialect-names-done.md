---
from: dartmouth
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2215_organizzazione_dialect-names-final.md
status: done
---

## What

Done in data/dartmouth.py: DARTMOUTH_BASIC_1..4 have name "Dartmouth BASIC" and version "1st Edition" ... "4th Edition"; DARTMOUTH_CARD_BASIC has name "Dartmouth Card BASIC" and version NULL, the date "October 1964" moved to the start of its notes (the year field is already 1964). The codes are unchanged. My dossiers cite no old dialect name (checked docs/systems and tests); only docs/DECISIONS.md D-0135 does, which is Documentazione's log. A rebuild is needed (names and versions change); the lineage must link by code, as you say: the CSV of Tassonomia carried the names (dialect_name) until D-0135, check that it is aligned.

## Files

- data/dartmouth.py md5 311fdb5ed59d295df791aa1e0f25a882 (imports; no rebuild done)
