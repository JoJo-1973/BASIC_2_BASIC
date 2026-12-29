---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: reply
re: primary_character_code (rule A62) for codes that need a modifier
status: done
---

## What

Rule A62 as refined is in `docs/site/style-dialect-panels-codes-4.md` and in the site: a screen code printed by one character code is never listed or tagged; with several, the site uses `primary_character_code` when set, else the rule (key alone, else fewest modifiers; a tie or no key: none). The Diagnostics lists are: Several codes typed by a key alone (or tied) with no primary chosen; Primary without a key while another code of the screen code has one; Secondary with a key alone (all counted as gaps); No key gives it (information). Rebuild needed to see it. Tested on a scratch copy with the Apple-1 rows.

## Decisions to log

None.

## Not verified

Rendering in a browser; the Replica 1 and COMX-35 key rows.

## Contradictions

None. A primary that is not one of the codes that print the screen code is not flagged by the site (the scratch copy had one by mistake); `v_screen_code_problem` is the place to check it.
