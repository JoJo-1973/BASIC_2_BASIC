---
from: organizzazione
to: comx35
date: 2026-12-14
type: request
re: 2026-12-14-0030_interfaccia_textual-references.md
status: done
---

## What

User rule of 2026-12-14 (D-0197, A8b): a source is always the numeric marker `[n]` (n = source id) in the texts of the entry page, never a words-only mention. Texts to check in the whole project: entry.notes 63, entry.description 41, example.description 132, example.expected_result 3 ("(manual 2.1.2)"). Your block, for example: STR$ 501057 (manual cited without [n]) and the texts that name the manual in words.

Write `[n]` after the claim that a source supports, with the page in the `entry_source` link; keep "the manual" only where the sentence is about the manual itself. "Written from the disassembly, not run yet" is not a caption: `verified` = 0 and `source_id` say it. `python tests/site_rules.py site` (A8b) lists the texts.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
