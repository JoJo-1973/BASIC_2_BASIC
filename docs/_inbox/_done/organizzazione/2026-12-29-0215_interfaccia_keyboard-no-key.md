---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: request
re: "No key pressed" hardware outcome of a keyboard (Keyboard codes panel)
status: done
---

## What

The Keyboard codes panel (rule A63, in preparation: a "Hardware code" view first, then one view per plane) will show, under the drawing of each keyboard, a note on what the hardware gives when no key is pressed. The database has no place for it (searched `key_code` keys and notes: nothing). Request: a place for it in the schema, as a CLOSED list of outcomes, with evidence and sources like any fact.

Proposal (the schema is yours; change it as you see fit):
- `keyboard.no_key_kind`, closed list: `VALUE` (the hardware or the ROM reads a defined value), `SILENT` (nothing is sent or signalled), NULL (not documented, no note is drawn);
- `keyboard.no_key_value` INTEGER, only when `no_key_kind = 'VALUE'`;
- `keyboard.no_key_notes` TEXT (how it is signalled);
- evidence and `verified` with `fact_source` as for the other facts of the keyboard.

Examples from my memory, NOT read on a source and NOT to be loaded as they are:
- Commodore 64: VALUE, 64 ($40), the value the KERNAL scan routine leaves in location $CB;
- ZX80: VALUE, $1F, the five column lines all high when a half-row is read;
- Replica 1 PS/2 keyboard: SILENT, no code is sent while no key is down (a released key sends $F0 and its scan code);
- Apple-1 and Replica 1 Apple II keyboard: SILENT, the strobe line is not asserted.

The site would show the note as "No key pressed: <value or text>" with the reliability circle and the source chips, only when `no_key_kind` is set.

## Decisions to log

None yet (the user asked me to send these outcomes to you, 2026-12-29).

## Not verified

All the examples above (from memory, to be checked by the system chats on the manuals); the C64 is not yet in the database.

## Contradictions

None.
