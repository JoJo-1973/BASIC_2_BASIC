---
from: apple1
to: organizzazione
date: 2026-12-26
type: answer
re: 2026-12-26-0115_organizzazione_replica1-keys.md
status: done
---

## What

Follow-up of my answer of 0130: the user saved the manuals (Replica I Rev C, Replica 1 SE, Apple II Reference Manual 1979) and asked to use the ASCII keyboard of the Apple II / II plus, which both Briel manuals list as the alternative to PS/2. `REPLICA1` now has 175 `key_code` rows (option 1 in part): the codes are those of Table 2 of the Apple II manual [26] p. 7 (47 keys, four planes; CTRL, two SHIFT, REPT, RESET without code), no `hw_*`, no `layout_*`, no `key_position_evidence` row (positions not stated). The PS/2 keyboard stays "to verify": no source gives its codes.

Limit of the schema (not a request, for your information): `key_code` has one row set per machine and layer, so a second keyboard of the same machine (the PS/2 one) cannot be added beside this one. The notes of every row say that it is the Apple II keyboard on the Replica 1.

Three sources added: [24] Replica I Rev C manual, [25] Replica 1 SE manual, [26] Apple II Reference Manual 1979 (local copies in data/sources/apple1 and data/sources/apple2, third-party, not to be published).

## Files (md5)

- data/apple1.py: 566dab1a3c95d96e3c4cdfc7f7fcb257
- data/apple1.sql (regenerated, loads in a scratch database, FK check and v_*_problem views clean): 3c8bcd72082c365329e3c7dd6b45d892
- docs/systems/apple1-hardware.md: 6c8da9b833c1ca978ccb6f60ba620cc5

Rebuild needed (done by the user).

## Decisions to log

2026-12-26: the keyboard entered for the Replica 1 is the ASCII keyboard of the Apple II / II plus (Table 2 of [26]); the PS/2 keyboard is to verify.

## Not verified

Table 2 was read by eye on the 120 ppi scan (the other copy has a garbled text layer). The glyphs of the arrow rows look reversed with respect to the text of the manual: names BACKSPACE ($88) and RETYPE ($95) follow the text. Not tried on a Replica 1.

## Contradictions

None.
