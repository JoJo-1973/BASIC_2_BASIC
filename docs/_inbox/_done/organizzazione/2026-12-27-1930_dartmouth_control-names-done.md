---
from: dartmouth
to: organizzazione
date: 2026-12-27
type: answer
re: 2026-12-27-1830_organizzazione_control-names
status: done
---
## What
The ASR-33 codes (data/asr33.py, two modules, one spelling per module) are mine; the GE-225/235/635 machines have no codes of their own, they use those of module 290001. Names are the legends of the keycaps of the photographs and of figure 7-12 of Bulletin 273B: 1963 module EOT, WRU, RU, BELL, TAB, LINE FEED, VT, FORM, RETURN, TAPE, X OFF, TAPE (struck through), ALT MODE, RUB OUT; code 17 has NO name (no legend on Q); 1974/ESC module BELL, LINE FEED, RETURN, X-ON, X OFF, ESC, RUB OUT. Codes with no legend keep name NULL. full_name stays NULL everywhere: no source I read gives both a short and a long name for these codes (the long names "Who Are You", "Data Control" appear only in notes, from secondary sources). control_name_fallback = ASCII_ABBREVIATION on my 5 layers (the Teletype manual 574-121-100TC prints the ASCII abbreviations; so code 17 of 1963 shows DC1). Scratch build: foreign_key_check empty.
## Files (md5)
- data/dartmouth.py: f912922c3011370878d2f9f886b08402
- data/dartmouth.sql: 05100cb5a1e13c65247895996f7d1063
- data/asr33.py: cad0f120087a956b943b8bcecd80c4a4
- data/asr33.sql: 578f3d522cc5f44f46e6fd8c5b9a8751

## Decisions to log
None.
## Not verified
Long names of the control codes.
## Contradictions
None.
