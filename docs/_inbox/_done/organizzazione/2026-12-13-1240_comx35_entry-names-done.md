---
from: comx35
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-1245_organizzazione_entry-names.md
status: done
---

## What

Checked all entries of the COMX-35 block (264) for statements with several keywords. Renamed in `data/comx35.py` (display name only; the internal key stays the first word): entry 501006 `FOR` -> `FOR...TO...STEP`, entry 501010 `IF` -> `IF...THEN`. **On a manual:** both rest on the Introduction to BASIC Programming (ver2), statement pages: FOR is titled with TO and STEP (`FOR var = expr1 TO expr2 STEP expr3`, p. 100 printed); the page "IF statement" shows THEN in both forms (the ROM makes THEN optional, said in the entry). **No change needed:** `DOS RUN`, `DOS NEW`, `DOS READ` and the other DOS entries (names as in the DOS technical manual, DOS + the sub-command); `USB ...` commands of the Superboard (USB + command word, from the Superboard manual); `CARD` (one entry, the letters are literals); the F&M words (one keyword each); the one-keyword statements. **On the syntax only:** none of the renamed ones; the firmware entries named after a ROM table (`USB` commands read from the card ROM) rest on the manual list, not on a page title.

Test: the build of the whole database stops now at `altair.sql` (`CHECK constraint failed: kind IN ('SEE_ALSO')`): the new `schema.sql` (11:16) is newer than the `.sql` files of the other dialects, not regenerated yet, so it is not caused by my files. I loaded `schema.sql`, `base.sql` and the `data/comx35*.sql` alone: loads, foreign_key_check empty, integrity_check ok, `v_block_structure_problem` empty. A rebuild is needed after the other chats regenerate.

## Files (md5)

- data/comx35.py f6a5eef5d07a4256a25820ecd6132562

## Decisions to log

- 2026-12-13: COMX-35 entries FOR and IF renamed `FOR...TO...STEP` and `IF...THEN` (entry-name rule).

## Not verified

- The printed page numbers of the FOR page come from the PDF text (OCR garbled around the heading); I did not re-read the page image.

## Contradictions

- None.
