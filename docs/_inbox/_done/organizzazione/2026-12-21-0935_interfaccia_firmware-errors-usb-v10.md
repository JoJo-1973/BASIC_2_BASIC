---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: request
re: errors of the USB card V1.0 and cleaning of the command descriptions (D-0323)
status: done
---
## What
1. comx35, firmware COMX35_USB_CARD_V10 (540005): 6 messages become errors of the firmware table (A, user): `INVALID DIRECTORY` (USB CD), `COULD NOT CREATE DIRECTORY` (create a directory on the PC), `COULD NOT DELETE DIRECTORY`, `COULD NOT DELETE FILE`, `NO SUPER BOX FOUND` (USB ROM, USB RAM), `INVALID RAM BANK` (USB RAM n, n above 7). Evidence INFERRED (the ROM holds the text; when it is printed was not traced); `trappable` to verify (it is not known whether this version has the string variable of the Superboard V1.2). The notes on what is not known go when Test settles them (user).
2. General rule for every owner (user, 2026-12-21): when a message of a firmware is a row of the firmware error table, the sentences of the descriptions of the commands that list it (`The routine holds the message ...`, `answers ...`, `prints ...`) are removed; the table speaks for itself (G15). Applies at the same time to: Superboard (message 0925), USB V1.0, the cards (printer, thermal), the Dartmouth executive (`firmware.error_effect` loses the text of the messages, keeps the behaviour). The commands keep the facts that are not in the table: how the message is reported (string or stop), what is checked first.

## Decisions to log
D-0323 (already in docs/DECISIONS.md).

## Not verified
Whether USB V1.0 has a trapping mechanism; when each message is printed.

## Contradictions
None.
