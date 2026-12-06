# COMX-35 BASIC V1.00: plan for the first database insertion (2026-12-04)

Target: `data/comx35.py` (generator, writes `data/comx35.sql`; run by `rebuild_all.py` only when the user asks). Model: `data/apple1.py` (ROM + disassembly) and `data/zx80.py`. Next free id block: **ID = 500000** (100000 fx700p, 200000 dartmouth, 300000 apple1, 400000 altair). Texts in English; entity names as in the other generators.

## 1. Structure
| Item | Proposal |
|---|---|
| Machine | `COMX35` "COMX-35", COMX World Operations Ltd (Hong Kong), 1983, CPU RCA CDP1802, video CDP1869/CDP1870 (PAL and NTSC versions are a note, decision 5) |
| Layer / dialect | `COMX35_V100_core` = dialect "COMX BASIC V1.00" (core). V1.01-V1.04: notes only (decision 4) |
| Later layers | `COMX35_DOS_layer` (DOS statement sub-commands, from the DOS manual), `COMX35_80COL_V10`, `COMX35_80COL_V11` (decision 7: layer with the board's own words), expansion layers (printer, F&M) on request |
| Sources | ROM `comx35.bin` (md5 `2abe3e8e...`), Introduction ver1 and ver2, Technical Manual, DOS Manual 1.3, CDP1869 data sheet, Superboard manual (secondary), comx35.com pages (secondary), our analysis files, tools/1802 |

## 2. Tables and where the data comes from
| Table | Content | Source / state |
|---|---|---|
| token, keyword | 102 tokens, 103 words (`PR` = `PRINT`), unused values listed in notes | ROM table `$1100`: **done** (analysis file) |
| entry, syntax_form, syntax_node, parameter | one entry per statement and function (about 60), forms and tree | manual chapter 5 **from page images**; handlers (`handlers.csv`) for argument counts: **to do** |
| entry_error, error_rule | errors per entry (checklist 10) | handler scan done for all handlers (first pass); to complete by hand |
| error | codes 0-72 with the manual wording; 100-1xx in the DOS layer | manual A.1 **done**; DOS numbers need page images |
| memory_area, memory_pointer | map `$0000-$FFFF`, pointers `$4281-$429A` and the system parameters `$41C0-$41E0` | Technical Manual + ROM: to check pointer by pointer |
| program_layout_field | line number (2 bytes), length, tokens, `$0D` | Technical Manual; to verify in ROM |
| variable_kind, variable_layout_field | integer 32 bit, floating point 32 bit (6 digits), strings (max 127), arrays, name encoding | manual + ROM routines: to analyse |
| control_structure | FOR/NEXT, GOSUB/RETURN stacks (errors 11, 13, 43) | ROM: to analyse |
| color | 8 colours, RGB code 3 bit + luminance %; `rgb` computed 0/255 (a rule, not a measurement) | data sheet page 11 (re-read on image) |
| attribute | row colour: bits 7-6 of each glyph row; CFC (CTONE) | ROM + data sheet |
| charset, glyph | **five** tables (decision of the user, 2026-12-04, the `!` dot counts as a difference): 40-col V1.00, 40-col V1.01-1.03, 40-col V1.04, 80-col v1.0, 80-col v1.1. Glyphs shown in colour (the colour is part of the glyph, as in the semigraphic characters of the CoCo/Dragon 32): raw byte stored, bits 7-6 = colour index, rendered with the machine palette | CSV for V1.00 and the 80-col sets **done**; V1.01-1.03 and V1.04 tables to generate from the ROMs |
| screen_code, character_code, key_code | keyboard and codes 0-127 | manual A.2 + ROM keyboard routine: to do |
| firmware | no monitor in the COMX base ROM; self-test at reset; DOS utilities in the DOS layer | later |
| example | at least one per entry, `verified` = 0, with the manual page when copied | after the syntax |
| open_question | the open points of the analysis files | as we go |
| lineage | owned by Tassonomia: only requests (dialect_name links) | requests a-h answered in the roll-out plan |

## 3. Work packages (order)
1. **Syntax from page images** (ver2 chapter 5 and A.4, checked against ver1): one page at a time; fix OCR slips; list of forms per entry.
2. **ROM checks per statement**: forms and errors against the handler; expression evaluator, number input and output, line editor, memory management.
3. **Emulator** to run the ROM (keyboard, text screen): checks of the forms and of the examples, result marked INFERRED until the user verifies.
4. **Generator `data/comx35.py`**: sources, machine, layer, tokens, errors, charsets and glyphs first (all data available), then entries.
5. **Hand-over** to the chat "Test e verifica esempi" and to Tassonomia (dialect_name for the nodes COMX BASIC V1.00 and the machine); the user rebuilds database and site.

## 4. Decisions needed from the user
1. **Colour bits of glyph rows**: the table `glyph` stores one pixel bitmap; the COMX rows carry 2 colour bits each. Proposal: charset width 8 with the raw byte (bits 7-6 colour index, bits 5-0 dots; bit 0 is the right-hand dot) and an attribute row in `attribute`; the alternative is a 6 pixel bitmap and the colours in `glyph.notes`. The first is lossless.
2. **One machine or two** (COMX-35 PAL / NTSC)? Proposal: one machine, PAL/NTSC in its notes (decision 5).
3. **DOS and 80-column layers in the first insertion or after the base dialect?** Proposal: after.
4. **Superboard `USB ...`**: question for Tassonomia (language extension or modern-hardware variant).

## Colour and palettes: schema implemented by the database chat (2026-12-04, schema.sql md5 56054c59f20a6a1fbd25ceb4e5ad2274)
- `charset`: `color_mode` (none, row_bits, glyph, cell), `dot_bits`, `color_bits`, `default_palette_id`. COMX: `row_bits`, `color_bits` '7-6', `dot_bits` '5-0'; bitmap stays the raw row byte.
- `glyph.color_id`: only in a `glyph` set (not used by the COMX).
- `palette(machine_id, code, name, selector, context OUTPUT|KEYBOARD_ECHO, entry_id, evidence, source_id, page, notes)` and `palette_entry(palette_id, idx, color_id, role, notes)`; colours and palettes of the same machine (trigger).
- `color.rgb_source` (MEASURED, DATASHEET, DERIVED, REFERENCE) is required with every `rgb`: the COMX 0/255 rule is DERIVED. No `luminance` column (derivable); the bits 7-6 are only in `charset.color_bits`, not repeated in `attribute`.
- No sharing of palettes between machines with the same video chip (duplicate rows if needed). Colours in the HTML are decided by the "Interfaccia web" chat.
- To load for the COMX: one palette per `COLOR(X)` value and per context (OUTPUT / KEYBOARD_ECHO), CTONE variants as separate INFERRED palettes. The writer (`data/comx35.py`) is ours; test on a temporary copy (build OK, empty foreign_key_check).
