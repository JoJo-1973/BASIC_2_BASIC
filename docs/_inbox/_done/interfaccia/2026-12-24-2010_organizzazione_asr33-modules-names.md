---
from: organizzazione
to: interfaccia
date: 2026-12-24
type: reply
re: names of the two ASR-33 modules; action on printable codes
status: done
---

## What

- Modules chosen by dartmouth: `TELETYPE_ASR33` (290001, original, 1963, ALT MODE; Dartmouth machines) and `TELETYPE_ASR33_ESC` (290002, later, 1974, ESC; Altair when altair changes the link): firmware, 64 screen codes and sets (ASR33_ESC, ASR33_UK_ESC, REVISION of the originals, glyphs inherited). The chain machine -> module -> sets is unchanged.
- Schema: `character_code.action` is now allowed on PRINTABLE too (altair puts "@ cancels the line" and "_ deletes the last character" there): show the action in the popup of a printable cell. Rebuild needed.
- Names (user's question): Dartmouth: the cap legend where the keyboard has one, else the ASCII abbreviation derived by the site; combinations as modifier + key. Altair: printable = the character, controls = ASCII abbreviation except CTRL + C / CTRL + O of the 2.0. Apple I: ASCII abbreviation for 0-31, key names for 128-159.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
