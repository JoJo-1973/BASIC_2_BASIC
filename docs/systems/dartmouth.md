---
owner: chat "Dartmouth" (consolidated by "Documentazione" 2026-12-06; the chat reviews it when it migrates its dossier)
scope: Dartmouth BASIC editions 1-4 as data: layers, dialects, machines, sources, what each edition adds, character set, machine page and feature data; not control structures and limits, errors, Card BASIC, firmware, GE-235 analysis or tests
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Dartmouth BASIC (editions 1-4)

Related files: `dartmouth-limits-and-errors.md`, `dartmouth-card-basic.md`, `dartmouth-punched-cards.md`, `dartmouth-firmware.md`, `dartmouth-verification.md`, `dartmouth-asr33-keyboard.md`, `dartmouth-actions.md`, `ge235.md`, `ge235-compiler-analysis.md`.

## Layers and dialects

- Layers `DARTMOUTH_1ED_core` (May 1964), `DARTMOUTH_2ED_layer` (Oct 1964), `DARTMOUTH_3ED_layer` (1966), `DARTMOUTH_4ED_layer` (Jan 1968). Dialects `DARTMOUTH_BASIC_1` ... `_4` (1 = core, 2 = core + 2nd, ...); Card BASIC is a fifth dialect (`dartmouth-card-basic.md`).
- Generator `data/dartmouth.py`, id block 200000. It is the first source with REPLACE and REMOVE: a changed entry is copied whole (`redo()`) with its `difference_notes`; errors, types and features redefine those with the same code; a REPLACE entry without its own errors or examples inherits the previous ones (errors no longer in the edition are dropped).
- Machines: GE-225 (1st edition, default), GE-235 (1st to 3rd; the only machine of the 3rd edition, which according to Kurtz [9] never ran on the GE-635), GE-635 (4th). `machine_dialect.medium` = OTHER (compiler on the time-sharing system). The Datanet-30 and the Teletype terminals are in the machine notes. Colours are NOT_APPLICABLE (output on paper).

## Sources

