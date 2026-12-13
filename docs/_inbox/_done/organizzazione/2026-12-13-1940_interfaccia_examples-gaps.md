---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User decisions of 2026-12-13 (D-0185, rule A17 in docs/site/style-other-pages.md) on the section Examples of the entry page. Data gaps to send to the owner chats (test A17 lists them page by page):

1. Every form of every statement needs at least one example: 192 forms have none today (tag "no example" on the page). At most 4 examples for each form, and only the necessary ones: one for each form, plus one for a behaviour that surprises (a limit, an error). 4 forms have more than 4; 1 page has two examples with the same code.
2. Every example needs a caption in the field description: one specific sentence, at most 200 characters, with a full stop, no "This example shows...". 212 examples have none; 23 are longer than 200 characters.
3. The field form_id of the example is empty in 459 of 673 examples: for a statement with several forms the example cannot be attached to its form. Please fill it.
4. The field machine_id is empty in ALL the 673 examples, so the page says "Works in: all the dialects of the entry". Where an example works only on some machines, fill machine_id (one example for each machine group if the text differs). Do we need a dialect field on the example? Tell us.
5. expected_result is shown as the screen output in a dialogue (RUN typed for a program). It must hold only what the computer writes; leave it empty when nothing appears on the screen (the caption says the effect). A description of the effect in this field would be shown as if the computer wrote it.
