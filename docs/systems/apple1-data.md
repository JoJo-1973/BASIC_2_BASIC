---
owner: chat "Apple I"
scope: Apple I BASIC: data and generators (files, line numbers, line length, editing, layer details). Part of apple1.md.
status: draft
last_review: 2026-12-20
cap: 15 KB
---

# Apple I BASIC: data and generators

Entry file: `apple1.md`.

## Data and generators

- `data/apple1.py` writes `data/apple1.sql` (loaded by `build_database.py` with the other `data/*.sql`). Id block 300001-399999 (`docs/rules/id-blocks.md`). Layers C (core), D, Huston, Nelson; an entry of a layer replaces the inherited one of the same name and category; examples and per-entry errors of a layer replace the inherited ones of the entry; an entry removed by a layer loses the inherited examples. Test copy: copy `data/`, `schema.sql` and `build_database.py` to a temporary folder, run `python3 data/apple1.py`, `python3 build_database.py --file <db>`, then `pragma foreign_key_check`.
- Actions added for Apple I in `data/base.sql`: PROG_DELETE 199, PROG_AUTO 200, MEM_SET_HIMEM 201, MEM_SET_LOMEM 202, OP_MOD 203, OP_POS 204 (others: SYS_NO_EFFECT 210, MEM_GET_HIMEM 211, MEM_GET_LOMEM 212 by the database chat).
- Taxonomy: the nodes are in `taxonomy/` and `data/sources/lineage/` (chat "Tassonomia"); this chat sends change requests.
- Tests that cover the system: `tests/apple1/tests.json` through `tools/testsuite/suite.py apple1` (`--tests`, `--examples`, `--export`, `--compare`).
- **Line numbers.** Parameter kind `LINE_NUMBER` (literal, `is_line_number` 1, limits 0-32767: the largest number the tests accepted, `>32767 ERR` above it) for LIST, DEL, RUN, IF...THEN and the first AUTO value; stored in two bytes, little endian (INFERRED [8]). Not tested: the reading of a line number as an integer literal, larger numbers; no Long type.
- **Line length.** `LINE_MAX_CHARS` = 127 characters (layer C, inherited by D, Huston, Nelson): the input routine at $E280-$E2AF stores into $0200,Y and cancels the line when the index reaches $80 (INFERRED [3], same routine in the six listings, not tested; line number counted). `LINE_MAX_TOKENS` is left without a value: no source gives it.
- **Editing.** One configuration LINE_ENTRY, class NONE (the line is retyped whole): rows backspace `$DF`, ESC, RETURN (INFERRED [3]), AUTO (p. 9), DEL (p. 10), and the unverified "line number alone + RETURN". WozMon and ACI keys stay in `firmware_input_key`.
- **Layer details (moved from the layer notes).** C: unused syntax-table slots $02, $21, $2B, $2C, $41, $4A-$4C, $73, $75-$77; $74 is an internal marker of INPUT; keywords that do nothing useful have implemented = 0 [8]; VLIN and VTAB are accepted without effect; message >256 [3]. Huston: new code at $EEA6 (token $20) over dead handlers ($EE3F-$EE5D, $EEA7-$EECA), author not stated; a checksum program at $0300-$035F is not in the image [3][4][6]. Nelson: patch in $EE53-$EE62, $EEA6-$EEC7, $EF86-$EFB2 (C. Howell [5], letters of 1980-1981); the tape of Nelson and Breidenbach, decoded by M. Steil [13]: it is NOT a version C.
- **Sources of rows.** A reference in a free text is `[N] locator` (N = source number in the block 300000; grammar in `docs/schema/source-references.md`). `data/apple1.py` also writes the `fact_source` row of every such reference (`FS_PENDING`, `FS_LATE`) and the rows of the facts with no text: screen codes ([11]), keys of the Apple-1 keyboard ([9], [10], [23]), keys of the Apple II keyboard on the Replica 1 ([24], [25], [26] p. 7, Tab. 2), parameters and their limits (page of their syntax form). `v_fact_source_gap` is empty for this block. References to sources with no pages or divisions (the emulator analysis [8], images, web pages) carry no locator.
