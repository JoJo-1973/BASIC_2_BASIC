---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: actions and groups added to data/base.sql for Dartmouth BASIC; the dialect itself is in dartmouth.md
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Dartmouth BASIC: actions added to `data/base.sql`

- Groups added: MATRIX (14), FUNCTIONS (15), SESSION (16).
- Actions added: DATA_READ, DATA_DEFINE, DATA_RESTORE, FN_DEFINE, FN_CALL, FN_END, FLOW_ON_GOTO, MATH_COT, STR_TO_CODES, STR_FROM_CODES, PROG_BREAK, SESSION_START, SESSION_END, PROG_LENGTH, SYSTEM_SELECT, IO_NEW_PAGE (ids 160-177) and MAT_READ ... MAT_INPUT_COUNT (ids 180-194).
- Actions of the storage family used by the firmwares (defined in `data/base.sql`): `DISK_PROG_SAVE` (SAVE, REPLACE), `DISK_PROG_LOAD` (OLD), `DOS_DELETE` (UNSAVE), `DOS_DIRECTORY` (CATALOG), `DOS_RENAME` (RENAME), and `TAPE_PROG_LOAD` (TAPE of the GE-635: the paper tape of the Teletype, partial coverage).
- `action_table_kind`: DATA_READ links to variables in memory; FLOW_ON_GOTO links to program in memory.
- Id block of the dialect: `ID = 200000` (`data/dartmouth.py`); see `docs/rules/id-blocks.md`.
- The rest of the Dartmouth knowledge: `docs/systems/dartmouth.md`, `dartmouth-verification.md`, `dartmouth-punched-cards.md`.
