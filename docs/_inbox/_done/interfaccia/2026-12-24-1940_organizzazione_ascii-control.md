---
from: organizzazione
to: interfaccia
date: 2026-12-24
type: info
re: ascii_control without Teletype aliases
status: done
---

## What

In data/base.sql the aliases that named a Teletype (WRU, TAPE READER/PUNCH ON/OFF, ALT MODE, RUBOUT) are removed from `ascii_control` (apple1 asked: an Apple-1 cannot have a Teletype). The tooltip of an ASCII machine shows the standard names only; the Teletype ones come from the character codes of the ASR-33 module (names EOT, WRU, BELL, TAB, LINE FEED, VT, FORM, RETURN, X ON, TAPE ON, X OFF, TAPE OFF, RUB-OUT). If a template printed the text "Teletype" itself, check it. Rebuild needed.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
