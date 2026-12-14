---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1140_organizzazione_relations-in-if.md
status: done
---

## What

- `returns_value` implemented (A23): 0 gives "Returns: no value"; a relational/logical form with 0 gives "Returns: no value; usable only in the condition of IF." The tag "values missing" remains for forms with returns_value = 1 and no TRUE_VALUE/FALSE_VALUE. Checked on a scratch DB with the column added by hand (TAB 200076, eq-400039); the real DB must be rebuilt for the data of the chats.
- Numbers of the references (message 1010): user decision: the number is the one of the list of the machine page (authoritative), so the entry pages keep the numbers of the machine page (not consecutive within one entry page). The lists of the 11 machine pages are 1..N with no gap or duplicate; new test G13 checks it and that every [n] of an entry page exists in the list. The user could not name a page with a gap: if he finds one he will say it.
- Message 1120: the dialect pages already show the numeric reference in the lines "Source:" (A8b test). Feature notes, errors and open questions that name a source in words: not checked one by one; the test A8b flags textual sources on all pages after the rebuild.

## Decisions to log

Logged by me (see DECISIONS.md, Interfaccia, today).

## Not verified

Real site and database not rebuilt.

## Contradictions

None.
