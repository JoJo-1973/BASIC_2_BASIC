---
owner: chat "Altair"
scope: rules applied to the Altair data in data/altair.py (block structures, entry names, parameters, errors, returned values, types); the main dossier is altair.md
status: draft
last_review: 2026-12-14
cap: 15 KB
---

# Altair BASIC: data rules

Rules of the site and of the schema as applied in `data/altair.py`; evidence is INFERRED and `verified` = 0 unless said otherwise.

- **Block structures.** `FOR_NEXT` and `GOSUB_RETURN` in 1.0, written again with REPLACE in 2.0; `GOSUB_RETURN` has two alternative OPEN entries in 2.0 (`GOSUB`, `ON...GOSUB`). `ON...GOTO` (1.0, REPLACE in 2.0) and `ON...GOSUB` (ADD in 2.0) are separate entries; 1.0 has no `ON...GOSUB`.
- **Entry names.** No manual page titles exist (disassemblies only), so every multi-keyword name is the keywords of the full syntax in order: `FOR...TO...STEP`, `IF...THEN` (the 2.0 alternative `GOTO` is in the syntax), `ON...GOTO`, `ON...GOSUB`, `DEF FN`. All rest on the syntax only.
- **Site data rules.** `usage_mode` is BOTH except INPUT and DEF FN of 2.0 (PROGRAM, ID error in direct mode); the Altair has no per-statement check in 1.0 (da verificare for INPUT). Parameter names and descriptions follow the formulaic table; operator operands are `left`/`right`/`operand`. Notes are about BASIC (addresses stay in the memory maps). Example captions are the title or the specific sentence of the generator; examples without `form` belong to the only form. Block structure descriptions are the fixed sentences. The one-line `DEF FN` has no closing keyword, so it has no block structure (as in Dartmouth); reported to Organizzazione.
- **Parameter names.** Names and descriptions follow `docs/schema/formulaic-parameters.md`. Free names with a specific description where the meaning differs: `left`/`right` of the relation in the 1.0 IF...THEN, `text` of the 1.0 PRINT, `port`, `mask`, `invert`, `count` of NULL, `argument` of FRE, POS and USR (USR has no address: the jump is patched).
- **String terminator.** `STRING_TERMINATOR`: 1.0 "Not applicable" (no string variables), 2.0 "None" (a 4-byte descriptor holds the length), from the memory map [8]; `verified` = 0. Every function and operator form has a return type except the relational signs of 1.0, which exist only in IF (TRUE_VALUE and FALSE_VALUE are "None" there).
- **Returned value and references.** The relational signs of 1.0 have `returns_value` = 0 (valid only inside IF). Notes of features and tables that name the listing carry `[1]` (1.0) or `[6]` (2.0): the source numbers of the id block.
- **Errors not recorded.** `no_errors` = 1 (INFERRED, from the disassembly [1][6], `verified` = 0) on END, STOP, RESTORE, REM and DATA of 1.0 and END, STOP, REM and DATA of 2.0: they only return to the prompt, move the DATA pointer or are skipped. Errors added to 2.0 for POKE, PEEK, OUT, INP, WAIT, CHR$, LEN, VAL and STR$ from the argument conversions. The other entries with no error row (the numeric functions, PRINT, NEW, the operators) stay a gap: the argument conversion shared by the functions does not allow one reading for each.
- **Operators and types (checked in the code, `verified` = 0).** `RELATIONAL_COMPOUND` = sequence of the single tokens; `RELATIONAL_REVERSED` = Yes (any order, any number of characters, blanks allowed: CHRGET skips them; `<=>` is always true). `DEFAULT_NUMERIC_TYPE` = Floating point, `TYPE_DECLARATION` = None (no DEFxxx), `MIXED_NUMERIC_MODES` = Not applicable. No `&H` or `&O` constants in either version: no `parameter_kind_base_mark` row and no note.
- **Formal model of types.** `FLOAT32` is SINGLE (`point_kind` FLOATING, `is_bcd` 0, `mantissa_bits` 24: the real width, a 24-bit two's complement mantissa); `STRING` of 2.0 is STRING_DYNAMIC; `is_signed` = 1 (the user: negative numbers are accepted), evidence INFERRED. Variable kinds with a role: `LOOP_VAR` (LOOP_CONTROL, the variable of FOR and NEXT), `FORMAL_PARAMETER` (the dummy argument of DEF FN, 2.0) and `USER_FUNCTION` (OTHER). The function name of DEF FN and FN is a FUNCTION_NAME parameter. Conversions (`form_conversion`, INFERRED): INT SINGLE to SINGLE FLOOR; STR$ SINGLE to STRING_DYNAMIC FORMAT; VAL the reverse PARSE; ASC STRING_DYNAMIC to SINGLE CODE (the result is a floating-point number, not an integer); CHR$ INTEGER to STRING_DYNAMIC CODE.
- **Dialect description.** `dialect.description` of both dialects is one sentence on the first and on the 8K BASIC.

## Device codes

The table kind DEVICE_CODES is NOT_APPLICABLE in both layers: no statement addresses a device by name or number (no file or tape statements); OUT, INP and WAIT take an I/O port number.

## Line length

LINE_MAX_CHARS: 69 characters (1.0) and 71 (2.0), the typed line with its number, read in the input routines [1][6]. LINE_MAX_TOKENS is left out: the typed line is limited, the tokenised length was not traced.

## Types, exponent and name rules (2026-12-19)

- Exponent of FLOAT32: 8 bits, binary; range -128..127 in 1.0 (signed byte), -127..127 in 2.0 (excess 80H, 00H = zero). Read in the layout of the floating point [1][6].
- The parameter kind LINE_NUMBER carries the limits: 0-32759 (1.0), 0-65529 (2.0), as the feature LINE_NUMBERS.
- The user function has the variable role USER_FUNCTION; its note carries no layout.
- Features: DIM_REQUIREMENT "Only above a size" (11 elements), MAX_ARRAY_DIMENSIONS 1 / 255, STRINGS_AS_ARRAYS "Not applicable" / "No", SHARED_NAME_SPACE "No", FORMAL_PARAMETER_SCOPE "Local" (2.0). Whether FNA and the variable A share a slot stays da verificare (note of SHARED_NAME_SPACE).
- No CONDITION parameter kind: the IF condition is a numeric expression (1.0: a relation); asked to Organizzazione.

## Editing (2026-12-19)

One configuration `LINE_EDITOR`, class NONE, default, in the 1.0 layer; the 2.0 layer inherits it (the same routine, read in [6]). Rows: ENTRY delete the character (SHIFT + O, back arrow), cancel the line (SHIFT + P, @), end the line (RETURN); EDIT delete a line (line number alone + RETURN: an unknown number is ignored). Evidence INFERRED, source the listing [1]. No automatic line numbers. The line length is in LINE_MAX_CHARS.

## Notes of the characteristics, operators, errors (2026-12-20)

- Notes of the characteristics are in `FEAT_NOTES` (data/altair.py): they do not repeat the value, the reference follows the full stop; a note that only repeated is removed (None).
- Operator classes: unary minus and plus are UNARY_ARITHMETIC, parentheses GROUPING, string joining STRING; associativity NONE on the unary operators, NOT and the parentheses; LEFT on the binary ones (read in the code, INFERRED). Altair has no MOD, integer division, IMP, EQV, XOR or indirection operators. No `function_call_precedence` row: the listings give no precedence of a function call, only its operand rule.
- Error messages are the short code (`OD`); the printed form is in the notes of the table ERRORS. 2.0 adds BREAK, REDO FROM START and EXTRA IGNORED (read in [6]: 0276H, 0838H, 08F3H) (printed by their own routines). Neither version has a statement that traps errors, so every error has `trappable` NULL (not applicable). REDO FROM START (REPEATS) and EXTRA IGNORED (ONCE) are WARNING rows of the 2.0 (D-0318).

## Characters (2026-12-20)

- The law code -> what the terminal (ASR-33) does is the shared firmware of the module Teletype ASR-33 (owner Dartmouth, loaded first); the machine installs the module on the port of the console. The dialect keeps only what the line editor decides: 1.0 the codes 00H-0FH (ignored), 0DH, 40H and 5FH; 2.0 the codes 00H-1FH and 7DH-7FH (REPLACE or ADD). No tokens among the character codes (the keywords are 80H and up), no modes, no intrinsic attributes (paper, no video).
- Notes of the character codes carry no keys and no repeated sentence (2.0: one short sentence for the ignored codes). Key codes: BREAK, REPT and HERE IS are `is_special`; the codes of the keys are `decoded_by` HARDWARE (the encoder of the keyboard [5]).

## Keyboard drawing (2026-12-22)

- The keyboard is the ASR-33 of Dartmouth: the drawing (figure 12, page 12 of the Teletype keyboard manual [5]) is shared in `data/asr33.py` (`layout_of`, `LAYOUT_EVIDENCE_NOTES`), which the generator imports; do not copy the constants. `hw_x`, `hw_y`, `hw_code` stay empty (mechanical codebar, no matrix). SHIFT is two rows (`key_instance` LEFT and RIGHT), `is_keycap` = 1 on the plain plane, evidence row DIAGRAM (approximate). ALT MODE has no position (not on the drawing).

## Codes 40H and 5FH, keyboard variant (2026-12-24)

- 40H and 5FH are PRINTABLE (the terminal prints them, screen code = the code) and the effect of BASIC is in `action`. The Altair keyboard is the later variant (ESC, no ALT MODE): the key row ALT MODE is removed; the ESC key stays. The names of the codes: the printed character for printable codes (no `name`), the ASCII abbreviation derived by the site for the control codes (`control_name_fallback` ASCII_ABBREVIATION on both layers). Only 03H and 0FH of the 2.0 have a `name` (`CTRL + C`, `CTRL + O`): the 1975 reference manual (source 400009) titles them CONTROL/C and CONTROL/O; a chord that a source gives as the name of a code is its name (user, 2026-12-27). The chords are also in the key rows. Whether the 8K text of the manual is that of the 8K 2.0 of the tape is da verificare.
- The machine is linked to the later ASR-33 module (290002, ESC), not to the original of 1963 (290001, ALT MODE).
- The legends printed above the letters of the keyboard with ESC (X-ON on Q, X OFF on S, BELL on G; photograph wins over the diagram) are not key rows: the keys stay `CTRL + Q`, `CTRL + S`, `CTRL + G`; the legends are noted on the codes 17, 19 and 7 of the ASR-33 module, whose names are those of the ASCII of 1968 (DC1, DC3, BEL; user, 2026-12-27, from Dartmouth). The key of code 127 is `RUB OUT`, as printed on the photograph.

## Evidence and verified (2026-12-26)

- `evidence` INFERRED on keyword, token, entry, error, editor_config, block_structure and its parts (read from the disassemblies); MANUAL on key_code (the Teletype keyboard manual [5] states the law). `verified` stays 0: only the user sets it.
- Abbreviation `?` for PRINT in the 2.0 (kind SYMBOL, INFERRED): CRUNCH at 03E3H turns a `?` outside REM and DATA into the token 95H [6]. The 1.0 listing has no such comparison (no `CPI 3FH` in its crunch routine): no abbreviation in 1.0, INFERRED from the absence.
- Feature values (2026-12-27): `feature.value` holds the code of the closed list of the kind (YES, NO, NONE, FLOOR, TOP_FRAME_ONLY...), the detail goes to the notes; every row has evidence INFERRED (read from the listings). LINE_NUMBERS is `min-max` per version (1.0: 0-32759, 8K 2.0: 0-65529), the notes name the version and keep "da verificare" for the behaviour of line 0.
- Layer parties: `layer_party` replaces the layer author text (1.0: producer Microsoft only, the persons are not stated by the sources read; 8K 2.0: producer Microsoft, developers Gates, Allen, Davidoff from the copyright text [6]). The dialect parties belong to the taxonomy.
- Evidence INFERRED on data_type, variable_kind, parameter_kind, error_rule, entry_error, form_action, machine, machine_hardware_module; MANUAL on machine_dialect (the readme states the tape medium).
- References (2026-12-27): the key rows carry `[5] p. 12; Fig. 12` and the names of 03H and 0FH of the 2.0 carry `[9] p. 42`; the build derives the `fact_source` rows from these references. `machine_dialect` has no text, so the generator writes its two `fact_source` rows (readme of each tape). The notes that cite the listing or the memory map with `[1]` or `[6]` alone have no locator: a listing has no pages.
