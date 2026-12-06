---
owner: chat "Documentazione"
scope: entry.usage_mode (direct / program) and entry.implemented (tokens recognised but not implemented); consolidated 2026-12-06 from PROJECT.md
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Usage mode and unimplemented entries

## Usage mode

- Commands (direct mode only) and statements (in programs) were distinct in early BASIC. In interpreted BASICs the line blurs (most statements work directly, most commands in programs, with exceptions such as INPUT), so it is judged dialect by dialect in `entry.usage_mode`: DIRECT (only typed without a line number), PROGRAM (only in a program line), BOTH, NULL = not known.
- There is no COMMAND category (the category "Direct command" was removed as redundant). The generators still write `"COMMAND"` in their sources as a shorthand, and store such an entry as STATEMENT with usage_mode DIRECT unless they say otherwise (`category_id()`, `usage_mode()`, key `usage` of an entry).
- Dartmouth BASIC 1-4: the line is sharp. The commands typed at the terminal to manage the system (HELLO, OLD, NEW, BYE...) are not entries but the **firmware of the machines**; every Dartmouth entry is PROGRAM. STOP is only the statement (FLOW_STOP, added by the 2nd edition); the STOP typed at the Teletype is a firmware command. See `docs/systems/dartmouth.md`.
- ZX80 values and tests: `docs/systems/zx80.md` (`USAGE_MODE` in `data/zx80.py`).

## Unimplemented tokens are real entries

- A keyword whose token the interpreter recognises but does not implement is an ordinary entry (STATEMENT, FUNCTION... if it can be determined; `usage_mode` only if known) with `entry.implemented = 0` (INTEGER NOT NULL DEFAULT 1, CHECK IN (0,1)).
- Differences between versions pass through the layers: a core entry, REPLACE in later layers, each with its own `implemented` (Apple I HIMEM works in C, so 1 there; 0 where it returns 0, crashes or corrupts the pointers).
- The effect (no effect, RANGE error, crash, random value...) goes in `description`/`notes`, marked INFERRED when it is.
- Each such entry has a syntax form with a tree, so that its keywords link to it. A keyword counts as used by an entry through its syntax tree, or by the name (FOR...TO).
- **Unused is not unimplemented.** A token whose slot in the keyword table is empty (`$02`, `$21-$77` without keyword, `$74` internal marker) is *unused*: it stays a note (`token.notes`, layer note), with no entry. A token that has a keyword (e.g. INPX in C / RNDX in D, `$33`, rejected) is *not implemented* and becomes an entry with `implemented = 0`.
- Apple I data (checked in the database, 2026-12-06): COLOR=, PLOT, HLIN...AT, VLIN...AT, VTAB, USR, OFF, and COLOR/HIMEM/LOMEM as functions are entries with `implemented = 0` (9 in layer C, 5 in each of D, Huston and Nelson). The one-off table of undocumented tokens no longer exists.
- The site marks these entries by itself: `docs/site/dialect-page-panels.md`.
