---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: how loops and subroutines are stored in memory (CONTROL_STRUCTURES), the SUBROUTINES/FOR features, and the SYS_NO_EFFECT action with its site display
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Control structures and SYS_NO_EFFECT

## Loops and subroutines in memory (table CONTROL_STRUCTURES)

- `control_structure_kind` (vocabulary in `data/base.sql`: FOR, GOSUB, WHILE, DO, REPEAT, USER_FUNCTION, PROCEDURE, ON_ERROR, BLOCK, CASE), `control_structure` (one row per kind a dialect has: storage, location, frame size, depth limit, overflow/underflow error, optional variable kind) and `control_structure_field` (fields of one frame). Table kind `CONTROL_STRUCTURES` (id 12): every dialect needs a `table_status` row for it.
- Yes/no behaviours are features: FOR_STEP, NEXT_VARIABLE, FOR_LIMIT_EVALUATED, FOR_VALUE_AFTER_LOOP, FOR_NESTING_CHECK, FOR_REENTRY; section SUBROUTINES: GOSUB_NESTING, GOSUB_RECURSION. The FOR/NEXT/GOSUB/RETURN/DEF FN entries show the table (rule in `action_table_kind`).
- Checklist for a new dialect: fill CONTROL_STRUCTURES (or state in `table_status` why not) and the features above.
- Data: every dialect of the database has rows (ZX80: FOR in the variables area, GOSUB on the machine stack; Altair: FOR and GOSUB on the 8080 stack; FX-700P: tables of fixed size, no stack pointer, sizes in nibbles; Dartmouth: `docs/systems/dartmouth.md`; Apple I, COMX-35: their dossiers).

## SYS_NO_EFFECT

- The action SYS_NO_EFFECT (a token that exists but does nothing or is rejected) is never an equivalence: `v_action_cover` leaves it out, and the site also leaves it out of the fallback cover (database without the view), of the entry's "No equivalent in" list and of the translator.
- Entry page: shown with its note under the heading "Effect" (no link to actions.html: it has no row there), or under "Equivalents in other dialects" if the form has other actions too. The group SYSTEM does not appear in the actions table. Forms with it have an action: no Gaps entry.
- Dialect page: panel "Tokens with no effect" (nav link with count, only if there are rows): one row per form with SYS_NO_EFFECT: entry link, rebuilt syntax, the note of `form_action` (what happens). The note shown is the one of the dialect's last layer that has one (`form_action_note` through `v_dialect_form_action_note`, read by `SiteData.action_note`), else `form_action.notes`; the entry page lists the notes that differ by dialect under the general one (`.dnotes`). The notes per layer are written by the Apple I chat. Without the table the site is unchanged.
