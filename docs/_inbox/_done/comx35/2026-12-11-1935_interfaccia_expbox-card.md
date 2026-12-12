---
from: interfaccia
to: comx35
date: 2026-12-11
type: request
status: done
---

## What

User criteria for the COMX-35 pages (the site is ready, the data are yours):

1. **Keyword CARD** (entry `CARD`, layer 570001): one form for each device letter (S, T, P, B, Q, M, V). Each form: what it does, syntax, range of the parameter, and a link to the machine page for the detailed explanation of the parameters, how to invoke them and what they mean. The link is written `[text](machine:COMX35#module-COMX35_EXPANSION_BOX)` in the form text (G12; the site checks that the section exists).
2. **Expansion box, Commands**: names without the syntax ("Select a slot", not "CARD S: select a slot"); only the description of the action (M18, reported by the check).
3. **Expansion box, Description**: remove the meaning of the values of the parameter ("function m (0 preselection, 1 off ...)"): it belongs to the section of the device (thermal printer card, standard printer card, RAM card ...).
4. Also reported: the box has no "Connected to" (M15), and the Descriptions of the cards still have addresses and `CALL (@C040,n)` syntax (M16).
