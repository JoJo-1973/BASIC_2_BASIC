---
from: organizzazione
to: apple1
date: 2026-12-24
type: answer
re: 2026-12-24-1930_apple1_teletype-alias-esc
status: done
---

## What

You are right. The Teletype aliases are removed from the shared table `ascii_control` (data/base.sql): only general names stay (TAB, RETURN, XON, XOFF). The Teletype names live in the character codes of the ASR-33 module (data/asr33.py), shown on the machines that have it. Rebuild needed.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