- 1st edition: the May 1964 manual (`data/sources/dartmouth/basicmanual_1964.pdf`, read with OCR), which is **Part I only**. GOSUB, RETURN, DIM, REM, RND, INT and the arrays (Part II) are taken from the October 1964 manual and marked INFERRED (parameters, forms) or explained in the notes. Its errors are the five shown in May plus the October appendix.
- 2nd edition: the October 1964 manual (read in full; PDF page = printed page + 6; appendix A confirms the 22 messages, appendix B the limits, in the notes of the 2nd edition error table).
- 3rd edition: the **GE manual of January 1967** (Dartmouth's BASIC sold by GE on the GE-235) plus Wikipedia, since the Dartmouth 3rd edition manual is not available.
- 4th edition: the Dartmouth manual of January 1968 (archive.org text; the PDF only to confirm).
- Also cited: Kurtz's paper for HOPL I (1981, source [9], `Kurtz.pdf`), which quotes the complete 1st edition manual of June 1964 (with Part II), the 3rd edition manual (1966) and its Supplement (1967). It confirms the 14 statements and 10 functions of the 1st edition, lists 1-10 without DIM, INT truncation, and SGN, INT as floor and the unary minus of the 3rd edition, and says Dartmouth stopped developing the 3rd edition in 1965 (which explains DTSS-Win). It disagrees with the October manual on nested GOSUB in 1964 (open question).
- Also cited: Kurtz's summary, the compiler listings BA-1..BA-3 ("telebasic rev. 1, 8 feb 65", source [7]) and DTSS-Win (installed in `tools/emulators/external/DTSS-Win/`, not part of the repository).

## What each edition adds

- **1st**: LET (mandatory), PRINT (commas, labels), END, FOR/NEXT (loop variable a single letter), GO TO, IF...THEN (jump only), DEF FNx (one argument), READ, DATA (200 numbers), GOSUB/RETURN (no nesting), DIM, REM; SIN COS TAN ATN EXP LOG SQR (of the absolute value) ABS RND(x) INT (truncation); `^` uses the absolute value of the base; unary minus before the power (`-X^2` = `(-X)^2`); lists and tables from 1 (source: Wikipedia); line numbers 1-99999. (Commands HELLO, RUN, LIST, SAVE, STOP are firmware: `dartmouth-firmware.md`.)
- **2nd**: STOP also in a program (the same entry, form *In a program*), `;` in PRINT, subscripts from 0 to 10; FOR...TO...STEP and NEXT redefined (any unsubscripted variable, `FOR X1`); DATA 300 numbers; NEW, OLD, SCRATCH, RENAME, CATALOG, UNSAVE, LIST-n (firmware).
- **3rd**: INPUT, RESTORE, MAT READ / MAT PRINT / MAT (9 forms), SGN (Wikipedia only), INT = floor, unary minus after the power, negative base with integer exponent, nested GOSUB, run-time messages (DIVISION BY ZERO, OUT OF DATA, RETURN BEFORE GOSUB, ...), LENGTH, SYSTEM.
- **4th**: strings (A$, C7$, V$(n)), LET with several variables, PRINT TAB, ON...GO TO / THEN, RANDOMIZE, CHANGE, DEF without argument and multi-line DEF with FNEND, `'` remarks, RND without argument, COT, NUM, DET, MAT INPUT, MAT copy, RESTORE* and RESTORE$ (`ARRAY_BASE` stays 0, but its notes say that MAT ignores row and column 0), BYE, REPLACE; numbers of the GE-635 (largest about 1.70141E38, inferred from EXP TOO LARGE); errors renamed (ILLEGAL FORMAT, UNDEFINED LINE NUMBER, NEXT WITHOUT FOR, ...).

## Character set

- The Teletype ASR-33: 64 characters, codes 32-95 of ASCII-1963, upper case only (94 `^`, 95 left arrow). Each machine has a charset `ASR33_<machine>` (language `us`) of 64 glyphs and a national variant `ASR33_UK_<machine>` (language `uk`, `base_charset_id` = the US set) holding only the pound sign at code 36 (the UK print head printed the pound where the US head printed `$`; glyph 0x60 of the font).
- They are a **reconstruction** rasterized from the font `data/sources/dartmouth/teletype.ttf`. Two rasterizations are kept in `data/dartmouth.py`, `ASR33_GLYPHS_16` and `ASR33_GLYPHS_24` (one scale for all glyphs, the ink band mapped to rows 1-14 or 1-21, centred, box filter, ink > 45 %); `GLYPH_SIZE` = 24 (the editor's choice) picks the one entered. Screen codes 32-95 link code to glyph with the same number (no screen).
- Character codes 0-127 in the core, all MANUAL: what the ASR-33 does with each code. 32-95 printable. Controls: EOT 4 only with the optional function contacts, ENQ/WRU 5 answerback drum, BEL 7, LF 10, CR 13, DC1 17 tape reader on, DC2 18 tape punch on, DC3 19 tape reader off, DC4 20 tape punch off (DC2 and DC4 from the Teletype manual), RUB-OUT 127 punched with all holes. Unused: NUL 0 punched with no data holes and used as padding after CR, BS HT VT FF with no mechanism, the other controls ignored, 96-126 not on the ASR-33 (source [10] Wikipedia "Teletype Model 33"). The control behaviour was supplied by the editor (`TTY_CONTROL`, `TTY_IGNORED`).
- The GE machines have `char_encoding` ASCII, so the control codes take their standard names from `ascii_control` and the rows carry no `name` (the 4th edition's labels BELL and RUB-OUT are in the notes). The 4th edition REPLACEs the listed codes as MANUAL from the CHANGE table, p. 68 of its PDF. Card BASIC inherits them, with its character table TO_DO.
- Keyboard codes: `dartmouth-asr33-keyboard.md`.

## Control structures, limits and errors

Moved to `dartmouth-limits-and-errors.md` (control structures by edition, the limits of the compiler of February 1965: GOSUB 161 levels, FOR 13 open and 26 slots, DATA 64 values on DTSS-Win, DIM, program size; the errors of each statement).

## Machine page and feature data (2026-12-04/05)

- Machine page: GE-225, GE-235 and GE-635 have `video_kind` TELEPRINTER, `video_graphics` TEXT_ONLY, `video_provided` EXPANSION (the Teletype Model 33/35 on a separate unit); `sound_kind` is NULL (the sources are silent). `machine_peripheral`: one row, GE-235 PRINTER EXPANSION (the high-speed printer of Card BASIC, [2] p. 50); disk, paper tape and card reader are not entered (not checked). No hardware module: the Datanet-30 is a second computer and its commands are firmware of the machine; the `dialect` rows stay as they are (Tassonomia links them by name).
- Features entered in `FEATURES_1` (inherited by the other layers), all `verified` 0: RELATIONAL_COMPOUND = Sequence of the single tokens; RELATIONAL_REVERSED = No (the object of February 1965 run on the emulator reads `<=`, `>=`, `<>` and rejects `=<`, `=>`, `><` with ILLEGAL FORMULA; blanks are deleted first, so `< =` works; not tried on DTSS-Win nor on the 1964, 3rd and 4th edition compilers: TO VERIFY); DEFAULT_NUMERIC_TYPE = Floating point; TYPE_DECLARATION = None; MIXED_NUMERIC_MODES = Not applicable. No row in `type_declaration`.
- Character codes: `character_code.kind` follows the behaviour of the ASR-33 (printable 32-95, controls the machine executes, unused the rest), so no code shown as a symbol is executed as a control. The codes of the GE-235 table `s2` (`card_code`) have no `kind`.
- Block structures (`BLOCK_STRUCTURES` in `data/dartmouth.py`, ids from 208001): `FOR_NEXT` and `GOSUB_RETURN` in the 1st edition, written again with REPLACE in the 2nd edition (FOR, NEXT), the 3rd (GOSUB, RETURN) and Card BASIC (all four); `DEF_FNEND` in the 4th edition with the several-lines form of DEF (form 2) and FNEND. `ON...GO TO` is a computed jump, not a structure.

Parameter names: the generator writes the formulaic names of `docs/schema/formulaic-parameters.md` (table `FORMULAIC` in `data/dartmouth.py`; the keys used inside the generator stay the old ones). PRINT has two forms: `PRINT item[,item]...` and `PRINT "text" item` (a literal string followed by an expression with no separator, `text` + `item`); RND `x` is `dummy`. Free names kept with a specific description: MAT `c`, `a`, `b`, `k`, `m`, `n`, `matrix`, CHANGE...TO `s`, `v`, MAT INPUT `v`.

## Types, dialect descriptions and comparison with the tests

Moved to `dartmouth-types-and-logs.md` (formal model of types, `dialect.description`, `no_errors`, and the comparison with the DTSS-Win logs T291-T572).

## Notes on the layers (moved from the layer notes, 2026-12-19)

- 1st edition: the manual [1] describes 9 statements besides END; GOSUB, RETURN, DIM, REM, RND, INT and the arrays (its Part II, not available) come from the October 1964 manual [2]. Kurtz [9], quoting the complete manual of June 1964, confirms the 14 statements (LET, PRINT, END, FOR, NEXT, GO TO, IF...THEN, DEF, READ, DATA, DIM, GOSUB, RETURN, REM) and the 10 functions.
- 2nd edition: the new commands of the time-sharing system (NEW, OLD, CATALOG...) are in the firmware of the GE-235, not in the dialect. Some facts come from the compiler listing of February 1965 [7], the compiler run by DTSS-Win (INFERRED unless tested): it deletes the blanks of a line and chooses the statement by its first letter, then checks only part of the word (LET, DATA, DEF, DIM, END, FOR, IF, INPUT, NEXT, PRINT, READ, STOP in full; RETURN as RET; REM as REM; GO TO as GOTO; GOSUB as GOSU followed by one letter; BA-1 pp. 8-12, 22-23). The addresses of the memory pointers assume that the listing writes LOC in octal, as it does EQO.
- 3rd edition: from the GE manual of January 1967 [3] and Wikipedia [5] (the Dartmouth manual is not available): also unary minus after the power and the run-time messages. Kurtz [9] confirms INPUT, MAT, SGN, RESTORE, INT as floor and the unary minus (p. 40 of the 1966 manual), and says that development of this version stopped in 1965: this is why the compiler of February 1965 (DTSS-Win) already behaves like it.
- 4th edition: GE-635; also RANDOMIZE, NUM, DET, COT, RESTORE* and RESTORE$. According to Kurtz [9] most of it ran from spring 1967, described in the Supplement to the 3rd edition manual; the manual of 1968 added only multi-line DEF and CHANGE. Designed with GE, which suggested the strings.
- Card BASIC: relations written as three-letter words, labels between single quotes, data on cards after END, PAGE and MAT.
