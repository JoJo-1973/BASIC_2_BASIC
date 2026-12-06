---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Control structures, SYS_NO_EFFECT, ASCII control names; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Control structures, SYS_NO_EFFECT, ASCII control names

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 74,75,78,79,95,96; phase 3 consolidates -->

### Standard ASCII control names (site)

For machines with `machine.char_encoding` ASCII or ASCII_BIT7 the dialect page shows the standard control-code name from `ascii_control`, computed on `code & $7F`. Character codes: CONTROL cells show the abbreviation as the label; other cells get it as a small secondary label under the code; tooltip: abbreviation, full name, aliases. Keyboard codes: abbreviation as a secondary label under the software code (the key legend stays primary), also in the "Keys without a hardware position" list. PROPRIETARY or NULL: never shown. Without the table or the column the site is unchanged. Implemented in `SiteData.ascii_name`, `templates/dialect.html`, `style.css` (`.ascii-ab`, `.kn`).

## Loops and subroutines in memory (table CONTROL_STRUCTURES)

- Schema: `control_structure_kind` (vocabulary in `data/base.sql`: FOR, GOSUB, WHILE, DO, REPEAT, USER_FUNCTION, PROCEDURE, ON_ERROR, BLOCK, CASE), `control_structure` (one row per kind a dialect has: storage, location, frame size, depth limit, overflow/underflow error, optional variable kind) and `control_structure_field` (fields of one frame). Table kind `CONTROL_STRUCTURES` (id 12): every dialect needs a `table_status` row for it.
- Yes/no behaviours are features (FOR_STEP, NEXT_VARIABLE, FOR_LIMIT_EVALUATED, FOR_VALUE_AFTER_LOOP, FOR_NESTING_CHECK, FOR_REENTRY; section SUBROUTINES: GOSUB_NESTING, GOSUB_RECURSION). The FOR/NEXT/GOSUB/RETURN/DEF FN entries show the table (rule in `action_table_kind`).
- Data entered so far: ZX80 (FOR in the variables area, GOSUB on the machine stack); Dartmouth (2026-11-29, see its section); Altair BASIC 1.0 (2026-11-29: FOR and GOSUB on the 8080 stack). FX-700P (2026-11-29: FOR and GOSUB tables of fixed size, no stack pointer; sizes in nibbles). To do: Apple I (its chat).
- Checklist for a new dialect: fill, besides the older tables, CONTROL_STRUCTURES (or state in `table_status` why not) and the features above.

### SYS_NO_EFFECT (site)

The action SYS_NO_EFFECT (a token that exists but does nothing or is rejected) is never an equivalence: `v_action_cover` leaves it out, and the site also leaves it out of the fallback cover (database without the view), of the entry's "No equivalent in" list and of the translator. On the entry page it is shown with its note under the heading "Effect" (no link to actions.html: it has no row there), or "Equivalents in other dialects" if the form has other actions too. The group SYSTEM does not appear in the actions table (no cells, so no empty group). Forms with it have an action: no Gaps entry. Dialect page: panel "Tokens with no effect" (nav link with count, only if there are rows): one row per form of the dialect's entries with SYS_NO_EFFECT: entry link, rebuilt syntax, the note of `form_action` (what happens). No equivalences. The note shown is the one of the dialect's last layer that has one (`form_action_note` through `v_dialect_form_action_note`, read by `SiteData.action_note`), else `form_action.notes`; the entry page lists the notes that differ by dialect under the general one (`.dnotes`). The data (notes per layer) are written by the Apple I chat, not by this one; without the table the site is unchanged.
