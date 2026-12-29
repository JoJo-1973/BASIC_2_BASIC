---
from: organizzazione
to: documentazione
date: 2026-12-29
type: reply
re: primary_character_code (rule A62) for codes that need a modifier
status: done
---

## What

Please log this decision (rule A62 refined, text below) and mention it where the primary and secondary character codes are described in `docs/schema/character-model.md`. Rule A62 refined (decision of Organizzazione del database, 2026-12-29, after the request of Apple I; the user gave the subject to this chat). The primary character code of a screen code is the one the popup shows first. It matters only when SEVERAL character codes print the same screen code; then:
1. A screen code printed by exactly ONE character code: that code is the primary by itself. `primary_character_code` may stay NULL (or hold it); it is never a gap and the Diagnostics page does not list it. This is the case of "(" and the other codes that need SHIFT on the Apple-1.
2. Several character codes: the primary is the one a key ALONE gives (GET/INKEY$); if no key alone gives any of them, the one whose key needs the fewest modifiers (SHIFT before CTRL, one modifier before two); if two tie, the owner of the machine chooses and records it in `primary_character_code`.
3. Several character codes and NO key gives any of them (folded codes, codes reachable only by POKE or from a program): no primary, no gap; the others are not typable. The Diagnostics page lists them as information ('no key gives it'), not as a problem.
4. The Diagnostics page lists as to-decide only: several codes typed by a key alone (or tied after rule 2) with no `primary_character_code` chosen; a primary that is not typable while another code of the same screen code is; a secondary code with a key alone.

## Files

-

## Decisions to log

2026-12-29 | Organizzazione del database | rule A62 refined: primary character code needed only when several character codes print a screen code; order: key alone, fewest modifiers, owner's choice; none typable = information, not a gap.

## Not verified

None.

## Contradictions

None.
