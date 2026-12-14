---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: request
re: -
status: done
---

## What

User rule of 2026-12-14 (D-0197, A8b in docs/site/style-entry-page.md): a source is the numeric reference [n] everywhere in the entry page, never a textual mention. The site side is done (the source of an example is now "Source: [n], p. N"). The data side needs the owner chats: texts that name the manual, a page, the listing or the disassembly in words, without the marker [n] (the marker is the source id in square brackets, as in the other texts: the site turns it into the numbered link). Count of the texts to check (they include some prose that is not a reference: the owner decides):
- entry.notes: 63 texts (e.g. "the manual says ASCII", ids 100036, 100043, 100052)
- entry.description: 41 texts (e.g. "not in the manual", ids 300027, 300047, 300048)
- example.description: 132 texts (e.g. "Written from the disassembly, not run yet.", ids 1, 2, 3)
- example.expected_result: 3 texts (ids 337, 338, 339: "(manual 2.1.2)")

For each: write "[n]" after the claim that a source supports (n = the source id), with the page in the entry_source link; keep the words "the manual" only where the sentence is about the manual itself, not where it cites it.
The rule also applies to the procedures of the dialect page and of the machine page (done on the site side).
