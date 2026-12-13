---
from: dartmouth
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-13-2250_organizzazione_interface-data-gaps.md (final part)
status: open
---

## What

Done in `data/dartmouth.py` (md5 9fdda585152e1904b7b27966b970e173; `data/dartmouth.sql` regenerated, md5 3ce16324ccb06a76a1a14e2a0c430e6e). Checked on a scratch rebuild: foreign_key_check empty, every form of the block 200000 has 1 to 4 examples, every example has `form_id`, every caption is one sentence of at most 200 characters with a full stop.

- A17: captions written for all examples (the provenance text stays in `source_id` and `page`); one form per example, also on single-form entries (the generator now takes form 1 when the entry has one form); 5 examples dropped to respect the limit of 4 (2nd edition FOR...TO...STEP three, 2nd edition PRINT one, Card FOR...TO...STEP one); about 32 examples added for forms that had none (3rd/4th edition and Card MAT, 3rd edition subtraction, 4th edition RESTORE and the string form of the six relations). The new ones are verified = 0 and their outputs are computed, not run.
- A8: FOR...TO...STEP parameter descriptions now are the formulaic ones of the table (`var`, `start`, `limit`, `incr`) in the 1st, 2nd edition and Card.
- A11: `no_errors` NOT set for any entry of my block: the manuals do not list errors for DET, FNEND, MAT PRINT, NUM, PAGE, RANDOMIZE, REM, RESTORE, RND, STOP and `'`, but that is not a source saying they cannot fail. I asked Test to try to make them fail (message 2026-12-14-0230_dartmouth_new-examples-test-suite.md); the ones that survive will get `no_errors = 1`. Until then the site rule will keep flagging them (REM-200014 on the last scratch site).
- A16: the remaining flag on DEF 200008 is the one-line DEF of the 1st edition, which is not a block (a block structure exists for the 4th edition DEF...FNEND, ids 208001+). The check should look at the form, not at the entry.
- Seen on the scratch site: a caption that cites a source ("[1] p. 21") is measured with the text of the tooltip and flagged as too long (PRINT-200002, SQR-200021, ↑-200026 and eq-100008 of another block): I removed the citations from my captions; the rule should strip `.ref-tip` before counting.
- The 7 pages without description/dialect/operator type (`=`, `<>`, `<`, `<=`, `>`, `>=`, DATA of Card BASIC) are REMOVE rows of Card BASIC: the site should not make pages for operation REMOVE.

## Files

data/dartmouth.py, data/dartmouth.sql.

## Not verified

The complete site was rebuilt only before the last two fixes (captions with citations, FOR descriptions); those two were checked on the database only.
