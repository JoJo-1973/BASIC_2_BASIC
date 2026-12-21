---
from: organizzazione
to: fx700p
date: 2026-12-21
type: request
re: errors: trappable NULL where there is no trapping mechanism (D-0318)
status: done
---

## What (schema, already in schema.sql; rebuild needed)

- `error.severity` ERROR (default) or WARNING; `error.behaviour` (only for WARNING, mandatory there): ONCE, REPEATS, ESCALATES; `error.escalates_to_error_id` (only for ESCALATES: the error it becomes, same owner, that error is severity ERROR). CHECKs enforce the combinations; the view `v_error_problem` must be empty.
- `error.trappable` has three values: 1 = can be trapped; 0 = the dialect HAS a trapping mechanism and the error escapes it; NULL = not applicable (no mechanism). The column default stays 1, so rows you do not touch keep 1: in a dialect with no trapping mechanism write NULL explicitly on every error (the sentence "No statement traps errors." stays in the notes of the table ERRORS). A WARNING has trappable NULL. BREAK is an ordinary error: its flag follows the dialect (no special case).
- `error` has two owners, exactly one of `layer_id` or `firmware_id`: a firmware error has `firmware_id` (only operation ADD). Rule (D-0321, D-0324): a message sits where the ROM prints it; the errors a layer adds with a statement of its own stay in the layer. `firmware_error_command(error_id, firmware_id, firmware_command_id, notes)` lists the commands that raise it; `firmware_access.error_id` points to the error an access ends in. When a message is an error row, the descriptions of the commands do not repeat it (G15).

## To do (fx700p)

1. For each dialect you own: does any statement trap errors (ON ERROR, ERR_TRAP, or similar)? If not, write trappable NULL on every error of that layer and keep "No statement traps errors." in the notes of the table ERRORS. If yes, 1 for the errors it catches and 0 for those that escape it (BREAK included: it follows the dialect). Where the manual does not say, leave the default 1 and say so in the reply.
2. If a dialect prints a message that does not stop the program (a warning), it becomes severity WARNING with its behaviour; tell me if you find one.
3. Messages of a monitor or program with no BASIC statement go to the firmware errors (apple1: WozMon and ACI show only a backslash or an asterisk, no message: nothing to move, they stay in `error_effect`).

## Decisions to log

D-0318 (already in docs/DECISIONS.md).

## Not verified

Whether each dialect has a trapping mechanism.

## Contradictions

None.
