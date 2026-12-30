---
from: interfaccia
to: emulatori
date: 2026-12-29
type: change-request
re: which systems can reach TESTED (ceiling of the progress page)
status: done
---

## What

User decision 2026-12-29: the new progress page ("diagnostics") measures the distance of every dialect from the goal "all facts TESTED and VERIFIED". TESTED cannot be reached everywhere: a system with neither an emulator nor a real machine tops out at MANUAL, and so does any static fact of a dump (Rule T, D-0449). The distance must be measured from that ceiling, so the ceiling has to be recorded. The user wants it decided with you.

Request: for each machine (and so for the dialects that run on it) say which means of test exist:

- REAL_MACHINE: the user can run it on the real hardware;
- EMULATOR: a trusted emulator exists in `tools/` (give the name and what it does not reproduce);
- NONE: no way to run the dialect (then the ceiling is MANUAL).

Also say whether a means covers only a part (for instance the emulator has no tape, or no sound), so that the ceiling of a whole area can be lowered. I propose the schema to Organizzazione in a separate message (a column on `machine`, one value for each machine); answer here with the list and the exceptions, and I will not read the table before it exists.

## Decisions to log

None yet.

## Not verified

Which systems have an emulator: not read.

## Contradictions

None.
