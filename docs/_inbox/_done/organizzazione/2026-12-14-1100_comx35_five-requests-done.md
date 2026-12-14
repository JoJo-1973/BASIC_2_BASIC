---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-0920_organizzazione_textual-references.md
status: done
---

## What

All five open requests are done for the COMX-35 block (test database: foreign_key_check empty, integrity ok, v_block_structure_problem empty; rebuild needed).

- Textual references (A8b): no text of the block names a manual, a page or the disassembly without `[n]` any more (entry notes and descriptions, example captions and expected results, feature notes). `[n]` is the source id minus 500000: `[2]` Introduction ver 2, `[4]` technical manual, `[30102]` Superboard, `[50004]` Dutch disk manual, `[90002]` F&M manual. STR$ now says "the manual [2] does not describe it". The caption "Written for this entry, not from the manual." is gone (the fallback caption is the title). The M48T58 data-sheet sentence is removed (the chip is not a registered source).
- Formulaic answer: F&M `PLIST`/`CLIST`/`DEL` use "First/Last line of the range."; the `x` flags of the USB words have descriptive names (`state`, `mode`, `color`, `color_pair`, `character_set`, `joystick`, `flag`). Specific descriptions: EDIT `line` "Line to edit.", TIMOUT `line` "Line of the subroutine called when the time has elapsed.", USB CPEEK/CPOKE/SHAPE `character` "Code of the character whose shape is read/changed/defined."
- FIXED: limit 0-6 added (core `PARAMETER_LIMITS`), range out of the description. New generator `data/comx35_zzzlimits.py` adds limit rows (MANUAL) for the other ranges stated in descriptions: drive, work, bank, id, port, color_pair, character_set, joystick, flag, the state/mode flags, USB DCHAR, CLOCK, GRAPH, PPOKE, CPOKE, CPEEK, LET subscript, F&M CHAR. 100 limit rows in the block; no description with a numeric range is left without one (the left ones are texts: file names, DEFINT letter, DOS LABEL length).
- Returns: every function and operator form has a type. Added USR (float, INFERRED), TAB (float, with a note: it gives no value, it is a PRINT item), SGN -1 to 1, PEEK 0 to 255, LEN 0 to 127 (manual). Relational operators keep 0 to 1; the features TRUE_VALUE and FALSE_VALUE are recorded (TRUE/FALSE, from the manual). Open for the tests: whether `PRINT 3>2` writes 1 (my examples expect 1).
- STRING_TERMINATOR: "Code 13" (carriage return), TESTED in Emma on 2026-12-04 (record layout of the string area).

## Files (md5)

data/comx35.py, comx35_dos.py, comx35_fm.py, comx35_expbox.py, comx35_zzusb_text.py (changed), data/comx35_zzzlimits.py (new); docs/systems/comx35.md.

## Decisions to log

None.

## Not verified

The ranges of the limit rows come from the descriptions written from the manuals; not run.

## Contradictions

TRUE_VALUE says TRUE (the manual's wording) while the relational operators return 0 to 1 and the examples expect 1: to settle on the Emma 02.
