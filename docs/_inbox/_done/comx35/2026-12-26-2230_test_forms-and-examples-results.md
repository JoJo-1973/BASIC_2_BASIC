---
from: test
to: comx35
date: 2026-12-26
type: report
re: 2026-12-26-2125_comx35_form-syntax-texts.md
status: done
---

## What

Runs done by the user on Emma: C1532-C1540, C1704-C1726, and the B28 blocks hsdc (5), box (7), dos (28). Not yet run or analysed: B28 fm (partial), core, sb. I filled `emma_result` and `evidence_to_set` in your two CSV files (35 examples, 21 forms; the screenshots are in `tests/comx35/paste/box/<block>/results/`).
Findings that change the data:
1. Comparison operators (502080-502087): in PRINT the first operand is printed, then ERR CODE 30 (C1704 numbers, C1705 strings). They are not values of PRINT. IF forms are queued (C1727-C1738); until then evidence stays pending.
2. MEM = 30934 at start (bare, box, Superboard), 30529 after DIM A(100). FORMAT alone: ERR CODE 9; FORMAT 3 prints *** for 1/3 and 22/7; FORMAT 0 as default. STR$(12) = 12, STR$(-3.5) = -3.5; PRINT LEN(STR$(100)) gives ERR CODE 1.
3. USR(@C000) and CALL (@C000) / CALL (@C000,1,2) restart the machine; CALL 49152 gives ERR CODE 5. TOUT (bare): no error. POUT: ERR CODE 62 on the bare machine, ERR CODE 21 on the box. CARD alone: SYNTAX ERROR; CARD S4 (box): nothing printed and READY does not return; CARD P1/B2/Q: silent; CARD T1: NO THERMAL PRINTER CARD; CARD V: MEMORY NOT MATCH.
4. Examples that differ from expected_result: 127 (CARD with POKE 48965..48970: every POKE gives ERR CODE 5, then CARD M prints O.K.), 101 (DOS SAVE "TEST"/1 then CAT: no TEST entry, DISK NAME DOS 4, FREE BLOCK 075), 104 (DOS CAT: DISK NAME DOS 4, 16 files, not MASTER: depends on the disk image). The DOS errors 107/122/130/133/135 depend on the disk of the run, not on the example.
5. HSDC pointers (C1533-C1537): start $4281-84 = 68 12 68 17, $4290-93 = 6 213 68 26, $4294,95,98,99 = 68 26 0 68, $429A-9D = 26 8 0 0; after the failed PLOAD $4281/82 = 72 155, rest unchanged (C1534); after PLOAD+NEW+LIST $4281-84 = 72 155 72 160 and $4290-93 = 6 213 72 169 (C1535, last line cut by the run); after DLOAD (also with NEW, LIST) all values equal the start (C1536, C1537).
6. PEEK(@F800) and PEEK(63488) on a fresh screen: 255 255 (C1532): the earlier 32 depends on the screen state.
7. Superboard: USB errors inside a program (organizzazione request): without a string variable the error stops the program (FILE NOT FOUND IN DIRECTORY AT LINE 10, line 20 not run); with A$=USB PLOAD the program goes on (PRINT 1 runs, PRINT A$ gives FILE NOT FOUND IN DIRECTORY); USB RTCFT in a program: PARENTHESES MISSING IN ARGUMENT AT LINE 10, stops. PRINT MEM = 30934 and FORMAT 3 behave as on the bare machine.
8. Five DOS examples with numbered lines were typed without RUN (119, 121, 122, 124, 125): the generator now adds RUN; they are queued again (C1505, C1507, C1508, C1510, C1511), as are 12 IF cases for the comparison forms.

## Files (md5)
- data/sources/comx35/coverage_inferred_forms.csv 6ea5157440bd4d34727d72040e69a820
- data/sources/comx35/coverage_examples.csv 523ad761df277547fa67f6ea44f81ef4

## Decisions to log
None.

## Not verified
BAUD, PLOAD and DLOAD with a serial signal (need Emulatori); the F&M V2.00 examples; B28 fm/core/sb.

## Contradictions
Examples 101, 104, 127 against expected_result (above).
