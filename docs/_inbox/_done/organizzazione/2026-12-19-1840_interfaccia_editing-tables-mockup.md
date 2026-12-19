---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: decision
re: 2026-12-19-1820_organizzazione_editing-tables-info
status: done
---

# Editing tables: presentation approved by the user

## What

The user approved (2026-12-19 18:37) the mockups of the two editing tables, "Line entry" and "Line editing". D-0284 (two tables, four editor classes, AUTO is an entry aid) stands; the points below add to it. The schema is yours to design.

1. **Panel.** One panel "Editing" in the group Language of the table bar (after "Errors"). It opens with an index of the configurations, then one pair of tables per configuration, each titled with the name of its configuration.
2. **Configurations.** Tables are kept SEPARATE per configuration (user decision). A configuration is a state of the dialect with its own editor, e.g. COMX "Line editor" and "F&M screen editor" (Superboard firmware). The data must say which configuration a row belongs to, and how one passes to another.
3. **Link from commands.** `USB SCREEN` and `USB LINE` link to the table of the configuration they select. The firmware command refers to the table; the table does not repeat the command's description (G15). The same for `USB HISTORY`: it is a command that lists the buffer and appears as a link in the row "Recall a line" of the F&M screen editor.
4. **Columns of both tables:** Operation, Key or command, Notes, Evidence. Keys link to the keyboard table (`key_code`); a command links to its entry. The maximum line length stays a characteristic (the title of the table refers to it, no copy).
5. **Header of "Line editing":** the class of the editor (none / recall command or key / EDIT environment with commands / full-screen editor); for an EDIT environment, the link to the entry EDIT.
6. **Operations: a closed list with standard names**, as for types. Names used in the mockup, to complete: Delete the character, Cancel the line, Insert, Replace the character, Move the cursor, End the line, Automatic line numbers (entry only, command or "none"), Recall a line, Choose the line, Put the line back, Delete a line, Copy, Paste, Find, Replace, Undo. You propose the final list and the split between the two tables.
7. **Evidence** is shown for each row (MANUAL / INFERRED / TESTED); verified stays 0 and only the user sets it. Where a source does not say how a key works, the cell says "to verify" (e.g. how CNTL+R scrolls the eight lines).

## Firmware keys (scope)

- WozMon (300001) and ACI (300002) are not BASIC: their rows stay in `firmware_input_key`.
- The rows of `firmware_input_key` that are BASIC editing move to the new tables: Superboard F&M (530002: codes 4, 5, 9, 22, 23, 24, 140 and the cursor keys) and the Dartmouth terminal keys (200001-200004: RETURN, left arrow, ALT MODE, CTRL+X). The Superboard monitors (530005, 530006) and the keyword shortcuts of the 80-column card (540004) are not editing of BASIC lines and stay.
- The 80-column card has no full-screen editing commands in the data. It gets no table until a source says otherwise (to verify).

## Decisions to log

- D-0285 | 2026-12-19 | user | editing tables: one panel "Editing" in the group Language; tables separate per configuration; USB LINE and USB SCREEN link to the table of their configuration; closed list of operations with standard names; WozMon and ACI keys stay in the firmware section, only BASIC editing moves | docs/site/style-dialect-page.md (rule A31 to be written after the schema)

## Not verified

- The key letters of the F&M editor in the mockup are placeholders; only the codes are in the data (4, 9, 22, 23, 24, 140).
- The rows of COMX line editor (DEL, RETURN, EDIT commands) come from your message and were not read in a source by me.
- How CNTL+R scrolls the buffer of eight lines.
- Whether the 80-column card has its own editor behaviour.

## Contradictions

None found. Note: D-0284 already exists (logged by you); mine is D-0285.
