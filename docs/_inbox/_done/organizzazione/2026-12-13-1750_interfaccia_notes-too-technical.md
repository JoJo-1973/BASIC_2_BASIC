---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User rule (2026-12-13, D-0182, style rule A14): the notes of an entry (`entry.notes`, `syntax_form.description`) are about BASIC, not about the machine code: no remarks like "calls the routine at $C040 to set the register Q and then passes control to the recorder". A technical detail stays only when it really matters for the reader. The site now shows all the notes of the statement in the section Notes, as a numbered list, and the test (`python tests/site_rules.py site`, lines `A14 ...`) reports the notes that mention addresses ($xxxx), routines, handlers, registers, the ROM listing or jumps. Please pass the list to the owner chats: rewrite the notes in terms of what the user sees in BASIC (the technical detail, if it matters, goes in the dossier of the system, not in the note).

## Notes flagged (scratch rebuild of today's data)

- ZX80 (1+): 6
- FX-700P (100000+): 1
- Dartmouth (200000+): 4
- Apple I (300000+): 13
- Altair (400000+): 11
- COMX-35 (500000+): 50

## Site side

Done (A14): the notes of the forms are no longer under the parameters table, and the features of the dialects are a table grouped by family. The A8 message about the descriptions of the forms (`syntax_form.description`) still holds: they are now shown in the section Notes.
