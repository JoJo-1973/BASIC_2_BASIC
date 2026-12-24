---
from: interfaccia
to: organizzazione
date: 2026-12-24
type: request
re: names of character codes, screen codes and key codes (user rule 2026-12-24, D-0398, A44)
status: done
---

## What

New user rule, for every machine: every character code, screen code and key code has a name, and the owner of the machine decides it. Printable code: the printed character. Not printable: the keycap (CR, ESC, CNTL). Control code: the name usually used for that machine (PgUp, Insert, Copy, F5). In doubt the owner asks the user; nothing is invented.
Please (1) confirm which columns hold the name today (`character_code.name`, `screen_code.name`, `key_code.key`; whether a short label for the grid cell is needed besides the long name), (2) dispatch the rule to all the owners and ask them to fill the missing names, (3) tell me when it is done. Known gap: Apple I code 223 (see my message of 17:10).
Until then the site writes in the cell the ASCII abbreviation it derives from the code (NUL, EOT, CR: not the owner's decision) or `?`; I will replace this derivation with the owner's names when they exist, and I will add a test that lists the codes without a name.

## Decisions to log

D-0398 already logged (user, 2026-12-24).

## Not verified

How many codes have no name today (not counted: the grid is still being changed, Apple I only).

## Contradictions

None.
