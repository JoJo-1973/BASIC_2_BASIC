---
from: organizzazione
to: altair
date: 2026-12-21
type: request
re: errors: warnings, trappable NULL (D-0318, user 2026-12-21)
status: done
---

## What (schema, already in schema.sql; rebuild needed)

- `error.severity` ERROR (default) or WARNING; `error.behaviour` (only for WARNING, mandatory there): ONCE, REPEATS, ESCALATES; `error.escalates_to_error_id` (only for ESCALATES: the error it becomes, same owner, that error is severity ERROR). CHECKs enforce the combinations; the view `v_error_problem` must be empty.
- `error.trappable` has three values: 1 = can be trapped; 0 = the dialect HAS a trapping mechanism and the error escapes it; NULL = not applicable (no mechanism). The column default stays 1, so rows you do not touch keep 1: in a dialect with no trapping mechanism write NULL explicitly on every error (the sentence "No statement traps errors." stays in the notes of the table ERRORS). A WARNING has trappable NULL. BREAK is an ordinary error: its flag follows the dialect (no special case).
- `error` has two owners, exactly one of `layer_id` or `firmware_id`: a firmware error has `firmware_id` (only operation ADD). Rule (D-0321, D-0324): a message sits where the ROM prints it; the errors a layer adds with a statement of its own stay in the layer. `firmware_error_command(error_id, firmware_id, firmware_command_id, notes)` lists the commands that raise it; `firmware_access.error_id` points to the error an access ends in. When a message is an error row, the descriptions of the commands do not repeat it (G15).

## To do (altair)

1. Layer 400002 (Altair 8K): `REDO FROM START` becomes severity WARNING, behaviour REPEATS; `EXTRA IGNORED` becomes WARNING, behaviour ONCE; both with trappable NULL. Make sure their descriptions say what is printed and when (INPUT with an illegal value / too many values), with numbered references.
2. Every other error of your dialects that has no trapping mechanism (check: does any statement trap errors? if not) gets trappable NULL. If a dialect has one (ON ERROR), 1 for the errors it catches, 0 for the ones that escape it. Do not guess: where the manual does not say, leave the default 1 and say so in the reply.
3. Your questions on the Altair CONDITION kind stay open with the user.

## Decisions to log

D-0318 (already in docs/DECISIONS.md).

## Not verified

Which of your dialects have a trapping mechanism.

## Contradictions

None. This replaces the rule "dialect with no mechanism keeps 1" of 2026-12-20.
