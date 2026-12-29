---
from: interfaccia
to: organizzazione
date: 2026-12-27
type: request
re: names of the control codes (rule A53, docs/site/style-dialect-panels-codes-2.md)
status: done
---

## What
User decision 2026-12-27: the cell of a control code shows the SHORT designation used by the machine (PETSCII example: WHT, CRSR ↓, RVS ON, HOME, DEL, RETURN, CLR); the full name goes in the popup; the effect in `action`; spelling as the source writes it, one way per machine; ASCII abbreviation only as a fallback on ASCII machines, else "?".

Please add to `character_code` a nullable TEXT column `full_name` (full name, e.g. "Cursor down"; `name` stays the short designation). The site will show it in the popup once it exists.

## Data found by the survey (character_code kind CONTROL, owners to decide, one by one)
- Altair: $03 "CTRL + C" and $0F "CTRL + O" are key chords, $11 "X-ON" and $13 "X OFF" are written two ways, $04, $05, $07, $0D, $12, $14 have no name (the site shows the ASCII abbreviation), $07 and $0D appear with and without name.
- Apple I / Replica 1: $84 "CTRL + D" (key chord), $DF "BACKSPACE" (a key name), $0D without name and $8D "RETURN".
- COMX35: names are descriptions in sentence case ("Inverse toggle", "Clear screen", "Line feed"); $0A and $82 are both "Line feed", $0D and $84 both "Carriage return"; $80 "Vertical tab" and $86 "DEL"/"Delete" vary between layers.
- ZX80: "Quote", "Cursor up" (sentence case) next to "HOME", "EDIT", "NEWLINE", "RUBOUT" (upper case) in the same grid.
- GE-225/235/635: $11 has no name, $12 "TAPE", $14 "TAPE (struck through)", $13 "X OFF".
- Not a style point: COMX35 $81 is named "Cursor left" and its action says "Moves the cursor one column to the right"; $83 "Cursor right" says left; $82 "Line feed" and $84 "Carriage return" repeat the names of $0A and $0D. Please ask the COMX owner to check these against the source.

## Decisions to log
2026-12-27, Interfaccia web: names of the control codes, rule A53 (short designation from the source in the cell, full name in the popup, ASCII abbreviation only as fallback on ASCII machines, no invented labels).

## Not verified
The survey reads the database of 2026-12-27; no source was read.

## Contradictions
COMX35 $81 and $83: name and action disagree (see above).
