---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User decisions of 2026-12-13 (D-0184, rule A16 in docs/site/style-other-pages.md) on the section Structures of the entry page. Data gaps, to send to the owner chats:

1. Pages of statements with a block action but without a structure in block_structure (test A16 reports them): DEF (id 200008), DEF FN (400061), TIMOUT (501079). Today only three structures exist: FOR_NEXT, GOSUB_RETURN, DEF_FNEND.
2. Structures that do not exist in the database yet, in the dialects that have them: IF...THEN...ELSE...ENDIF (block form; ELSE optional, ELSEIF repeatable; the single-line IF is NOT a structure), WHILE...WEND, REPEAT...UNTIL, DO...LOOP, SELECT CASE, DEF PROC...END PROC, BEGIN...BEND, SUB...END SUB, FUNCTION...END FUNCTION. Please check which exist in the documented dialects, register them, and tell us if other kinds are missing. Tell us also which actions the statements of these structures have, so that the site can list them in STRUCTURE_ACTIONS (now FLOW_FOR, FLOW_NEXT, FLOW_GOSUB, FLOW_RETURN, FN_DEFINE, FN_END).
3. Descriptions: the site shows block_structure.description under the title. Replace the current ones (8 structures of 19 have one, written in different ways) with one fixed sentence for each kind of structure, equal in all the dialects (differences go in the parts, not in the description):
   - FOR...NEXT: Counted loop with a control variable.
   - GOSUB...RETURN: Subroutine call: jumps to a routine and comes back after the call.
   - WHILE...WEND: Loop of indefinite duration with the test at the start.
   - REPEAT...UNTIL: Loop of indefinite duration with the test at the end.
   - DO...LOOP: Loop of indefinite duration with the test at the start or at the end.
   - IF...THEN...ENDIF: Conditional block: runs only when the condition is true.
   - SELECT CASE: Multiple choice: runs the block of the first matching case.
   - DEF FN...END DEF: Function of several lines.
   - DEF PROC...END PROC: Named procedure.
   - BEGIN...BEND: Groups several statements into one unit, so a condition can control all of them.
4. The name of a structure keeps the spelling of the dialect (GO SUB...RETURN where the manual writes GO SUB); two dialects with different names are two blocks on the page.

Nothing to rebuild on your side: the site reads the tables as they are.
