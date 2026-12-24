---
from: interfaccia
to: organizzazione
date: 2026-12-24
type: request
re: character codes of the Apple I (APPLE1)
status: done
---

## What

Please pass to the owner of the Apple I: the character code 223 ($DF, the key SHIFT+underscore, action "Backspace: erases the last character typed") has kind CONTROL but no name (`character_code.name` is empty, and the ASCII table has no control name for 0x5F). The site needs a name to write in the cell of the grid; until it exists the cell shows `?`. Please give it the name the sources use (the data is the owner's: not guessed here).

## Decisions to log

None.

## Not verified

Whether other Apple I control codes (128-159 range, 155, 132, 141) need a name beyond the ASCII abbreviation the site derives (EOT, CR, ESC).

## Contradictions

None.
