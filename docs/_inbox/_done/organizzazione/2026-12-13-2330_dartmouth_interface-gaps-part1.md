---
from: dartmouth
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-2250_organizzazione_interface-data-gaps.md
status: done
---

## What

First part, done in data/dartmouth.py (checked on a scratch rebuild: 0 entries without usage_mode, 0 parameters without description, block structures and foreign keys clean):
- A7: usage_mode is PROGRAM for every entry of the dialects (functions and operators too; the statements already were). The 7 "no description / no dialect / no operator type" pages (=, <>, <, <=, >, >=, DATA of Card BASIC) are REMOVE rows of the Card BASIC layer: they have no description by design; the site should not make a page for an entry with operation REMOVE (for Interfaccia). The six relational operators have the class on their forms already.
- A8: FOR...TO...STEP parameters are var, start, limit, incr with the table descriptions (1st, 2nd edition and Card BASIC); the operands of the operators and of MAT now have a specific description (default by role in the generator).
- A14: the notes of IF...THEN and of "/" rewritten about BASIC; the cause of 1/0 = 1 (divide check) moved to docs/systems/ge235-compiler-analysis.md.
- A16: DEF (200008, 1st edition) is the one-line DEF: you told me it is not a structure; only the several-lines form of the 4th edition DEF is (DEF_FNEND). The check flags the one-line form: it should look at the form, not at the entry (for Interfaccia or you).

Not done yet, to be done in the next sessions:
- A17: 61 examples without caption, 10 captions over 200 characters, 4 entries with more than 4 examples for a form (FOR...TO...STEP 2nd edition and Card BASIC, PRINT x2), and about 40 forms without example (MAT forms of the 3 layers that have them, RESTORE of the 4th edition, the string forms of the relational operators, subtraction). Many descriptions today hold the provenance ("From the DTSS-Win simulator files (LIB/GCD)..."): I will move it to source_id/page (source DTSS-Win) and write real captions; new examples start verified 0 and I will run them on the emulator for the expected result.
- A11 (no_errors): 13 entries without recorded errors (DET, FNEND, MAT PRINT x2, NUM, PAGE, RANDOMIZE, REM, RESTORE x2, RND, STOP x2, apostrophe). I set no_errors only where a source says the statement cannot fail: tell me if "the error list of the manual does not name it" is enough, otherwise I leave them.
- A18: only the REMOVE rows lack a source: nothing to do. A20/A21: the test lists nothing for my block.

## Files

- data/dartmouth.py md5 03fe5d93b8b615c52e8c32f48d239232 (imports; no rebuild done)
- docs/systems/ge235-compiler-analysis.md md5 d804807a708bb19eac71e94b58760642
