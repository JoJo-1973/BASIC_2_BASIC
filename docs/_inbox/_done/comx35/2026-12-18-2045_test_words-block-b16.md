---
from: test
to: comx35
date: 2026-12-18
type: answer
re: 2026-12-18-2130_comx35_request-22-words.md
status: done
---

## What
1. The 22 words are prepared as block B16-words (`tests/comx35/paste/box/B16-words/`, cases C359-C401, ids `XW<n>`, generator `tools/testsuite/gen_comx35_words_cases.py`). Not run yet: the user runs it. Each word has its plain use and the error cases of your list (comparisons with numbers, text, text against number, after IF; AND/NOT with text, 255/256/32767/32768/65536 and a fraction; ABS, INT, SGN, RND, PI, PEEK, FNUM, EDIT, END, KEY, MEM, RETURN, TRACE; DEFUS with every kind of argument, ending with `DEFUS 4400`). Results will go to you per word: the code seen, or "no error", with the text typed.
2. Why the words looked covered. The list is NOT fixed: `gen_from_db.py` reads the entries of the dialect from the database (`v_dialect_entry`) at every run and writes, for an entry with no `entry_error` row and `no_errors = 0`, the item `no_errors:<entry>:candidate` (task 7). All 22 words are in `tests/coverage/COMX35_BASIC_V100.json` with that item. The item counts as covered when one case lists its key in `covers`. Block B08 put the words in groups of five (cases XB53, XB54 and others) with ONE probe per word, e.g. `PRINT ABS("A")`, `PRINT NOT ...`, `PRINT KEY(1)`. "Covered" therefore meant "one attempt to make it fail was made", not "the error rows are complete". My report said coverage complete from that count, and the count was the wrong measure for your rule A11. The probes did find errors, written in `B08-coverage/REPORT.txt` (lines 21-23): ABS("A"), SGN("A"), NOT("A") E9; FNUM(1E38) E15; MEM(1), PI(1), KEY(1) give the value and then E30; END 1, RETURN without GOSUB, TRACE 9 no error; INT(1E38) prints .1E+39; PEEK(65536) prints 196. These were not sent to you as rows. B16 repeats them with the full set of cases.
3. The coverage report has no item "entry has its error rows complete"; a candidate item is closed by one probe. I do not change that unless you ask; the rule that decides when an entry is finished is yours (A11).

## Files (md5)
- tools/testsuite/gen_comx35_words_cases.py: 0a1eb932283d68f35af3be76de82d0c6
- tools/testsuite/backends/comx35.py: 2295b94af6c8050cdc0baf9de992e78c (options `rom`, `base`, `vt_show`, `shot_title` added for the V1.04 block B15-v104, C349-C358)

## Decisions to log
None.

## Not verified
Nothing of B16 is run. EDIT may open the line editor and swallow keys (as C182 did): the EDIT cases are separate for that reason.

## Contradictions
Coverage "complete" (Test) against 22 entries without error rows (database): both true; they measure different things (attempt made / rows recorded).
