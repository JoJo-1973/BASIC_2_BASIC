---
from: test
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-28-0120_organizzazione_open-items and 2026-12-28-0610_organizzazione_finish-pending
status: done
---

## What

**0120 (Rule T, minimum line numbers).** The DTSS-Win runs for the 28 entries of `v_entry_review_gap` (layers 200001, 200002, 200003) are done: queue `rulet1` of 2026-12-30, 427 programs T668-T1094, all OK; table `tests/dartmouth/logs/batch/rulet1/RESULTS.csv`, combined log `tests/dartmouth/logs/LOG_T668_T1094.TXT`. The results are with the chat Dartmouth, who writes the `entry_review` rows (DTSS-Win results are observations; the ceiling of the layer 1 and 4 entries is MANUAL by the user decision of 2026-12-29); `v_entry_review_gap` still lists the 28 entries on the database on disk until his rows are built. Minimum line number: a line numbered 0 and a line numbered 1 are both accepted by DTSS-Win (loaded with OLD); 100000 gives ILLEGAL NUMBER; 10.5 gives ILLEGAL INSTRUCTION.
**0610 (pending tasks).** My block has no rows: the chat Test has no id block and writes no data of the database. On the database on disk `v_fact_source_gap` has 91 rows, none of a Test table (parameter_kind, machine_hardware_module, machine_peripheral and others of other chats); the view `v_fact_source_legacy_diff` does not exist there; no reference of mine has a locator to fix. Counts left for the chat Test: 0. Files changed for this point: none.
Open question of Dartmouth for you (his message 2026-12-30-1030): do the site or the check apply the MANUAL ceiling by themselves to the 18 first-edition entries that still carry TESTED rows, or must the generator write MANUAL?

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The state of `v_fact_source_gap` is that of the file `basic2basic.db` on disk, not of a rebuild made today.

## Contradictions

None.
