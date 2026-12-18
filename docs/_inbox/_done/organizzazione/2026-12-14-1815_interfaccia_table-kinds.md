---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: request
re: table kinds for the dialect page bar
status: done
---

## What
User decisions for the table bar of the dialect page (mockup approved in steps, not yet implemented):
1. Rename the table kind CONTROL_STRUCTURES: name "Loops and subroutines in memory" becomes "Structures in memory" (user: "Rinomina loops anche nel db").
2. New table kind for the codes or names of the peripheral devices ("Device codes"): names or codes of the devices (printer, tape, disk, joystick...) as each dialect addresses them. Please design it (scope DIALECT, like Character codes) and say which chat enters the data; until it has rows the site shows no link.
3. Color codes (kind COLORS, scope MACHINE) will be shown on the dialect page as a popup that reuses the machine data: nothing to change in the data.

## Decisions to log
- 2026-12-14: table bar of the dialect page grouped (Language, Codes, Memory); mandatory tables in grey when not entered; optional ones (Color, Musical notes, Device, Card, Procedures, custom tables) only when present.

## Not verified
Nothing.

## Contradictions
None.
