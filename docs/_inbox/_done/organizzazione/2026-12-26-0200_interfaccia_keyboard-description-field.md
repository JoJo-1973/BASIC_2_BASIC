---
from: interfaccia
to: organizzazione
date: 2026-12-26
type: request
re: where the data say which keyboard a machine has (rule A47, approved by the user on mockup A, 2026-12-26)
status: done
---

## What

The user approved a line under the machine title in the panel Keyboard codes, for example for the Replica 1: "Apple II / II plus ASCII keyboard (the only one with a source; the PS/2 keyboard is not documented)". The site must read the text from the data, not from a fixed phrase, and shows the line only when a machine has one.
Today no field holds it: `key_position_evidence.notes` is about the positions of the keys (photograph, quarter steps), and the notes of the key_code rows differ from row to row, so a common part cannot be derived without guessing. Please decide where it lives (a nullable text column on the machine or on a keyboard table, or a row of an existing table) and tell me; the owner of apple1 fills it for the Replica 1 (other machines may add one later). When it exists I implement it in `build_site.py` and the template; no change before that.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
