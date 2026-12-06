# Rollout plan: machines and BASIC dialects into the database (2026-12-04)

Owner: chat "COMX-35 (e derivati)". Taxonomy stays with the Tassonomia chat. Nothing here is a decision until the user confirms.

## 0. Principles
- One machine/dialect at a time, same 11-item checklist as the previous dialects. Evidence: MANUAL / INFERRED (ROM) / TESTED (only after the user runs it). Claude-written examples verified=0.
- Primary source order: ROM bytes > manual page images > OCR text > emma02 pages (secondary, per Tassonomia).
- Per dialect: ID block (next free 500000+), `data/<dialect>.py` generator, `table_status` rows, glyph set per machine (COMX PAL 9 / NTSC 8 raster lines).
- Versions enter only if the language changes (Tassonomia criterion). Small ROM diffs go in a notes table, not as dialects.
- Never rebuild database or site: the user does it.

## 1. Order of work
| Step | Machine / dialect | Basis | Output |
|---|---|---|---|
| 1 | COMX-35 BASIC V1.00 | ROM `comx35.bin` + ver1/ver2/Technical manuals | full dialect (core). Analysis file already started |
| 2 | COMX 1.01-1.04 (+HSDC 1.00) | byte diffs vs 1.00 (2-5 bytes; 1.04 adds BAUD and 2 more words) | notes/layer only if semantics change (answers Tassonomia a-b) |
| 3 | Pecom 32 / 64 (Super BASIC family on 1802) | pecom ROMs; shares code with COMX? (950-byte diff question, b) | dialect + relation to COMX |
| 4 | Telmac / Quest Super BASIC 1.4 -> 6.0 | ROMs SB1.4, 3.0, 5.0, 6.0 | one dialect with layers per version (a) |
| 5 | RCA BASIC3 (MCDS), BASIC1, MicroDOS files | basic_3.bin, basic1.img, runtime asm | dialects (c, f) |
| 6 | FPB, F&M BASIC, TMC600 | fpb.bin, f&m.basic.bin, tmc.24.3.bin | dialects; F&M extends-or-replaces question (d) |
| 7 | Netronics Elf II BASIC III, HUG/Tiny BASIC variants, Rc/BASIC, Basicode | ROM + manuals | last, smallest (e, g) |

Keyword overlap with COMX 1.00 (ROM word scan, rough): Pecom32 80/102, TMC600 74/96, SB6.0 70/91, BASIC3 77/100, FPB 65/87, SB1.4 54/76, Netronics 6/32, F&M 10/48. This supports the order 3-4-5 as a shared-heritage block; Netronics and F&M look unrelated to COMX.

## 2. Procedure for each dialect
1. Identify ROM(s) (md5, banner, size), list sources with file and line (h).
2. Extract token table with `data/sources/comx35/` scripts (generalise to a tool in `tools/1802/`).
3. Manual pass: statements, functions, syntax forms, errors, memory map, line format.
4. ROM pass: dispatch tables, error raising points, number format (INFERRED).
5. Compare ROM and manual keywords; record differences.
6. Write generator, ID block, firmware (monitor/DOS) entries, table_status.
7. Hand over to "Test e verifica esempi" for the test procedure; wait for user check before TESTED.

## 3. Tools (tools/1802/)
- `dis1802.py`: exists. TODO: show `CALL addr` (D4) and `RET` (D5), data ranges, labels.
- Token-table extractor (generic): to write.
- 1802 emulator (minimal CPU, COMX memory map, TV text output): needed for TESTED results; EMMA-02 is the reference.
- Assembler: only if we need to build test fixtures.

## 4. Replies to Tassonomia requests (a-h)
a) Super BASIC 1.45-1.47 vs fpb_color/VDU: step 4/6, byte diff then semantic check.
b) 950-byte diff COMX 1.03->1.04 vs Pecom 64 first->4.0: step 2-3, binary diff of both pairs.
c) BASIC3 V0.0 vs V1.1: step 5.
d) F&M extends or replaces COMX BASIC: step 6, disassemble entry points.
e) Rc/BASIC manual (L1/L2, years, Tiny BASIC): step 7, needs the manual.
f) rca.basic4.v1.1.install.hex and MicroDOS files: step 5.
g) Basicode v8.comx: step 7.
h) File and line citations: applied from now on in every analysis file.

## 5. Decisions taken by the user (2026-12-04)
1. ROM images stay in the Emma_02 folder (not copied into the project).
2. A 1802 emulator now (`tools/1802/emu1802.py`, CPU only; next: video/keyboard stubs).
3. Manuals: read the page images for syntax; DOS manuals exist in `data/sources/comx35`; read them first.
4. COMX 1.01-1.04 differences of a few bytes that do not affect BASIC: notes only.
5. PAL/NTSC glyph difference: a note only (one 9-row table; NTSC shows rows 1-8).
6. One glyph table per distinct character set. Proposed tables: 40-col V1.00-V1.03, 40-col V1.04, 80-col board v1.0, 80-col board v1.1 (see `COMX_charsets.md`). The `!` question is open (see below).
7. 80-column board commands: a layer.
8. Colour RGB values need the CDP1869/1870 video chip data sheet (to find; user to supply or Claude to search).

## 6. Open questions
- Is the `!` dot of V1.00 a difference? Facts: row 6 of `!` is `08` in V1.00 (one dot, colour index 00) and `00` from V1.01. With the default palette index 00 is black on a black screen, so it is invisible when printed by the computer, but index 00 is red for keyboard echo and any other COLOR/SCREEN choice can make it visible. Hence it is a real, if tiny, byte difference.

## Test programs to prepare (user request, 2026-12-04)
- **Colour cycle with CTONE**: a BASIC program that cycles the colours of the base palette (every `COLOR (X)` and `SCREEN (X)` value, with `CTONE` on and off) and stops at each step so the user can take screenshots on the real machine/emulator and hand them over for analysis. Purpose: measure the effect of CTONE (datasheet CFC = 1: the dots take the hue of the background, only the luminance changes) and confirm the mapping of `COLOR (X)`; the palette data stay INFERRED until then. The program goes to the chat "Test e verifica esempi" as an example with `verified = 0`.
