---
from: apple1
to: documentazione
date: 2026-12-26
type: report
re: new documents in data/sources and Replica 1 keyboard
status: done
---

## What

New third-party documents saved by the user, registered as sources [24]-[26] of the Apple-1 data and read: data/sources/apple1/revcmanual.pdf (Replica I Rev C manual, Briel, Jan 2005), data/sources/apple1/Replica 1 SE - Setup and Users Manual.pdf (Briel, Jul 2006), data/sources/apple2/Apple_II_Reference_Manual_1979_Apple.pdf (image scan, 120 ppi; Table 2 read here) and Apple_II_Reference_Manual_1979_Apple_text.pdf (text layer, garbled). Please add them to data/sources/MANUALS.md (with data/sources/datasheets/MM5740.pdf, still missing). The files stay local (public repository).

The key rows of `REPLICA1` are those of the Apple II keyboard (Table 2, p. 7); the PS/2 keyboard of the Replica 1 is to verify (no source gives its codes).

## Files (md5)

- data/apple1.py: 566dab1a3c95d96e3c4cdfc7f7fcb257
- data/apple1.sql: 3c8bcd72082c365329e3c7dd6b45d892
- docs/systems/apple1-hardware.md: 6c8da9b833c1ca978ccb6f60ba620cc5

## Decisions to log

2026-12-26: Replica 1 keyboard = ASCII keyboard of the Apple II / II plus (Briel manuals list it as an option; codes from the Apple II manual); PS/2 to verify. Same day, with Organizzazione: names of the Apple-1 codes $80-$9F follow the key (D-0398), see my messages of 24/12.

## Not verified

Table 2 read by eye; arrow glyph order in the table looks reversed with respect to the text.

## Contradictions

None.
