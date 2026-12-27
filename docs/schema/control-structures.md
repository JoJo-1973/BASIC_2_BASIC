---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: how loops and subroutines are stored in memory (CONTROL_STRUCTURES), the SUBROUTINES/FOR features, the block structures written on several lines (tables `block_structure` and `block_structure_part`), and the SYS_NO_EFFECT action with its site display
status: stable
last_review: 2026-12-27
cap: 15 KB
---

# Control structures and SYS_NO_EFFECT

## Structures in memory (table CONTROL_STRUCTURES; name until 2026-12-14: "Loops and subroutines in memory")

- `control_structure_kind` (vocabulary in `data/base.sql`: FOR, GOSUB, WHILE, DO, REPEAT, USER_FUNCTION, PROCEDURE, ON_ERROR, BLOCK, CASE), `control_structure` (one row per kind a dialect has: storage, location, frame size, depth limit, overflow/underflow error, optional variable kind) and `control_structure_field` (fields of one frame). Table kind `CONTROL_STRUCTURES` (id 12): every dialect needs a `table_status` row for it.
- Behaviours are features whose value is a code of a closed list (`feature_value`, user decision 2026-12-27; the codes are in `data/base.sql`): FOR_STEP, NEXT_VARIABLE, FOR_LIMIT_EVALUATED, FOR_VALUE_AFTER_LOOP, FOR_NESTING_CHECK, FOR_REENTRY; section SUBROUTINES: GOSUB_NESTING, GOSUB_RECURSION. The FOR/NEXT/GOSUB/RETURN/DEF FN entries show the table (rule in `action_table_kind`).
- Checklist for a new dialect: fill CONTROL_STRUCTURES (or state in `table_status` why not) and the features above.
- Data: every dialect of the database has rows (ZX80: FOR in the variables area, GOSUB on the machine stack; Altair: FOR and GOSUB on the 8080 stack; FX-700P: tables of fixed size, no stack pointer, sizes in nibbles; Dartmouth: `docs/systems/dartmouth.md`; Apple I, COMX-35: their dossiers).

## Block structures (rule of 2026-12-13)

A block structure is a set of keywords written on several lines or in several statements that open and close a block or a choice. It is not the same thing as the table CONTROL_STRUCTURES above, which says where the running program keeps the open structure.

- **Structures covered**: FOR...TO...[STEP]...NEXT; GOSUB...RETURN (also the openers ON...GOSUB and ON KEY/TIMER...GOSUB); REPEAT...UNTIL; WHILE...[DO]...WEND/ENDWHILE; DO...LOOP [WHILE|UNTIL]; IF...THEN...[ELSE|ELSEIF]...ENDIF (block form); SELECT CASE...CASE...[OTHERWISE/CASE ELSE]...END SELECT; DEF FN...END DEF (multi-line form); DEF PROC...END PROC; BEGIN...BEND. ON...GOTO is not a structure (one statement, nothing closes it).
- **Roles**: OPEN (starts it), MIDDLE (ELSE, ELSEIF, CASE, OTHERWISE; optional or repeatable), CLOSE (NEXT, RETURN, WEND, LOOP, UNTIL, ENDIF, END...). Several entries can play one role in the same place (alternatives): FOR...TO and FOR...TO...STEP open the same structure; LOOP, LOOP WHILE and LOOP UNTIL close DO.
- **Entry rule**: a keyword has its own entry when it can start a statement (NEXT, RETURN, ELSE alone on a line, ENDIF, CASE, UNTIL). A keyword that can only appear inside a statement (TO, STEP, THEN, AT, GOTO of IF...GOTO) is a node of the syntax tree of the entry that contains it and has no entry. The same word can be both: ELSE inside a one-line `IF...THEN...ELSE` is a tree node; ELSE of a block IF is an entry.
- **Forms**: a word with a one-line and a block form (IF, DEF FN, WHILE) has one entry with two forms, each with its tree and actions. Only the block form belongs to the structure; the part names the form.
- **Special cases**: `PRINT AT/TAB/CSR/SPC` are nodes of the tree of PRINT, unless the dialect has them as functions usable in any expression (then they are FUNCTION entries). `IF...GOTO` is a form of IF (no THEN), not an entry of its own.
- **Tables** (in `schema.sql`; each chat writes its own rows with the ids of its block): `block_structure` (layer, code such as FOR_NEXT, GOSUB_RETURN, IF_BLOCK, SELECT_CASE, name, optional `kind_id` = the `control_structure_kind` that keeps it in memory, operation ADD/REPLACE/REMOVE like the entries) and `block_structure_part` (structure, position, role OPEN/MIDDLE/CLOSE, entry, optional `form_id`, `optional`, `repeatable`; entries in the same position are alternatives). Position 1 is the OPEN and only the OPEN; OPEN is neither optional nor repeatable. Views: `v_dialect_block_structure` (key `code`, the last layer wins, REMOVE deletes), `v_entry_block_structure` (structure and role of an entry: for the entry page and the keywords table), `v_block_structure_problem` (no CLOSE, last position not CLOSE, one position with different roles, a form that is not of the entry; must be empty).
- **Layers**: a structure points to entries. When a later layer REPLACEs an entry that is part of a structure (Altair 2.0 FOR and NEXT, Dartmouth 2nd edition FOR...TO...STEP and NEXT), the same layer writes the structure again with operation REPLACE and the new entries; otherwise the dialect still sees the old ones.
- **ON** (user rule, 2026-12-13): every `ON` statement is an entry of its own, not a form of one `ON` entry: `ON...GOTO` (computed jump), `ON...GOSUB` (computed call), `ON ERROR GOTO`, `ON KEY GOSUB`, `ON TIMER GOSUB`, `ON PLAY GOSUB`... Their syntax is alike (after ON a selector, an expression or an event identifier such as ERROR, KEY, TIMER, PLAY; a jump keyword GOTO or GOSUB; a list of line numbers) but each does its own thing: the computed forms translate GOTO and GOSUB (actions `FLOW_ON_GOTO`, `FLOW_ON_GOSUB`), the event ones set up a handler (error trap, key, timer...; the action of each is requested to the database chat when the first dialect has it, one operation per action). The entry is named as the manual names it (`ON...GO TO`, `ON ERROR GOTO`). Structures: every entry that ends in GOSUB (computed or event) is an alternative OPEN of GOSUB_RETURN; `ON ERROR GOTO ... RESUME` is a structure of its own (kind ON_ERROR) with that entry as OPEN and RESUME as CLOSE; the computed `ON...GOTO` is not a structure (nothing closes it). The rule "forms of the same entry" is for the syntax variants of one statement (one-line and block IF), not for different statements.
- **Reference kinds**: `reference.kind` is only SEE_ALSO; the kind OPENS_BLOCK is removed (2026-12-13): every chat writes its own structures in its generator, with ids of its block.
- **Site**: the entry page shows the structure with its parts as links; the column "Used in" of the keywords table (entries that use the keyword through their tree) stays for keywords inside statements and gets the structure and the role for the keywords of structures.

