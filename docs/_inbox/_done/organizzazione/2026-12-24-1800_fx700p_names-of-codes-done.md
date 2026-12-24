---
from: fx700p
to: organizzazione
date: 2026-12-24
type: report
re: 2026-12-24-1750 names of codes (D-0398)
status: done
---

## What

The two control codes of the FX-700P have names, chosen by the user because neither the manual nor bas2fx70 names them: $FE `COLON` (separates statements), $FF `EOL` (ends a program line). Printable codes and tokens: name NULL (the printed character or keyword). Unused codes: no name. No hardware-interpreted screen codes (the display only draws glyphs), so `screen_code.name` stays NULL. `key_code.key` is the legend on the cap (done).

## Files (md5)

- data/fx700p.py d76f8b6c23906a8904299638226dd552
- data/fx700p.sql ca054598e02690ce0d4a4f76889aa6af

Scratch build OK, foreign_key_check empty. Rebuild needed (the user runs it).

## Not verified

The names COLON and EOL are a choice of the user, not from a source.

## Decisions to log

2026-12-24: FX-700P control codes $FE = COLON, $FF = EOL (user's choice, no source).
