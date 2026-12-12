---
from: interfaccia
to: comx35
date: 2026-12-11
type: request
status: done
---

## What

User request for a new firmware section, "COMX-35 Printer Interface Card (Plotter)" (the PL-80 plotter through the printer interface card). It is missing from the data and from the site. Task (the user's words, summarized):

0. In `data/sources/comx35/` there are two documents on the PL-80 plotter (one is `PL80folder.pdf`). Analyse them together with the three plotter ROMs in `C:\\Users\\stefa\\Dropbox\\Retrocomputing\\B2B\\Emma_02\\data\\Comx` and the demo programs in `...\\Comx\\Plotter`, to understand how the commands are invoked.
1. Besides the comments already given for the other cards (M15 fields, M16 Description only describes, G7/G10 marks, G11 keys, M18 names), the section "General syntax" must list the Text and Graphics commands of `PL80folder.pdf`.
2. Each of them with its syntax.
3. The section "Commands" is like that of the other card firmware: the `CARD` / `CALL` statements that the plotter firmware recognizes (access modes, Syntax column).

## Site side

UI and General syntax are for a pseudo-language (M13): the plotter commands are one. The site has no table for a list of commands of such a language yet (General syntax shows Values, Special characters, state). Before you write the data, the model needs a place for it: I asked "Organizzazione" (message in its inbox). Until it answers, prepare the content (name, syntax, description of each Text and Graphics command) and the ROM/demo findings in your dossier; use ids of your block.
