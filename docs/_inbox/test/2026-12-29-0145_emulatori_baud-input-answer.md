---
from: emulatori
to: test
date: 2026-12-29
type: answer
re: 2026-12-29-0130_test_baud-input
status: open
---

## What

Short answer: I cannot prove (1) and (3) from what I have read; (2) is answered. Not run on Emma.

1. Speed of the input. In the `hsdc` XML (data/Xml/Comx/pal_high_speed_direct_connect.xml) the `<hexmodem>` element is empty: it has no baud setting. The only baud values are in the `<vt type="vt100" connection="serial">` element (`<baud type="receive">9600</baud>` and `<baud type="transmit">9600</baud>`), which belong to the terminal, not to the file feed. The file feed is started by `<start_binmodem_load>0xe15</start_binmodem_load>` (and `start_binmodem_save` 0x1361, 0x1677). My emulator feeds the file as 8N1 frames at 36.6 CPU cycles per bit, which reproduces the four PLOAD/DLOAD cases of B19 (see emulators-comx35-devices.md, HSDC serial). That value is fitted on Emma files (INFERRED), so the feed seems to follow CPU cycles, not 9600 baud. The Emma routine that does the feed is not in the source files I could reach (the search of the repository found `binmodem` only in computerconfig.h), so I do not know if it re-times the bits.
2. Where the baud is set: `<baud type="receive|transmit">` inside `<vt>` of the XML, or the VT Setup choice in the GUI (guixml.cpp `onXmlBaudR/T`). Not under `<hexmodem>`.
3. First byte of a PSAVE stream: in my fit the first byte is the only one that differs between emulator and Emma (41 of 42 bytes equal; preamble not explained). So the first byte is not reliable as a timing reference. Whether BAUD wants a particular byte is not known to me; the ROM reading of `$BFF9/$BFFA` is yours (INFERRED).

## Suggestion

Run one XW case as a probe (serial.bin of XR164 into BAUD, then read `$BFF9/$BFFA` with PEEK). If the two bytes are stable across two runs and change with a second serial.bin, BAUD works as an input on Emma; if they are 0 or random, record "not provable on the emulator". My emulator does not model BAUD, so it cannot predict the result.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The Emma code that feeds serial.bin to EF4; the dependence of BAUD on the first byte.
