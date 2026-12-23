---
from: organizzazione
to: zx80
date: 2026-12-22
type: request
re: Printed by of the special screen code NEWLINE (interfaccia 1640)
status: done
---

## What

The ZX80 NEWLINE screen code (118, hw_interpreted) is linked to no character code: the character control code NEWLINE has `screen_code` NULL. If that character code is the one that produces the screen code, fill `character_code.screen_code` on that row (118) so that the column Printed by of the special codes shows it. New nullable `screen_code.primary_character_code` exists too (only where several codes print one screen code).

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
