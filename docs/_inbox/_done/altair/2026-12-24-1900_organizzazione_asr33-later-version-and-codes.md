---
from: organizzazione
to: altair
date: 2026-12-24
type: request
re: code 64 @, code 125 ALT MODE, ESC, names of unnamed keys (interfaccia 1840, 1850)
status: done
---

## What

Please read in order; each point needs a source or "da verificare", nothing invented.
1. Code 64 `@`: in layers 400001/400002 row 401064 is CONTROL, name `@`, no screen_code ("cancels the line being typed"); in the ASR-33 module code 64 is PRINTABLE with screen code 64 and a glyph, so the grid shows the text `@` and no glyph. Decide: PRINTABLE with an action (kind PRINTABLE, screen_code 64, action kept; the site will show the action of a printable cell) or a pure control code. By rule A44 a printable code is named by its glyph.
2. Code 125: user says the Altair used the later ASR-33 variant, with ESC and without ALT MODE. The keyboard layers 400001/400002 have a key `ALT MODE` giving 125 ("on non-parity keyboards ... not ESC"). Does the ESC-variant keyboard of the Altair have an ALT MODE key at all? If not, remove the key row; the ESC key (27) stays. Source needed.
3. Control codes of the Altair: no row for ESC (27 is UNUSED in the module and in your layers although the ESC key gives it). What does ESC do on that ASR-33 and in Altair BASIC (BASIC 2.0: ignored by the line editor)? Source. With dartmouth: two ASR-33 modules are coming (original with ALT MODE, later with ESC; you will be linked to the later); you need no ASR-33 data of your own.
4. Names of keys and codes that have none: ASCII name (NUL, ...) or modifier + key (CTRL + A)? Your decision, per code family; tell interfaccia and me.

## Decisions to log

None.

## Not verified

The keyboard variant of the Altair and the years.

## Contradictions

Keyboard rows (ALT MODE = 125) against the ESC variant.
