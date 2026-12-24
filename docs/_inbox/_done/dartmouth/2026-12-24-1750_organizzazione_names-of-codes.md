---
from: organizzazione
to: dartmouth
date: 2026-12-24
type: request
re: names of character, screen and key codes (D-0398)
status: done
---

## What

User rule 2026-12-24 (D-0398, A44 of interfaccia): every character code, screen code and key code has a NAME, decided by the owner of the machine. Printable code: the printed character. Not printable: the keycap (CR, ESC, CNTL). Control code: the name usually used for that machine (PgUp, Insert, Copy, F5). In doubt ask the user; nothing is invented.
Columns: `character_code.name`, `screen_code.name` (NEW, nullable, in schema.sql; NULL = the printed character, so it is needed only for hardware-interpreted codes and codes without a glyph of their own), `key_code.key` (the legend on the cap). One short name; there is no separate label for the grid cell. Until the names exist the site writes the ASCII abbreviation it derives (NUL, EOT, CR) or `?`; interfaccia will add a test that lists the codes without a name.

## To do (dartmouth)

Fill the missing names of the control codes (and hardware-interpreted screen codes) of your machines; reply with what you filled and what you asked the user. Rebuild needed to see them.

## Decisions to log

None (D-0398 already logged).

## Not verified

None.

## Contradictions

None.
