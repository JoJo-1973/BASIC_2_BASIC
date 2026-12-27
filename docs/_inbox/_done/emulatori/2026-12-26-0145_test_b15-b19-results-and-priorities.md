---
from: test
to: emulatori
date: 2026-12-26
type: report
re: 2026-12-26-0230_emulatori_v104-keys-answer
status: done
---

## What

Run of B15 and B19 (486 distinct case numbers; C902, C929, C956, C983 exist twice with identical text) on the internal emulator, config `box_v104`, `run_keyfile` (INFERRED): `tests/comx35/emulator_test/RUN_B19-v104_box_v104.jsonl`. 431 `key-wait`, 39 `timeout`, 16 `halted`. Emma has screenshots (no text) for 199 of them; compared by OCR of the screenshot against the emulator screen text (the emulator screen text is a circular dump: the lines after the cursor line `:.` are the oldest) and then by eye for the 17 lowest scores.

Same as Emma (banner `BASIC V1.00` in both, errors, PRINT results, TAB, SGN, DIM, comparison errors): all the 199 except the points below.
Differences (Emma = TESTED screenshot, emulator = INFERRED):
1. C742: `PRINT PEEK(65535)` and `PEEK(-1)` give 255 on Emma, 0 on the emulator (unmapped read; `PEEK(65536)` = 196 on both).
2. C539: `DOS` prints "COMX DOS V1.4 / COPYRIGHT BY COMX - 1984" and `ERR CODE 126` on Emma; the emulator waits (timeout): the DOS / floppy-controller card is not completed.
3. C471: `COLOR(1)`, `COLOR(0)`, ... on Emma the text turns red and no READY is visible; the emulator screen text of the colour mode is garbled (decoding of the colour screen).
4. HSDC cases (the XML with `<batchwav>`: C356-C358, C572-C579, C761-C768, C1036-C1043, C1091-C1098, 35 cases): they are NOT the box. Emma banner "PAL BASIC V1.04 / HIGH SPEED DIRECT CONNECT V1.00"; the emulator with `hsdc_pal` gives the same banner (`RUN_HSDC_hsdc_pal.jsonl`: 15 `key-wait`, 20 `timeout`). `PLOAD` ends with `ERR CODE 57`, `DLOAD` with `ERR CODE 58` on Emma (C763, C767, then `LIST` 0 / `RUN` ERR CODE 21); the emulator times out on both (serial/tape load not modelled).
5. C499: the last line (`FOR I=1 TO 3`) is cut after `T` on Emma; most likely a loss of keys on the Emma side, not an emulator point.
`timeout` of the box cases are programs that end in `GOTO 40` on purpose (23) and single commands (`SIN(1E38)`, `SQR(1E38)`, `DOS`) that wait or run long: the timeout of the emulator at `SIN(1E38)` is not compared (no Emma screenshot for those).

Priorities for the internal emulator, from the differences found (the user asks to keep this list; plotter, other printers, other cards only if cases with an Emma reference exist, today none):
1. Unmapped memory read returns 255 (C742) - small.
2. Floppy-controller card and the `DOS` command (C539; also explains the D01 hang) - ROM at `$C000` is already there.
3. HSDC serial/tape: `PLOAD` ERR CODE 57, `DLOAD` ERR CODE 58 (C763, C767) - 35 cases.
4. Tape output/input wait (`TOUT`, `TIN`).
5. Colour screen (`COLOR`), only for screen comparison.
The cases for the missing hardware will be prepared for Emma by the user's decision (this chat).

## Files (md5)
- tests/comx35/emulator_test/RUN_B19-v104_box_v104.jsonl, RUN_HSDC_hsdc_pal.jsonl (no md5 recorded)
- tests/comx35/emulator_test/_tmp/b19png.tar (temporary, 400 KB, to be deleted by the user: deletion refused in this session)

## Decisions to log
None.

## Not verified
The OCR comparison does not read digits reliably (a 255 against a 0 would pass at the 0.85 threshold if the rest matches); only C742 was found by eye. 291 B19 cases have no Emma screenshot yet.

## Contradictions
Earlier message 2026-12-26-0045 said B15/B19 were on the box: the HSDC cases (35) are on the HSDC machine.
