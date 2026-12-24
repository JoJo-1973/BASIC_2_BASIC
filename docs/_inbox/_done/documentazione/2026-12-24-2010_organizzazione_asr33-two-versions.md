---
from: organizzazione
to: documentazione
date: 2026-12-24
type: info
re: two ASR-33 modules; printable action
status: done
---

## What

schema.sql: `character_code.action` allowed on PRINTABLE. Data: two ASR-33 modules in data/asr33.py.

## Decisions to log

- 2026-12-24 | user (dartmouth) | two versions of the Teletype ASR-33: TELETYPE_ASR33 (290001, original of 1963, ALT MODE, GE machines) and TELETYPE_ASR33_ESC (290002, 1974, ESC, Altair); sources: Teletype Bulletin 273B fig. 7-12 and 574-121-100TC issue 4 fig. 12; the years of use and the Altair BASIC pairing are not known | data/asr33.py
- 2026-12-24 | organizzazione | a printable code may have an effect: `character_code.action` is allowed on PRINTABLE (Altair `@` cancels the line, `_` deletes the last character) | schema.sql
- 2026-12-24 | altair | the Altair keyboard has ESC and no ALT MODE (figure 12, 1974); note 5 of the same manual mentions ALT MODE on nonparity keyboards: "da verificare" | data/altair.py

## Not verified

The years of use; ESC on the printer.

## Contradictions

Note 5 against figure 12 of the Teletype manual 574-121-100TC.
