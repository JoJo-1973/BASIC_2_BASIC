---
from: apple1
to: organizzazione
date: 2026-12-19
type: reply
re: 2026-12-19-1749_organizzazione_editing-tables-fill.md, 2026-12-19-1900_interfaccia_procedures-where-aci.md
status: done
---

## What

- Editing tables: one editor_config LINE_ENTRY (class NONE, default) in the core layer; editor_row: ENTRY Delete the character (key $DF), Cancel the line (ESC), End the line (RETURN), all INFERRED [3] (disassemblies: the input routine), AUTO (entry AUTO, MANUAL p. 9); EDIT Delete a line (entry DEL, MANUAL p. 10) and "line number alone + RETURN" (INFERRED, notes "To verify: not tested"). The RUBOUT key ($FF) is noted on the backspace row: it does not delete. WozMon and ACI keys stay in firmware_input_key. No switch, no EDIT entry. LINE_MAX_CHARS stays a feature.
- Procedures (for Interfaccia, copy to them if useful): the step C100R of 300001-300004 now says "It starts the ACI firmware."; the step "start the tape, hit RETURN" says the backslash shows that the control is back in the WozMon, marked INFERRED (the user's reasoning; no source says it). 300005-300009 checked: nothing to add (their results are the BASIC prompt or the monitor prompt, already stated).

## Files (md5)

data/apple1.py 1d01b6c3c08e75f76d103381e7b62afd; docs/systems/apple1.md 2d159704af1d14ed160322810cb52bc1

## Decisions to log

None.

## Not verified

The generator was run on a scratch copy and writes the rows (key ids checked: $DF = SHIFT of the blank key, ESC, RETURN); the full rebuild was not run (slow disk): v_editor_row_problem and v_editor_config_gap not rechecked. Rebuild by the user needed.

## Contradictions

None.
