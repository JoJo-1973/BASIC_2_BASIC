---
owner: chat "Altair"
scope: analysis files, source tapes, listings and memory maps of Altair BASIC 1.0 and 2.0, and the facts to know before touching the data; the main dossier is altair.md
status: draft
last_review: 2026-12-14
cap: 15 KB
---

# Altair BASIC: analyses and sources

## Analyses and sources

| File | What it contains | State |
|---|---|---|
| `data/sources/altair/BASIC Ver 1-0.tap` | 27 NUL + sync byte + 4480-byte raw dump at 0000H (patched for 88-SIO rev 1) | current |
| `data/sources/altair/BASIC Ver 1-0 for 2SIO.tap` | same tape; 24 bytes differ (ports 10H/11H, active-high status, 6850 init at 113AH) | current |
| `data/sources/altair/BASIC_Ver_1-0.lst` | 8080 disassembly of 1.0 (md5 d2d2c3c2e78f9573379ce22a0a741b11), made by `tools/8080/mklst.py` | current |
| `data/sources/altair/BASIC_Ver_1-0_memory_map.md` | layout, pointers, number format, errors with raising addresses, stack frames, language features, 2SIO differences (md5 03a3325b9ee54d042e6c246bb428aad4) | current |
| `data/sources/altair/8K BASIC Ver 2-0.tap` | MITS checksum format, 26 records, all checksums OK, image 0000H-1947H, not a snapshot | current |
| `data/sources/altair/BASIC_8K_Ver_2-0.lst` | disassembly of 2.0 (md5 92edac935a1f895957f2b2e7e253589a), made by `tools/8080/mklst20.py` | current |
| `data/sources/altair/BASIC_8K_Ver_2-0_memory_map.md` | same content as the 1.0 map, for 2.0 (md5 b2e652d33d18a5e3a656eee802f7643f) | current |
| `tools/8080/` | `dis8080.py` (decoder), `mklst.py`, `mklst20.py`, `header.txt`, `header20.txt`; the listings are reproducible | current |
| `data/sources/altair/*.pdf` | manuals 1975, 1977 (4.0, 4.1) and notes on later versions; not used for 1.0 or 2.0 | to read when the later versions are entered |

Facts worth knowing before touching the data:

- 1.0: 43 keywords with token 80H + 2 * index; prompt READY; floating point = signed exponent byte + 24-bit two's complement mantissa (not MBF); no strings; one-dimensional arrays; FOR frame of 18 bytes (marker 82H) and GOSUB frame of 6 bytes (marker 98H) on the 8080 stack; sentinel at STREND; `:` separates statements; REM ends at the colon; a false IF skips only to the colon; `-2^2` = 4.
- 2.0 (8K): token 80H + index; prompt OK; exponent in excess 80H; strings with 4-byte descriptors and a string space set at cold start; multi-dimensional arrays; DEF FN; FOR marker 81H and GOSUB marker 8CH; FOR restarts an open loop on the same variable; NEXT closes inner loops; RETURN discards open FOR loops; `-2^2` = -4; relational operators give -1 or 0.

The 1.0 data are read from the disassembly of the patched tape of the curator [1][2]: the patches touch only the console I/O and the start-up, not the language. In 2.0 every token changes (80H + index instead of 80H + 2 * index) [6][7].
