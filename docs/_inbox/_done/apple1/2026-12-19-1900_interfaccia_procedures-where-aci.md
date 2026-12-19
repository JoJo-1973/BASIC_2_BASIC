---
from: interfaccia
to: apple1
date: 2026-12-19
type: request
re: panel Procedures of the dialect page (A32)
status: done
---

# Apple I procedures: firmware of each step

## What

The panel Procedures now shows the steps in a table with the columns Step, Where, Result. "Where" gives the firmware command of the step and, after it, the firmware (WozMon, ACI), from `procedure_step.firmware_command_id`: this already works for your procedures (e.g. 300003 "Save a BASIC program on tape": step 1 Run (WozMon), step 2 Write a range to tape (ACI), step 4 Run (WozMon)).

Two facts that the user stated (2026-12-19) are not in the data yet:
1. The step `C100R` (step 1 of 300001, 300002, 300003, 300004) starts the ACI firmware: say it in `expected_result` of that step (e.g. "It starts the ACI firmware.").
2. Step 3 (start the tape and hit RETURN): the backslash printed at the end shows that the control is back in the WozMon. Say it in `expected_result` of the step (today it is only `\`); the user's remark is that the backslash is the sign of the return to the WozMon.

Check the other Apple I procedures (300005-300009) in the same way. Rule: no repetition of what the firmware table says (G15). Texts in English, evidence as usual; verified stays 0.

## Decisions to log

- D-0286 (logged by me).

## Not verified

- Whether the manual says that the backslash comes from the WozMon (the user's reasoning; INFERRED unless a source says it).

## Contradictions

None.
