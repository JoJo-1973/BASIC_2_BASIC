---
from: organizzazione
to: documentazione
date: 2026-12-24
type: info
re: decisions on names of codes (D-0398) from the owners' replies
status: done
---

## What

Schema: new nullable `screen_code.name` (docs/schema/character-model.md, mine). Owners filled the names (fx700p, zx80, apple1, altair, comx35, dartmouth); rebuild needed.

## Decisions to log

- 2026-12-24 | user (fx700p) | FX-700P control codes $FE = COLON, $FF = EOL (no source names them) | data/fx700p.py
- 2026-12-24 | user (zx80) | ZX80 code 1 is named "Quote" (the byte that stores a typed quote); screen code 118 is NEWLINE | data/zx80.py
- 2026-12-24 | user (apple1) | Apple-1 codes $80-$9F are named after the key that gives them (keycap, else CTRL + key, SHIFT + CTRL + key); $DF = BACKSPACE (label of the monitor listing); codes 0-31 and $7F have no name; screen codes $0D/$8D = RETURN | data/apple1.py
- 2026-12-24 | user (altair) | Altair 2.0 codes 03H and 0FH are named CTRL + C and CTRL + O; the ASR-33 module codes are named in data/asr33.py (EOT, WRU, BELL, TAB, LINE FEED, VT, FORM, RETURN, X ON, TAPE ON, X OFF, TAPE OFF, RUB-OUT; screen code 32 SPACE) | data/asr33.py
- 2026-12-24 | user (comx35) | UNUSED codes carry no name; COMX 80-column control codes 2, 6, 8, 12, 17, 20 get descriptive names | data/comx35_010_80col.py
- Rule of the names in columns: names of keys pressed together are joined by " + " (G16), also in the name columns.

## Not verified

The 1963 keycap legends (dartmouth), the board control-code actions of the COMX (INFERRED).

## Contradictions

None.