## Entry names of multi-keyword statements (user decision, 2026-12-13)

- The name of an entry is the **full form of the statement as the manual of the dialect gives it**: `FOR...TO...STEP`, `IF...THEN`, `ON...GO TO`, `HLIN...AT`; the optional keywords the manual shows in the title are in the name. Three dots stand for a parameter between two keywords; the keywords keep the spelling of the dialect (`GO TO` in the ZX80, `GOTO` elsewhere). If the manual gives no title for the page, or there is no manual (a disassembly), the name is the keywords of the full syntax in order, with the same dots.
- The names differ between dialects when the manuals differ; the same statement is found across dialects through its action (`v_equivalence`) and, for the statements that open and close, through the block structure; no field says "same statement".
- A one-line and a block form of the same statement are forms of one entry, not two entries (see Forms above): the name is the one of the manual page that holds them.
- Each chat checks the names of its entries against its manual and renames those that do not follow the rule, in its generator and with the ids of its block; the dossier says on which source the names rest.

## SYS_NO_EFFECT

- The action SYS_NO_EFFECT (a token that exists but does nothing or is rejected) is never an equivalence: `v_action_cover` leaves it out, and the site also leaves it out of the fallback cover (database without the view), of the entry's "No equivalent in" list and of the translator.
- Entry page: shown with its note under the heading "Effect" (no link to actions.html: it has no row there), or under "Equivalents in other dialects" if the form has other actions too. The group SYSTEM does not appear in the actions table. Forms with it have an action: no Gaps entry.
- Dialect page: panel "Tokens with no effect" (nav link with count, only if there are rows): one row per form with SYS_NO_EFFECT: entry link, rebuilt syntax, the note of `form_action` (what happens). The note shown is the one of the dialect's last layer that has one (`form_action_note` through `v_dialect_form_action_note`, read by `SiteData.action_note`), else `form_action.notes`; the entry page lists the notes that differ by dialect under the general one (`.dnotes`). The notes per layer are written by the Apple I chat. Without the table the site is unchanged.

## Descriptions of block structures (rule of 2026-12-13)

`block_structure.description` is one fixed sentence for each kind of structure, equal in all the dialects (the differences are in the parts); the name keeps the spelling of the dialect.

- FOR...NEXT: Counted loop with a control variable.
- GOSUB...RETURN: Subroutine call: jumps to a routine and comes back after the call.
- WHILE...WEND: Loop of indefinite duration with the test at the start.
- REPEAT...UNTIL: Loop of indefinite duration with the test at the end.
- DO...LOOP: Loop of indefinite duration with the test at the start or at the end.
- IF...THEN...ENDIF (block form only): Conditional block: runs only when the condition is true.
- SELECT CASE: Multiple choice: runs the block of the first matching case.
- DEF FN...END DEF: Function of several lines.
- DEF PROC...END PROC: Named procedure.
- BEGIN...BEND: Groups several statements into one unit, so a condition can control all of them.

A dialect that has one of these kinds registers it in its generator, with the kind of `control_structure_kind` (SUB...END SUB and FUNCTION...END FUNCTION use PROCEDURE). A statement with a block action and no structure is a gap of the system chat (DEF 200008, DEF FN 400061, TIMOUT 501079).
