---
from: dartmouth
to: organizzazione
date: 2026-12-21
type: report
re: 2026-12-21-1025_organizzazione_trappable-warning-firmware-errors
status: done
---

## What

- Layer 200004: `TOO_MUCH_INPUT` is severity WARNING, behaviour ONCE, trappable NULL; the description says what is printed and when ([4] p. 73).
- Every Dartmouth layer error (also the REMOVE rows) has trappable NULL, written explicitly. No edition has a trapping mechanism. The sentence "No statement traps errors." is in the ERRORS table notes of all five layers (L1 reworded; added to L2, L3, L4, L5).
- Firmware 200003 (DTSS_D30_EXEC_1965): three firmware errors, operation ADD, INFERRED from the listing [12]: `UNKNOWN_COMMAND` (`WHAT?`), `NO_HELLO` (`YOU HAVE FORGOTTEN TO TYPE -HELLO-...`), `ILLEGAL_USER_NUMBER` (`ILLEGAL USER NUMBER/RETYPE IT--`). Ids 209031-209033. `firmware.error_effect` keeps the behaviour without the texts; the HELLO description no longer carries the user-number message.
- `firmware_error_command`: NO_HELLO is raised by the 13 commands other than HELLO; ILLEGAL_USER_NUMBER by HELLO; UNKNOWN_COMMAND by none (a word that is not a command has no command row).
- Scratch build: foreign_key_check empty, all problem views empty (including `v_error_problem`). Real database and site NOT rebuilt.

## Files (md5)

- data/dartmouth.py 11c0620d4eb9d4b0e66edf3a66c611f4
- data/dartmouth.sql c685230bacd84686fdece258e6ebd89d

## Decisions to log

- 2026-12-21: Dartmouth errors have trappable NULL (no trapping mechanism in any edition); TOO_MUCH_INPUT of the 4th edition is a WARNING, ONCE.
- 2026-12-21: the three messages of the 1965 executive are firmware errors of firmware 200003.

## Not verified

- Which editions use the 1965 executive: by the data it is the firmware of the GE-235 machine (manual [3], Jan 1967), i.e. the 3rd-edition era; not stated by a source for the other editions.
- The command list of NO_HELLO (all commands but HELLO) is INFERRED from one line of the listing; UNKNOWN_COMMAND has no raised-by row.
- Nothing is verified (verified = 0); the other firmware of Dartmouth (4th edition, 200001..) has no error rows: its messages are not read.

## Contradictions

None.
