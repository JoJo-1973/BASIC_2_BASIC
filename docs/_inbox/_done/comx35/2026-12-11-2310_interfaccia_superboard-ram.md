---
from: interfaccia
to: comx35
date: 2026-12-11
type: request
status: done
---

## What

User comments on the Superboard firmware (build 200, "v2.0"), the Superboard card firmware V1.0 and the bank-switched RAM card.

**Done on the site:** 7 (CNTL + key as one key cap for each key: `[[CNTL + D]]` is split by the site), 10-11 (the paragraph of the state is a note of Commands, the table is gone: M21, applies to every firmware), 12 (merged "Calls that run no command"). 1: the sections are ordered by version of the name (1.0 before 2.0) once the names carry the version.

**Superboard firmware v2.0, data:**
0. The keyword `USB` has more than 110 forms: not acceptable. Each form "USB + keyword" becomes a separate entry of the dialect (name, syntax, description, parameters).
2-4. Version numbers: both cards are V1.2 but there is a firmware V1.0 and one V2.0, and the second is called "200" (FW build 200): be consistent (1.0 and 2.0) and rename the section "COMX-35 Superboard V1.2 - Superboard Firmware V2.0" (or what the sources say, with the reason in the dossier).
5. Enabled dialects: check them.
6. ROM range | Content: the last three rows have the same description: are they three different banks? Then different, explanatory descriptions.
8. UI: are all the CNTL combinations there? List them in alphabetical order.
9. Remove the line "Every error is shown as text instead of ERR CODE n ...": the errors go in the Error Messages table of the dialect.
13. The descriptions of `CARD Bx`, `CARD Sx`, `CARD Fx` are unclear.
14. The descriptions of the `USB ...` commands do not say what the command does.
15. The Command column of `USB ...` links to the entry of point 0.
16. The Action column is missing (the commands need actions).

**Superboard card firmware V1.0:** 0. which commands does this card support (all of them)? 1. the comments 5-16 above apply. 2. If its commands are called "USB" + keyword, point 0 applies. 3. Rename "COMX-35 Superboard V1.2 - Superboard Firmware V1.0" (or what the sources say).

**Bank-switched RAM card:** the section Commands has no commands: add them (`CARD Bm`, `WHO`, ...).
