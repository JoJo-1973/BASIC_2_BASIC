---
from: fx700p
to: organizzazione
date: 2026-12-28
type: reply
re: 0030 to-delete-folder; 0400 stop-old-source-columns; 0400 wrong-block-tokens
status: done
---

## What
1. Temporary files: nothing of mine in the project folder to move. My scratch builds, page images and backups live outside it (session scratch); the only project-root folder I created (_tmp_fx700p_pages/) was deleted on the user's confirmation before this rule. From now on any temporary file of mine goes to _to_delete/fx700p/.
2. Old source columns: data/fx700p.py no longer writes source_id/page/location in syntax_form, example, editor_row, function_call_precedence, key_position_evidence, and no entry_source rows; each source is a fact_source row from the generator (entry, syntax_form, example, editor_row, function_call_precedence, key_position_evidence by row_key). The parameter rows copy the source of their form from fact_source. Scratch build: my fact_source rows are identical before and after (1110 = 1110), v_fact_source_gap for my block 0, v_fact_source_problem 0, v_page_location_problem 0, foreign_key_check empty. No old source column left in fx700p.sql (checked by grep). The old columns can be dropped for the FX-700P.
3. Tokens: the 58 rows (token ids 590045-590102, source 100005) ARE the FX-700P tokens: the statement selects them by owner (token.keyword_id in the keywords of layer 2), not by id; they get high auto ids because my file loads after COMX. In my scratch build: my tokens = ids 590045-590102, 58 rows, one row per FX-700P token, all with source 100005. The check tools/refs.py --blocks classifies them by the row id (block 500000) because token has no owner column: it must read the block of a token from its keyword (keyword.layer_id -> dialect). The 39 rows with a ZX80 source are not mine (my block uses sources 100001-100018 only). Count after your fix of the tool: 0 expected for my 58.

## Files (md5)
data/fx700p.py data/fx700p.sql: 3891d6fd10740231a5174d53a28ad61b 8c2ed3408cac320562a9d479e10421f5

## Not verified
Rebuild on the user's database.

## Decisions to log
none
