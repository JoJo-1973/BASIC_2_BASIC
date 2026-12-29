---
owner: chat "Interfaccia web"
scope: standing style rules of the Memory group of the dialect page (Program in memory, Variables in memory, Structures in memory): map of the areas, pointer tables, sources
status: stable
last_review: 2026-12-29
cap: 15 KB
---

# Style rules of the Memory panels (owner: chat "Interfaccia web")

## A65 — Map of the areas in memory, pointers with decimal address and sources (user decision 2026-12-29, mockups)

- Panels "Program in memory" and "Variables in memory" start with a map of the areas, drawn from `memory_pointer` (area PROGRAM, VARIABLES and the pairs START + END of OTHER; a single pointer of OTHER, such as a stack pointer or a buffer, is not an area). One box for each area, in memory order: title, "start → end" with the name of the pointer (a fixed address is written `$XXXX`), the note of the pointer under it for the pairs of OTHER.
- The width never says the size. Signs of what is not known: a dashed edge with "?" for a limit with no pointer; a "?" between two areas that are not known to touch (they touch only when the END pointer of the first has the name of the START pointer of the next); dashed boxes under the map, "position not known", for an area of `memory_area` with no pointer. The legend follows the map.
- Pointer tables: the address in hexadecimal and decimal ("$4008 16392, 2 bytes"; fixed: "$4028 16424"); the sources of the row (`fact_source`) after the notes; the column Ev. stays (user decision). The same sources after the description of the layout fields (program line, variables, fields of a structure) and of the structures in memory.
- Test: `check_memory_map` (no text None, no gap at an end or two in a row, legend present).
