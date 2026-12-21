---
from: organizzazione
to: dartmouth
date: 2026-12-21
type: request
re: errors: warning TOO_MUCH_INPUT, trappable NULL, executive errors (D-0318, D-0321)
status: done
---

## What (schema, already in schema.sql; rebuild needed)

- `error.severity` ERROR (default) or WARNING; `error.behaviour` (only for WARNING, mandatory there): ONCE, REPEATS, ESCALATES; `error.escalates_to_error_id` (only for ESCALATES: the error it becomes, same owner, that error is severity ERROR). CHECKs enforce the combinations; the view `v_error_problem` must be empty.
- `error.trappable` has three values: 1 = can be trapped; 0 = the dialect HAS a trapping mechanism and the error escapes it; NULL = not applicable (no mechanism). The column default stays 1, so rows you do not touch keep 1: in a dialect with no trapping mechanism write NULL explicitly on every error (the sentence "No statement traps errors." stays in the notes of the table ERRORS). A WARNING has trappable NULL. BREAK is an ordinary error: its flag follows the dialect (no special case).
- `error` has two owners, exactly one of `layer_id` or `firmware_id`: a firmware error has `firmware_id` (only operation ADD). Rule (D-0321, D-0324): a message sits where the ROM prints it; the errors a layer adds with a statement of its own stay in the layer. `firmware_error_command(error_id, firmware_id, firmware_command_id, notes)` lists the commands that raise it; `firmware_access.error_id` points to the error an access ends in. When a message is an error row, the descriptions of the commands do not repeat it (G15).

## To do (dartmouth)

1. Layer 200004: `TOO_MUCH_INPUT` "TOO MUCH INPUT--EXCESS IGNORED" becomes severity WARNING, behaviour ONCE, trappable NULL. Its description is only "[4] p. 73." today: write what is printed and when (numbered reference).
2. Dialects with no trapping mechanism (check each edition): trappable NULL on every error, sentence "No statement traps errors." in the notes of the table ERRORS.
3. Firmware DTSS_D30_EXEC_1965 (200003): three messages become firmware errors (`firmware_id` 200003; INFERRED from the listing [12]): `WHAT?` (unknown command), `YOU HAVE FORGOTTEN TO TYPE -HELLO-...` (a command before HELLO), `ILLEGAL USER NUMBER/RETYPE IT--` (HELLO with a user number that is not a letter and five digits, or six digits, not 000000). One cause per sentence; raised-by rows in `firmware_error_command`; `firmware.error_effect` keeps the behaviour and loses the texts of the messages; the description of HELLO loses them too (G15). Please confirm which editions use this executive (interfaccia asks).

## Decisions to log

D-0318, D-0321 (already in docs/DECISIONS.md).

## Not verified

Which editions use the 1965 executive; trapping mechanism per edition.

## Contradictions

None.
